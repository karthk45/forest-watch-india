# Boundary Documentation: Dudhwa Forest Landscape

- **Verification status:** ACCEPTED WITH LIMITATIONS
- **Selected boundary category / scope:** Dudhwa National Park only, not the wider Dudhwa Forest Landscape.
- **Current readiness:** NEEDS FIX. The existing candidate measures approximately 771.276 km², while the NTCA notification reports 490.29 km² for the National Park. This mismatch is unresolved, and the published National Park extent is below the project’s 500 km² minimum.
- **AOI status:** `Dudhwa_Forest_Landscape_AOI.geojson` is a geometrically valid EPSG:4326 candidate, but it is not approved as a scope-correct AOI. Do not use it as a finalized study boundary until the source geometry and scope are reconciled.
- **Candidate file:** `data/forests/Dudhwa_Forest_Landscape/boundary/Dudhwa_Forest_Landscape_NTCA_protected_area_candidate.geojson`
- **Source organisation:** National Tiger Conservation Authority, Government of India (NTCA)
- **Source dataset:** PA_TR_Corridor_Final.kml; feature Dudhwa
- **Source URL:** https://ntca.gov.in/wp-content/uploads/2022/07/PA_TR_Corridor_Final.zip
- **Publication date/version:** Archive URL path indicates 2022; dataset publication date not verified
- **Source CRS:** EPSG:4326 (longitude, latitude); GeoJSON has no embedded CRS declaration and is interpreted using the standard geographic coordinate convention.
- **Geometry:** Polygon; 1 feature(s), 1 polygon part(s); 0 empty and 0 invalid feature(s).
- **File and geometry checks:** Python/Shapely read succeeded; coordinates in longitude/latitude ranges: PASS; broad expected-region check (79,82,27,30 WGS84 bounds): PASS; geometry validity: PASS.
- **Measurement CRS:** EPSG:32644 (local UTM zone selected from data extent).
- **Approximate area:** 771.276 km², sum of feature areas; overlaps may be counted more than once.
- **Approximate perimeter:** 207.186 km, sum of feature perimeters; shared edges may be counted more than once.
- **Bounding box:** `[west, south, east, north]` = `[80.461067, 28.322136, 80.92881, 28.701059]`.
- **Known limitations:** Only one component of the broader landscape; calculated area also differs from reported park area. Use only with the National Park scope label.
- **Next use:** Suitable for the student project at the stated scope; source/legal review may still be needed before production interpretation.

Measurements are approximate project QA values, not official notified areas. Source datasets were not modified.


## AOI candidate acquisition update

- **Candidate scope:** Dudhwa National Park
- **Candidate GeoJSON:** `data/forests/Dudhwa_Forest_Landscape/boundary/Dudhwa_Forest_Landscape_AOI_candidate.geojson`
- **Candidate KML:** `data/forests/Dudhwa_Forest_Landscape/boundary/Dudhwa_Forest_Landscape_AOI_candidate.kml`
- **Preview:** `outputs/forests/Dudhwa_Forest_Landscape/quality_reports/Dudhwa_Forest_Landscape_AOI_candidate_preview.html`
- **Approval status:** Candidate only; not approved as a geographically verified final AOI.
- **Geometry:** Candidate source geometry is preserved without repair or dissolve. See the matching `metadata/Dudhwa_Forest_Landscape_AOI_candidate_metadata.json` and project-wide `documentation/boundary-verification-report.md` for measurements and limitations.

