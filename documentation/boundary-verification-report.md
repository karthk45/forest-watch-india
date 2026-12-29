# Forest Watch India — Final Forest Boundary and AOI Readiness Review

**Review date:** 2026-12-29  
**Purpose:** Final consistency check of the eight selected study-region identities, available boundary candidates, areas, and technical AOI readiness. This is a project usability review, not legal certification or scientific validation.

## Final selected regions

| ID | Selected study region / scope | Candidate geometry and GIS area | Official published area (where located) | AOI readiness | Key limitation |
|---|---|---|---:|---|---|
| FH-01 | Great Himalayan National Park | MultiPolygon, 2 parts; 832.019 km² | 754.4 km² (HP Forest Department) | Conditional candidate | Valid and >500 km², but multipart and candidate area is about 10.3% above the published figure. Largest part is about 709.18 km². |
| FH-02 | Dudhwa National Park | Polygon; 771.276 km² | 490.29 km² (NTCA notification) | **Not ready** | Candidate area conflicts materially with the National Park scope; published park area is below the 500 km² project minimum. Existing AOI is not approved. |
| FH-03 | Sariska Tiger Reserve | Polygon; 1,249.027 km² | 1,213.34 km² (Rajasthan Forest Department) | Conditional candidate | Valid single polygon and >500 km². Source KML is management/information purpose and under development; legal boundary equivalence remains unconfirmed. |
| FH-04 | Kanha National Park | Polygon; 933.245 km² | about 940 km² (NTCA/WII) | Candidate technically ready | Valid single polygon, >500 km² and close to published area. Keep National Park scope; NTCA source includes accuracy/currency caveat. |
| FH-05 | Nallamala Forest — Amrabad Reserved Forest component | Polygon; 1,896.988 km² | Not confirmed for this exact Reserved Forest scope | Candidate technically ready | Valid single polygon and >500 km², but represents the Amrabad component only, not all Nallamala. |
| FH-06 | Periyar Tiger Reserve | 2 Polygon features; 783.295 km² | 925 km² total (881 core + 44 buffer; NTCA/WII) | **Not ready** | Existing data contains National Park and Sanctuary features only and does not establish the full reserve or core/buffer boundary. |
| FH-07 | Nilgiri Biosphere Reserve | 3 features, 20 polygon parts; 6,326.278 km² | Not reconciled in current project metadata | Conditional multipart candidate | Valid geometry; preserve core, buffer, and transition distinctions. It is not one continuous polygon. |
| FH-08 | Bhitarkanika Wildlife Sanctuary | Polygon; 695.292 km² | 673 km² (Odisha 2020 notification) | Conditional candidate | Valid single NCSCM polygon and >500 km²; 3.31% GIS/published-area difference and legal match pending. Includes sanctuary wetland/estuary scope, not mangrove-only cover. |

## Can all eight receive valid AOIs under the proposed rules?

**No, not all eight can currently be confirmed as scope-correct AOIs meeting the strict 500 km² minimum.** Six regions have usable provisional boundary geometry candidates with the recorded limitations; AOI GeoJSON files exist for five original regions and candidate AOI GeoJSONs have now been added for Sariska and Bhitarkanika. Dudhwa fails the current evidence check because its official National Park area is 490.29 km² and the available 771.276 km² candidate does not match that scope. Periyar lacks a complete Tiger Reserve boundary; its available 783.295 km² is not the documented 925 km² core-plus-buffer reserve. Do not treat either existing Dudhwa file as a finalized AOI, and no Periyar AOI has been generated.

A valid GeoJSON geometry does not by itself confirm the named protected-area scope. MultiPolygon AOIs can be used in GIS/GEE if all components/zones are retained, but no disconnected parts were joined artificially.

## Source references

