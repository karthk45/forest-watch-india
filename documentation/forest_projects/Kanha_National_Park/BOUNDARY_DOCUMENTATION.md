# Boundary Documentation: Kanha National Park

- **Verification status:** ACCEPTED WITH LIMITATIONS
- **Boundary category / scope:** NTCA National Park polygon, not the full Kanha Tiger Reserve.
- **Candidate file:** `data/forests/Kanha_National_Park/boundary/Kanha_National_Park_NTCA_National_Park_candidate.geojson`
- **Source organisation:** National Tiger Conservation Authority, Government of India
- **Source dataset:** PA_TR_Corridor_Final.kml — Kanha feature
- **Source URL:** https://ntca.gov.in/wp-content/uploads/2022/07/PA_TR_Corridor_Final.zip
- **Publication date/version:** NTCA archive URL path contains 2022; exact dataset date not verified
- **Source CRS:** EPSG:4326 (longitude, latitude); GeoJSON has no embedded CRS declaration and is interpreted using the standard geographic coordinate convention.
- **Geometry:** Polygon; 1 feature(s), 1 polygon part(s); 0 empty and 0 invalid feature(s).
- **File and geometry checks:** Python/Shapely read succeeded; coordinates in longitude/latitude ranges: PASS; broad expected-region check (79,82,20,24 WGS84 bounds): PASS; geometry validity: PASS.
- **Measurement CRS:** EPSG:32644 (local UTM zone selected from data extent).
- **Approximate area:** 933.245 km², sum of feature areas; overlaps may be counted more than once.
- **Approximate perimeter:** 265.011 km, sum of feature perimeters; shared edges may be counted more than once.
- **Bounding box:** `[west, south, east, north]` = `[80.502502, 22.047609, 81.046677, 22.417669]`.
- **Known limitations:** The reserve is broader than the Park polygon. Candidate source carries an NTCA accuracy/completeness/currency disclaimer; preserve the Park scope.
- **Next use:** Suitable for the student project at the stated scope; source/legal review may still be needed before production interpretation.

Measurements are approximate project QA values, not official notified areas. Source datasets were not modified.


## AOI candidate acquisition update

- **Candidate scope:** Kanha National Park
- **Candidate GeoJSON:** `data/forests/Kanha_National_Park/boundary/Kanha_National_Park_AOI_candidate.geojson`
- **Candidate KML:** `data/forests/Kanha_National_Park/boundary/Kanha_National_Park_AOI_candidate.kml`
- **Preview:** `outputs/forests/Kanha_National_Park/quality_reports/Kanha_National_Park_AOI_candidate_preview.html`
- **Approval status:** Candidate only; not approved as a geographically verified final AOI.
- **Geometry:** Candidate source geometry is preserved without repair or dissolve. See the matching `metadata/Kanha_National_Park_AOI_candidate_metadata.json` and project-wide `documentation/boundary-verification-report.md` for measurements and limitations.

