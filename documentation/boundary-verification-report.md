# Forest Watch India — Basic Boundary Verification

**Verification date:** 2026-12-28  
**Objective:** Check existing boundary candidates for basic project usability; not exhaustive scientific or legal review.

**Method:** Existing GeoJSON was read with Python, Shapely and pyproj. Checks covered file readability, empty/invalid geometry, coordinate ranges, and broad regional location. Available KML was separately XML-parsed. Measurements use the local UTM CRS shown for each forest. Area is the sum of feature areas and perimeter the sum of feature perimeters; collections with overlap or shared edges can therefore double-count. Source geometries were not repaired or altered.

| Forest | Geometry | Approx. area (km²) | Approx. perimeter (km) | Location check | Status | Limitations |
|---|---|---:|---:|---|---|---|
| Great Himalayan National Park | MultiPolygon; 1 feature(s), 2 polygon part(s); invalid=0 | 832.019 | 213.272 | PASS — expected broad region; bbox `[77.343393, 31.633764, 77.865923, 31.947634]` | **ACCEPTED WITH LIMITATIONS** | Area estimate differs from the NTCA attribute (about 832 km² in this projected check versus 754.5 km² reported); review the source geometry before production use. |
| Dudhwa Forest Landscape | Polygon; 1 feature(s), 1 polygon part(s); invalid=0 | 771.276 | 207.186 | PASS — expected broad region; bbox `[80.461067, 28.322136, 80.92881, 28.701059]` | **ACCEPTED WITH LIMITATIONS** | Only one component of the broader landscape; calculated area also differs from reported park area. Use only with the National Park scope label. |
| Aravalli Forest Landscape | Polygon; 43 feature(s), 43 polygon part(s); invalid=0 | 25.536 | 151.910 | PASS — Haryana only; bbox `[75.530547, 27.950015, 77.534348, 28.869639]` | **ACCEPTED WITH LIMITATIONS** | HARSAC Forest class features in Haryana only; no Rajasthan coverage. The original Rajasthan candidate is preserved; 22 invalid geometries are repaired in a separate review derivative. |
| Kanha National Park | Polygon; 1 feature(s), 1 polygon part(s); invalid=0 | 933.245 | 265.011 | PASS — expected broad region; bbox `[80.502502, 22.047609, 81.046677, 22.417669]` | **ACCEPTED WITH LIMITATIONS** | The reserve is broader than the Park polygon. Candidate source carries an NTCA accuracy/completeness/currency disclaimer; preserve the Park scope. |
| Nallamala Forest | Polygon; 1 feature(s), 1 polygon part(s); invalid=0 | 1896.988 | 465.959 | PASS — expected broad region; bbox `[78.489813, 16.009583, 79.231986, 16.531662]` | **ACCEPTED WITH LIMITATIONS** | Usable Amrabad component only; do not label it as the complete Nallamala forest boundary. |
| Silent Valley National Park | Polygon; 1 feature(s), 1 polygon part(s); invalid=0 | 88.361 | 53.172 | PASS — expected broad region; bbox `[76.389282, 11.078574, 76.488505, 11.217507]` | **ACCEPTED FOR PROJECT** | Basic file, geometry, and location checks passed. Source reuse terms and final project boundary approval remain to be confirmed. |
| Nilgiri Biosphere Reserve | MultiPolygon; 3 feature(s), 20 polygon part(s); invalid=0 | 6326.278 | 2510.029 | PASS — expected broad region; bbox `[76.005198, 10.819808, 77.235968, 12.259748]` | **ACCEPTED WITH LIMITATIONS** | Three zones remain distinct. Simplified source geometry; measured total differs from the UNESCO reference total. Review geometry/totals before analysis. |
| Pichavaram Mangrove Forest | MultiPolygon; 1 feature(s), 1 polygon part(s); invalid=0 | 14.781 | 24.224 | PASS — expected broad region; bbox `[79.766699, 11.407246, 79.809118, 11.466764]` | **ACCEPTED WITH LIMITATIONS** | A Ramsar wetland site is not automatically the complete mangrove forest-cover boundary. Use with the wetland-site scope label. |

## Source information

