# Boundary Documentation: Aravalli Forest Landscape

## Final partial boundary

- **Status:** ACCEPTED WITH LIMITATIONS — usable partial Haryana forest dataset, not complete Aravalli coverage.
- **Final GeoJSON:** `data/forests/Aravalli_Forest_Landscape/boundary/Aravalli_Forest_Landscape_Haryana_Forest_Boundary_final.geojson`
- **Final KML:** `data/forests/Aravalli_Forest_Landscape/boundary/Aravalli_Forest_Landscape_Haryana_Forest_Boundary_final.kml`
- **Interactive map:** `outputs/forests/Aravalli_Forest_Landscape/Aravalli_Forest_Landscape_final_boundary_map.html`
- **Source response:** `data/forests/Aravalli_Forest_Landscape/boundary/Aravalli_Forest_Landscape_Haryana_HARSAC_Forest_Boundary_source_response.geojson`
- **Source organisation:** HARSAC / Citizen Resources Information Department, Government of Haryana.
- **Service:** `https://hsacggm.in/server/rest/services/Haryana/Aravalli_Range/MapServer/0` (layer 0, `Forest_Boundary`).
- **Selection:** `lulc_1='Forest'`; 43 Forest features selected. The full layer has 249 features: 43 Forest and 206 Aravalli Hill. The hill class was excluded because it is not forest class.
- **CRS:** EPSG:4326 coordinates; measurements in EPSG:32643.
- **Geometry:** 43 Polygon features; 43 polygon parts; empty=0; invalid=0; exact duplicates=0.
- **Approximate area:** 25.536 km² union area; feature-area sum 25.536 km².
- **Approximate perimeter:** 151.910 km dissolved perimeter.
- **Bounding box `[west, south, east, north]`:** `[75.530547, 27.950015, 77.534348, 28.869639]`.
- **Location check:** Passed; all features are in the Haryana Aravalli region represented by the source layer.
- **Map check:** Passed; map displays final boundary features and fits their extent.
- **Source date:** Portal app item created 2025-01-27; exact layer update date not stated. Public access; explicit reuse licence not stated.

## Rajasthan source repair and exclusion

The original 19-district Rajasthan candidate is unchanged. The separate review derivative `data/forests/Aravalli_Forest_Landscape/boundary/Aravalli_Forest_Landscape_Rajasthan_Forest_Blocks_repaired_review.geojson` repairs all **22** invalid geometries with Shapely `make_valid`; all 2,424 features in that derivative are valid. Two exact duplicate geometry pairs are retained and marked for audit. This derivative is excluded from the final boundary because district forest-block membership alone does not establish an Aravalli-specific location, and no suitable Rajasthan vector filter was found. Rajasthan’s official thematic map shows the Aravalli 5 km buffer but is not a machine-readable vector.

## Coverage limits

- The final boundary covers Haryana Forest-class features only. **Rajasthan coverage was not obtained.**
- It is a project mapping boundary, not a legal boundary certification or a complete cross-state forest landscape boundary.
- The seven other forests and their files were not modified. No coordinates were invented.