- GHNP official area: [Himachal Pradesh Forest Department](https://hpforest.gov.in/protected-area-detail-5)
- Dudhwa National Park extent: [NTCA notification](https://ntca.gov.in/assets/uploads/notification/tigerreserve/Dudhwa.pdf); [UP Eco Tourism](https://upecoboard.up.gov.in/en/article/dudhwa-national-park)
- Sariska official area and source caveat: [Rajasthan Forest Department protected-area details](https://forest.rajasthan.gov.in/content/raj/forest/en/aboutus/departmental-wings/wildlife/details-of-protected-area-.html); [Rajasthan Forest Department KML catalogue](https://forest.rajasthan.gov.in/content/raj/forest/en/aboutus/departmental-wings/forest-devlopment/districtwise-forest-blocks-google-earth.html)
- Kanha scope/area: [NTCA brief](https://backend.ntca.gov.in/assets/uploads/briefnote/kanha.pdf)
- Amrabad context (broader Tiger Reserve scope than the selected Reserved Forest component): [WII/NTCA MEE](https://mee-tr.wii.gov.in/Home/Geospatial/amrabad-tiger-reserve)
- Periyar area and core/buffer: [WII/NTCA MEE](https://mee-tr.wii.gov.in/Home/Geospatial/periyar-tiger-reserve)
- Bhitarkanika notified extent: [Odisha Forest Department 2020 notification](https://forest.odisha.gov.in/sites/default/files/2022-03/01.02.2020.%202289%20N%20WL.pdf)

Per-forest source CSVs and metadata JSON files remain the detailed source of record. The registry and master manifest list active forests only; the three replaced forest directories and their manifest rows were removed as requested.

## Completed project scope

- The three replacements are Sariska Tiger Reserve, Periyar Tiger Reserve, and Bhitarkanika Wildlife Sanctuary.
- Dudhwa remains explicitly scoped to Dudhwa National Park. Kanha remains National Park. Nallamala is the Amrabad Reserved Forest component. Nilgiri zones remain distinct.
- The project-wide selectable-layer map was regenerated from the eight currently selected candidate boundaries; tooltips disclose the scope and data limitations.
- No satellite imagery download, Google Earth Engine upload, NDVI production processing, U-Net training, change detection, annual forest-area calculation, website development, commit, or push was performed in this cleanup.


## AOI candidate acquisition update

Candidate artifacts are prepared for review; none is promoted to a final AOI. Geometry checks do not establish legal or geographical scope.

| Forest | Candidate geometry | Area (km²) | Features | Parts | Status | GeoJSON candidate | KML candidate |
|---|---|---:|---:|---:|---|---|---|
| Great Himalayan National Park | MultiPolygon | 832.019 | 1 | 2 | GEOMETRICALLY VALID, AREA/SCOPE REVIEW PENDING | `data\forests\Great_Himalayan_National_Park\boundary\Great_Himalayan_National_Park_AOI_candidate.geojson` | `data\forests\Great_Himalayan_National_Park\boundary\Great_Himalayan_National_Park_AOI_candidate.kml` |
| Dudhwa National Park | Polygon | 771.276 | 1 | 1 | GEOGRAPHICAL SCOPE UNRESOLVED | `data\forests\Dudhwa_Forest_Landscape\boundary\Dudhwa_Forest_Landscape_AOI_candidate.geojson` | `data\forests\Dudhwa_Forest_Landscape\boundary\Dudhwa_Forest_Landscape_AOI_candidate.kml` |
| Sariska Tiger Reserve | Polygon | 1249.027 | 1 | 1 | GEOGRAPHICAL SCOPE UNRESOLVED | `data\forests\Sariska_Tiger_Reserve\boundary\Sariska_Tiger_Reserve_AOI_candidate.geojson` | `data\forests\Sariska_Tiger_Reserve\boundary\Sariska_Tiger_Reserve_AOI_candidate.kml` |
| Kanha National Park | Polygon | 933.245 | 1 | 1 | GEOMETRICALLY VALID, SOURCE REVIEW PENDING | `data\forests\Kanha_National_Park\boundary\Kanha_National_Park_AOI_candidate.geojson` | `data\forests\Kanha_National_Park\boundary\Kanha_National_Park_AOI_candidate.kml` |
| Nallamala Forest — Amrabad Reserved Forest component | Polygon | 1896.988 | 1 | 1 | GEOMETRICALLY VALID, COMPONENT SCOPE DOCUMENTED | `data\forests\Nallamala_Forest\boundary\Nallamala_Forest_AOI_candidate.geojson` | `data\forests\Nallamala_Forest\boundary\Nallamala_Forest_AOI_candidate.kml` |
| Periyar Tiger Reserve | Polygon | 783.295 | 2 | 2 | GEOGRAPHICAL SCOPE UNRESOLVED | `data\forests\Periyar_Tiger_Reserve\boundary\Periyar_Tiger_Reserve_AOI_candidate.geojson` | `data\forests\Periyar_Tiger_Reserve\boundary\Periyar_Tiger_Reserve_AOI_candidate.kml` |
| Nilgiri Biosphere Reserve — Core Zone, Feature 2, Part 6 | Polygon | 517.091 | 1 | 1 | GEOMETRICALLY VALID, SOURCE REVIEW PENDING | `data\forests\Nilgiri_Biosphere_Reserve\boundary\Nilgiri_Biosphere_Reserve_AOI_candidate.geojson` | `data\forests\Nilgiri_Biosphere_Reserve\boundary\Nilgiri_Biosphere_Reserve_AOI_candidate.kml` |
| Bhitarkanika Wildlife Sanctuary | Polygon | 695.292 | 1 | 1 | GEOGRAPHICAL SCOPE UNRESOLVED | `data\forests\Bhitarkanika_Wildlife_Sanctuary\boundary\Bhitarkanika_Wildlife_Sanctuary_AOI_candidate.geojson` | `data\forests\Bhitarkanika_Wildlife_Sanctuary\boundary\Bhitarkanika_Wildlife_Sanctuary_AOI_candidate.kml` |

Nilgiri contains only Core Zone feature 2, part 6 (one-based), 517.091 km². Its source is a simplified UNESCO GeoJSON and the component is not approved as an authoritative boundary. Periyar, Dudhwa, Sariska and Bhitarkanika remain geographically unresolved. Original source datasets and pre-existing AOI files were preserved. Each forest preview is in its existing `quality_reports/` folder.


## Bhitarkanika 2020 notification-coordinate candidate

The Government of Odisha schedule contains 1,001 numbered survey stations. The extracted CSV preserves each published Easting/Northing and DMS pair. Joining the DMS coordinates in station order produced a valid Polygon candidate measuring **721.059 km²** (EPSG:32645), compared with the notification’s **673 km²**. Five coordinate pairs differ by more than 5 m between the printed DMS and Easting/Northing; the largest difference is about **810 m**. The derived candidate has a **162.456 km² symmetric difference** from the existing NCSCM candidate. The notification says effectiveness begins on Gazette publication, and that date was not independently confirmed. Therefore both Bhitarkanika candidates remain unapproved.

- Survey schedule: `data/forests/Bhitarkanika_Wildlife_Sanctuary/references/Bhitarkanika_2020_notification_survey_stations.csv`
- Derived GeoJSON: `data/forests/Bhitarkanika_Wildlife_Sanctuary/boundary/Bhitarkanika_Wildlife_Sanctuary_2020_notification_coordinate_reconstruction_candidate.geojson`
- Derived KML: `data/forests/Bhitarkanika_Wildlife_Sanctuary/boundary/Bhitarkanika_Wildlife_Sanctuary_2020_notification_coordinate_reconstruction_candidate.kml`
- Comparison preview: `outputs/forests/Bhitarkanika_Wildlife_Sanctuary/quality_reports/Bhitarkanika_2020_notification_coordinate_reconstruction_comparison.html`