- **Great Himalayan National Park** — National Tiger Conservation Authority, Government of India (NTCA); *PA_TR_Corridor_Final.kml; feature Great Himalayan*; date/version: Archive URL path indicates 2022; dataset publication date not verified; source: https://ntca.gov.in/wp-content/uploads/2022/07/PA_TR_Corridor_Final.zip; file: `data/forests/Great_Himalayan_National_Park/boundary/Great_Himalayan_National_Park_NTCA_protected_area_candidate.geojson`.
- **Dudhwa Forest Landscape** — National Tiger Conservation Authority, Government of India (NTCA); *PA_TR_Corridor_Final.kml; feature Dudhwa*; date/version: Archive URL path indicates 2022; dataset publication date not verified; source: https://ntca.gov.in/wp-content/uploads/2022/07/PA_TR_Corridor_Final.zip; file: `data/forests/Dudhwa_Forest_Landscape/boundary/Dudhwa_Forest_Landscape_NTCA_protected_area_candidate.geojson`.
- **Aravalli Forest Landscape** — HARSAC, Government of Haryana; *Forest_Boundary layer 0, class Forest*; 43 features; source: https://hsacggm.in/server/rest/services/Haryana/Aravalli_Range/MapServer/0; file: `data/forests/Aravalli_Forest_Landscape/boundary/Aravalli_Forest_Landscape_Haryana_Forest_Boundary_final.geojson`. The original Rajasthan 19-district candidate remains preserved; its 22 invalid features were repaired in a separate review derivative but excluded from this final partial boundary.
- **Kanha National Park** — National Tiger Conservation Authority, Government of India; *PA_TR_Corridor_Final.kml — Kanha feature*; date/version: NTCA archive URL path contains 2022; exact dataset date not verified; source: https://ntca.gov.in/wp-content/uploads/2022/07/PA_TR_Corridor_Final.zip; file: `data/forests/Kanha_National_Park/boundary/Kanha_National_Park_NTCA_National_Park_candidate.geojson`.
- **Nallamala Forest** — Telangana Remote Sensing Applications Centre (TGRAC), Government of Telangana; *Forest Boundary service: Amrabad Reserved Forest feature*; date/version: Layer date not stated; source: https://tgrac.telangana.gov.in/arcgis/rest/services/AdministrativeInfoSystem_Folder/Administrative_Information_System/MapServer/31/query?where=OBJECTID%3D833%26outFields%3D%2A%26returnGeometry%3Dtrue%26outSR%3D4326%26f%3Djson; file: `data/forests/Nallamala_Forest/boundary/Nallamala_Forest_Amrabad_Reserved_Forest_candidate.geojson`.
- **Silent Valley National Park** — National Tiger Conservation Authority, Government of India (NTCA); *PA_TR_Corridor_Final.kml; feature Silent Valley*; date/version: Archive URL path indicates 2022; dataset publication date not verified; source: https://ntca.gov.in/wp-content/uploads/2022/07/PA_TR_Corridor_Final.zip; file: `data/forests/Silent_Valley_National_Park/boundary/Silent_Valley_National_Park_NTCA_protected_area_candidate.geojson`.
- **Nilgiri Biosphere Reserve** — UNESCO Biosphere and Geopark Resource Hub; *Nilgiri Biosphere Reserve simplified shapefile GeoJSON*; date/version: Not stated; source: https://bioportalstprod.blob.core.windows.net/portal-media-public/BR/INNi2000/simplified_shapefile.geojson; file: `data/forests/Nilgiri_Biosphere_Reserve/boundary/Nilgiri_Biosphere_Reserve_UNESCO_Biosphere_Reserve_candidate.geojson`.
- **Pichavaram Mangrove Forest** — Tamil Nadu State Wetlands Authority, Government of Tamil Nadu; *RamsarBoundary_2.js feature Pichavaram Mangrove*; date/version: 2022 designation; source: https://tnswa.tn.gov.in/qgis_web/data/RamsarBoundary_2.js; file: `data/forests/Pichavaram_Mangrove_Forest/boundary/Pichavaram_Mangrove_Forest_TNSWA_Ramsar_candidate.geojson`.

## Summary

- Seven boundary candidates passed basic Python read, coordinate, location, and geometry checks. Their accepted statuses retain the scope limitations in the table; accepted does not mean a legally certified boundary or verified forest-cover extent.
- Aravalli is **NEEDS FIX** because 22 of 2,424 features are invalid. The collection covers Rajasthan district forest blocks, does not isolate the Aravalli region, and excludes Haryana.
- The three Nilgiri features remain separate in source data and in the map for core, buffer, and transition distinctions.
- Candidate categories remain explicit: Amrabad is not all Nallamala; Dudhwa National Park is not the full landscape; Kanha National Park is not the full Tiger Reserve; and Pichavaram Ramsar is not automatically the full mangrove forest.
- Original boundary files were not overwritten, repaired, moved, renamed, or deleted. The HTML map uses simplified display copies only.
- No Sentinel-2 download, NDVI, U-Net, change detection, annual forest-area calculation, website development, or Earth Engine processing was performed.

## Interactive map

Open [`outputs/forests/boundary_verification_map.html`](../outputs/forests/boundary_verification_map.html). The map has a selectable layer for each forest, fits the combined extents, retains Nilgiri zones as distinct features, and shows scope limitations in tooltips.

## Remaining actions

- Repair invalid Aravalli features in a separate derivative file and rerun checks.
- Confirm the intended AOI category for each forest before analysis; the stated components must not be treated as whole forest extents.
- Review source reuse terms and geometry against the intended project scope before external publication or production analysis.

## Aravalli finalization update (2026-12-28)

The earlier Aravalli candidate row is superseded by the final partial Haryana boundary above. Its 43 HARSAC Forest-class polygons passed read, geometry, coordinate-range, location, and map checks. The Rajasthan candidate remains unchanged; all 22 invalid features were repaired in a separate review derivative, with two exact duplicate pairs flagged. Rajasthan was excluded because no machine-readable Aravalli-range filter was available for selecting relevant blocks.
