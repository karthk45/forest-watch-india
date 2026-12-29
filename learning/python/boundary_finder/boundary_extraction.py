"""Extract polygon geometry from KML or an ArcGIS REST map layer.

This module returns GeoJSON-like feature collections for later validation. It
does not decide whether a source represents an official forest boundary.
"""

import json
import zipfile
from pathlib import Path
from xml.etree import ElementTree

import requests
from shapely.geometry import Polygon, mapping


KML_NAMESPACE = "http://www.opengis.net/kml/2.2"
KML = {"kml": KML_NAMESPACE}


def _coordinate_ring(coordinates_text):
    """Convert KML lon,lat[,alt] tuples to a Shapely ring."""
    points = []
    for token in coordinates_text.split():
        values = token.split(",")
        if len(values) < 2:
            continue
        points.append((float(values[0]), float(values[1])))
    if len(points) < 4:
        raise ValueError("A polygon ring has fewer than four coordinates.")
    return points


def _polygon_from_element(element):
    outer = element.find("kml:outerBoundaryIs/kml:LinearRing/kml:coordinates", KML)
    if outer is None or not outer.text:
        raise ValueError("A KML polygon has no outer boundary coordinates.")
    shell = _coordinate_ring(outer.text)

    holes = []
    for inner in element.findall("kml:innerBoundaryIs/kml:LinearRing/kml:coordinates", KML):
        if inner.text:
            holes.append(_coordinate_ring(inner.text))
    return Polygon(shell=shell, holes=holes)


def read_kml_polygons(path):
    """Read Polygon elements from a KML or KMZ file without repairing them."""
    source_path = Path(path).expanduser()
    if not source_path.is_file():
        raise FileNotFoundError(source_path)

    if source_path.suffix.casefold() == ".kmz":
        with zipfile.ZipFile(source_path) as archive:
            kml_names = [name for name in archive.namelist() if name.casefold().endswith(".kml")]
            if not kml_names:
                raise ValueError("The KMZ archive does not contain a KML document.")
            preferred = next((name for name in kml_names if Path(name).name.casefold() == "doc.kml"), kml_names[0])
            root = ElementTree.fromstring(archive.read(preferred))
    elif source_path.suffix.casefold() == ".kml":
        root = ElementTree.parse(source_path).getroot()
    else:
        raise ValueError("Expected a .kml or .kmz file.")

    features = []
    for placemark in root.findall(".//kml:Placemark", KML):
        name_element = placemark.find("kml:name", KML)
        name = name_element.text.strip() if name_element is not None and name_element.text else ""
        for polygon_element in placemark.findall(".//kml:Polygon", KML):
            polygon = _polygon_from_element(polygon_element)
            features.append(
                {
                    "type": "Feature",
                    "properties": {"name": name},
                    "geometry": mapping(polygon),
                }
            )

    if not features:
        raise ValueError("No Polygon geometry was found in the KML/KMZ file.")
    return {"type": "FeatureCollection", "features": features}


def _get_json(url, session):
    response = session.get(url, params={"f": "json"}, timeout=45)
    response.raise_for_status()
    data = response.json()
    if "error" in data:
        message = data["error"].get("message", "ArcGIS REST request failed")
        details = "; ".join(data["error"].get("details", []))
        raise RuntimeError(f"{message}: {details}".rstrip(": "))
    return data


def list_arcgis_layers(service_url, session=None):
    """Return layer records for an ArcGIS FeatureServer or MapServer URL."""
    session = session or requests.Session()
    url = service_url.rstrip("/")
    if not ("/FeatureServer" in url or "/MapServer" in url):
        raise ValueError("The candidate does not point to an ArcGIS FeatureServer or MapServer.")

    tail = url.rsplit("/", 1)[-1]
    if tail.isdigit():
        details = _get_json(url, session)
        return [{"id": int(tail), "name": details.get("name", "Layer"), "url": url}]

    details = _get_json(url, session)
    return [
        {"id": layer["id"], "name": layer.get("name", f"Layer {layer['id']}"), "url": f"{url}/{layer['id']}"}
        for layer in details.get("layers", [])
    ]


def download_arcgis_layer(layer_url, session=None, page_size=1000, max_features=50000):
    """Retrieve a selected ArcGIS REST layer as GeoJSON in longitude/latitude.

    The caller must first review the source and choose the relevant layer.
    The feature limit prevents an unbounded download; exceeding it is an error.
    """
    session = session or requests.Session()
    details = _get_json(layer_url.rstrip("/"), session)
    if details.get("geometryType") not in {"esriGeometryPolygon", "esriGeometryMultipolygon"}:
        raise ValueError("Selected ArcGIS layer is not a polygon layer.")

    query_url = f"{layer_url.rstrip('/')}/query"
    features = []
    offset = 0
    while True:
        response = session.get(
            query_url,
            params={
                "where": "1=1",
                "outFields": "*",
                "returnGeometry": "true",
                "outSR": "4326",
                "f": "geojson",
                "resultOffset": offset,
                "resultRecordCount": page_size,
            },
            timeout=60,
        )
        response.raise_for_status()
        data = response.json()
        if "error" in data:
            message = data["error"].get("message", "ArcGIS query failed")
            raise RuntimeError(message)
        batch = data.get("features", [])
        features.extend(batch)
        if len(features) > max_features:
            raise ValueError(f"Layer exceeds the safety limit of {max_features} features.")
        if not batch or len(batch) < page_size:
            break
        offset += len(batch)

    if not features:
        raise ValueError("The selected ArcGIS layer returned no features.")
    return {"type": "FeatureCollection", "features": features}


def save_geojson_candidate(feature_collection, path):
    """Write extracted geometry to a caller-selected temporary or review path."""
    output_path = Path(path)
    if output_path.exists():
        raise FileExistsError(f"Refusing to overwrite existing file: {output_path}")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(feature_collection, indent=2), encoding="utf-8")
    return output_path
