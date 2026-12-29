"""Export validated boundary candidates with source and status information."""

import csv
import json
from datetime import datetime, timezone
from pathlib import Path

import simplekml
from shapely.geometry import shape

from forest_config import boundary_folder


def _rings(polygon):
    yield 0, polygon.exterior.coords
    for ring_number, ring in enumerate(polygon.interiors, start=1):
        yield ring_number, ring.coords


def _write_kml(feature_collection, output_path, forest_name):
    kml = simplekml.Kml()
    for feature_index, feature in enumerate(feature_collection["features"], start=1):
        geometry = shape(feature["geometry"])
        properties = feature.get("properties", {})
        label = properties.get("name") or properties.get("OBJECTID") or f"Polygon {feature_index}"
        polygons = list(geometry.geoms) if geometry.geom_type == "MultiPolygon" else [geometry]
        for polygon_index, polygon in enumerate(polygons, start=1):
            name = str(label) if len(polygons) == 1 else f"{label} ({polygon_index})"
            kml.newpolygon(
                name=name,
                outerboundaryis=list(polygon.exterior.coords),
                innerboundaryis=[list(ring.coords) for ring in polygon.interiors],
            )
    kml.document.name = forest_name
    kml.save(str(output_path))


def _write_coordinates_csv(feature_collection, output_path):
    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["feature_id", "polygon_id", "ring_id", "vertex_id", "longitude", "latitude"])
        for feature_id, feature in enumerate(feature_collection["features"], start=1):
            geometry = shape(feature["geometry"])
            polygons = list(geometry.geoms) if geometry.geom_type == "MultiPolygon" else [geometry]
            for polygon_id, polygon in enumerate(polygons, start=1):
                for ring_id, coordinates in _rings(polygon):
                    for vertex_id, point in enumerate(coordinates, start=1):
                        writer.writerow([feature_id, polygon_id, ring_id, vertex_id, point[0], point[1]])


def _try_write_map_png(feature_collection, output_path, forest_name):
    """Write a simple static polygon map when Pillow is installed."""
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return False, "PNG renderer unavailable (Pillow is not installed)."

    points = []
    geometries = [shape(feature["geometry"]) for feature in feature_collection["features"]]
    for geometry in geometries:
        polygons = list(geometry.geoms) if geometry.geom_type == "MultiPolygon" else [geometry]
        for polygon in polygons:
            points.extend(polygon.exterior.coords)
    if not points:
        return False, "No polygon vertices available for map rendering."

    min_x = min(point[0] for point in points)
    max_x = max(point[0] for point in points)
    min_y = min(point[1] for point in points)
    max_y = max(point[1] for point in points)
    width, height, margin = 1200, 800, 50
    x_span = max(max_x - min_x, 1e-9)
    y_span = max(max_y - min_y, 1e-9)
    scale = min((width - 2 * margin) / x_span, (height - 2 * margin) / y_span)
    drawn_width, drawn_height = x_span * scale, y_span * scale
    left = (width - drawn_width) / 2
    top = (height - drawn_height) / 2

    def project(coords):
        return [
            (left + (x - min_x) * scale, height - top - (y - min_y) * scale)
            for x, y, *_ in coords
        ]

    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    for geometry in geometries:
        polygons = list(geometry.geoms) if geometry.geom_type == "MultiPolygon" else [geometry]
        for polygon in polygons:
            draw.polygon(project(polygon.exterior.coords), fill="#9ccf9c", outline="#245c35", width=3)
            for ring in polygon.interiors:
                draw.polygon(project(ring.coords), fill="white", outline="#245c35", width=2)
    draw.text((margin, 18), f"{forest_name} — candidate boundary", fill="#222222")
    image.save(output_path, format="PNG")
    return True, "Static boundary preview rendered from source coordinates."


def export_boundary(forest, validation, source):
    """Write KML, GeoJSON, coordinates, details and source report.

    Refuses to overwrite any existing expected output. Returns output paths and
    map-generation status. The exported boundary remains a candidate until
    authoritative source review is recorded separately.
    """
    folder = boundary_folder(forest)
    folder.mkdir(parents=True, exist_ok=True)
    stem = forest["folder_name"]
    paths = {
        "kml": folder / f"{stem}_Boundary.kml",
        "geojson": folder / f"{stem}_Boundary.geojson",
        "coordinates": folder / f"{stem}_Coordinates.csv",
        "details": folder / f"{stem}_Details.json",
        "source_report": folder / f"{stem}_Source_Report.txt",
        "map": folder / f"{stem}_Map.png",
    }
    existing = [path for path in paths.values() if path.exists()]
    if existing:
        names = ", ".join(path.name for path in existing)
        raise FileExistsError(f"Refusing to overwrite existing output(s): {names}")

    feature_collection = validation["feature_collection"]
    _write_kml(feature_collection, paths["kml"], forest["name"])
    paths["geojson"].write_text(json.dumps(feature_collection, indent=2), encoding="utf-8")
    _write_coordinates_csv(feature_collection, paths["coordinates"])

    details = {
        "forest_name": forest["name"],
        "states": forest["states"],
        "area_km2": validation["area_km2"],
        "source_crs": validation["source_crs"],
        "area_crs": validation["area_crs"],
        "geometry_type": validation["geometry_type"],
        "feature_count": validation["feature_count"],
        "polygon_count": validation["polygon_count"],
        "source_information": source,
        "collection_date_utc": datetime.now(timezone.utc).isoformat(),
        "validation_status": validation["validation_status"],
        "boundary_status": validation["boundary_status"],
        "validation_notes": validation["notes"],
    }
    paths["details"].write_text(json.dumps(details, indent=2, ensure_ascii=False), encoding="utf-8")

    report_lines = [
        f"Forest: {forest['name']}",
        f"Dataset/source title: {source.get('title', 'Not provided')}",
        f"Source provider: {source.get('provider', 'Not provided')}",
        f"Original URL: {source.get('url', 'Not provided')}",
        f"Dataset type: {source.get('type', 'Not provided')}",
        f"Source date or modification date: {source.get('modified', 'Not provided')}",
        f"Retrieval status: {source.get('retrieval_status', 'Retrieved for candidate review')}",
        f"Boundary status: {validation['boundary_status']}",
        "Limitations and verification notes:",
        *[f"- {note}" for note in validation["notes"]],
        "- A valid polygon is not proof that it is the authoritative forest boundary.",
    ]
    paths["source_report"].write_text("\n".join(report_lines) + "\n", encoding="utf-8")

    map_created, map_note = _try_write_map_png(feature_collection, paths["map"], forest["name"])
    if not map_created:
        paths.pop("map")
    return {"paths": paths, "map_status": map_note}
