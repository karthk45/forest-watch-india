# Boundary Documentation: Nallamala Forest

- **Verification status:** ACCEPTED WITH LIMITATIONS
- **Boundary category / scope:** TGRAC Amrabad Reserved Forest polygon; not the entire Nallamala Forest.
- **Candidate file:** `data/forests/Nallamala_Forest/boundary/Nallamala_Forest_Amrabad_Reserved_Forest_candidate.geojson`
- **Source organisation:** Telangana Remote Sensing Applications Centre (TGRAC), Government of Telangana
- **Source dataset:** Forest Boundary service: Amrabad Reserved Forest feature
- **Source URL:** https://tgrac.telangana.gov.in/arcgis/rest/services/AdministrativeInfoSystem_Folder/Administrative_Information_System/MapServer/31/query?where=OBJECTID%3D833%26outFields%3D%2A%26returnGeometry%3Dtrue%26outSR%3D4326%26f%3Djson
- **Publication date/version:** Layer date not stated
- **Source CRS:** EPSG:4326 (longitude, latitude); GeoJSON has no embedded CRS declaration and is interpreted using the standard geographic coordinate convention.
- **Geometry:** Polygon; 1 feature(s), 1 polygon part(s); 0 empty and 0 invalid feature(s).
- **File and geometry checks:** Python/Shapely read succeeded; coordinates in longitude/latitude ranges: PASS; broad expected-region check (77,81,14,18 WGS84 bounds): PASS; geometry validity: PASS.
- **Measurement CRS:** EPSG:32644 (local UTM zone selected from data extent).
- **Approximate area:** 1896.988 km², sum of feature areas; overlaps may be counted more than once.
- **Approximate perimeter:** 465.959 km, sum of feature perimeters; shared edges may be counted more than once.
- **Bounding box:** `[west, south, east, north]` = `[78.489813, 16.009583, 79.231986, 16.531662]`.
- **Known limitations:** Usable Amrabad component only; do not label it as the complete Nallamala forest boundary.
- **Next use:** Suitable for the student project at the stated scope; source/legal review may still be needed before production interpretation.

Measurements are approximate project QA values, not official notified areas. Source datasets were not modified.


## AOI candidate acquisition update

- **Candidate scope:** Nallamala Forest — Amrabad Reserved Forest component
- **Candidate GeoJSON:** `data/forests/Nallamala_Forest/boundary/Nallamala_Forest_AOI_candidate.geojson`
- **Candidate KML:** `data/forests/Nallamala_Forest/boundary/Nallamala_Forest_AOI_candidate.kml`
- **Preview:** `outputs/forests/Nallamala_Forest/quality_reports/Nallamala_Forest_AOI_candidate_preview.html`
- **Approval status:** Candidate only; not approved as a geographically verified final AOI.
- **Geometry:** Candidate source geometry is preserved without repair or dissolve. See the matching `metadata/Nallamala_Forest_AOI_candidate_metadata.json` and project-wide `documentation/boundary-verification-report.md` for measurements and limitations.

