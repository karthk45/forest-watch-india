"""Validate extracted polygon geometry and calculate an area estimate."""

from pyproj import Transformer
from shapely.geometry import mapping, shape
from shapely.ops import transform, unary_union


AREA_CRS = "EPSG:6933"  # World Cylindrical Equal Area, suitable for km² estimates.
TO_AREA_CRS = Transformer.from_crs("EPSG:4326", AREA_CRS, always_xy=True).transform


def validate_feature_collection(feature_collection):
    """Validate WGS 84 polygon features without repairing their geometry.

    Returns a report with the original GeoJSON-like features, polygon count,
    union area in km², and a status that explicitly leaves source authority
    unverified. Raises ValueError if any supplied geometry is unusable.
    """
    if feature_collection.get("type") != "FeatureCollection":
        raise ValueError("Expected a GeoJSON FeatureCollection.")

    features = feature_collection.get("features", [])
    if not features:
        raise ValueError("Feature collection is empty.")

    geometries = []
    polygon_count = 0
    normalized_features = []
    for index, feature in enumerate(features, start=1):
        geometry_data = feature.get("geometry")
        if not geometry_data:
            raise ValueError(f"Feature {index} has no geometry.")
        geometry = shape(geometry_data)
        if geometry.is_empty:
            raise ValueError(f"Feature {index} has empty geometry.")
        if geometry.geom_type not in {"Polygon", "MultiPolygon"}:
            raise ValueError(f"Feature {index} is {geometry.geom_type}, not polygon geometry.")
        if not geometry.is_valid:
            raise ValueError(f"Feature {index} has invalid geometry; no repair was applied.")
        min_x, min_y, max_x, max_y = geometry.bounds
        if min_x < -180 or max_x > 180 or min_y < -90 or max_y > 90:
            raise ValueError(f"Feature {index} coordinates are outside longitude/latitude ranges.")

        polygon_count += 1 if geometry.geom_type == "Polygon" else len(geometry.geoms)
        geometries.append(geometry)
        normalized_features.append(
            {
                "type": "Feature",
                "properties": feature.get("properties", {}),
                "geometry": mapping(geometry),
            }
        )

    combined = unary_union(geometries)
    area_km2 = transform(TO_AREA_CRS, combined).area / 1_000_000
    if not (area_km2 > 0):
        raise ValueError("Calculated area is zero or unusable.")

    return {
        "feature_collection": {"type": "FeatureCollection", "features": normalized_features},
        "feature_count": len(normalized_features),
        "polygon_count": polygon_count,
        "area_km2": area_km2,
        "source_crs": "EPSG:4326",
        "area_crs": AREA_CRS,
        "geometry_type": combined.geom_type,
        "validation_status": "GEOMETRY_VALID_SOURCE_UNVERIFIED",
        "boundary_status": "CANDIDATE_REQUIRES_HUMAN_SOURCE_REVIEW",
        "notes": [
            "Geometry was checked but not repaired.",
            "Area is the area of the union of supplied polygon features in EPSG:6933.",
            "Geometric validity does not confirm that this is the correct forest boundary.",
        ],
    }
