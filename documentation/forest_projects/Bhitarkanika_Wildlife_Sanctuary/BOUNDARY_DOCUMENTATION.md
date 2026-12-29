# Boundary documentation: Bhitarkanika Wildlife Sanctuary

Candidate GeoJSON: data/forests/Bhitarkanika_Wildlife_Sanctuary/boundary/Bhitarkanika_Wildlife_Sanctuary_boundary_candidate.geojson

Candidate KML: data/forests/Bhitarkanika_Wildlife_Sanctuary/boundary/Bhitarkanika_Wildlife_Sanctuary_boundary_candidate.kml

Shapefile ZIP: data/forests/Bhitarkanika_Wildlife_Sanctuary/boundary/Bhitarkanika_Wildlife_Sanctuary_candidate_shapefile.zip plus sidecars.

Source response: data/forests/Bhitarkanika_Wildlife_Sanctuary/boundary/Bhitarkanika_Wildlife_Sanctuary_NCSCM_source_boundary_polygon.geojson

Metadata: data/forests/Bhitarkanika_Wildlife_Sanctuary/metadata/Bhitarkanika_Wildlife_Sanctuary_metadata.json

References: data/forests/Bhitarkanika_Wildlife_Sanctuary/references/Bhitarkanika_Wildlife_Sanctuary_sources.csv

## Measurements

Geometry Polygon; one feature; 1 polygon component; candidate area 695.292 km²; perimeter 156.551 km; CRS EPSG:4326; measurement CRS EPSG:32645; bbox [86.64820106, 20.49238863, 87.05813493, 20.79629423]. GeoJSON, KML, and Shapefile reopened and the polygon is valid.

## Limitations

Official published area is 673 km². The NCSCM polygon measures 695.292 km², a 3.31% difference. It is a candidate pending comparison with the 2020 notification. The sanctuary includes wetland and estuarine areas in addition to mangrove forest.


## AOI candidate acquisition update

- **Candidate scope:** Bhitarkanika Wildlife Sanctuary
- **Candidate GeoJSON:** `data/forests/Bhitarkanika_Wildlife_Sanctuary/boundary/Bhitarkanika_Wildlife_Sanctuary_AOI_candidate.geojson`
- **Candidate KML:** `data/forests/Bhitarkanika_Wildlife_Sanctuary/boundary/Bhitarkanika_Wildlife_Sanctuary_AOI_candidate.kml`
- **Preview:** `outputs/forests/Bhitarkanika_Wildlife_Sanctuary/quality_reports/Bhitarkanika_Wildlife_Sanctuary_AOI_candidate_preview.html`
- **Approval status:** Candidate only; not approved as a geographically verified final AOI.
- **Geometry:** Candidate source geometry is preserved without repair or dissolve. See the matching `metadata/Bhitarkanika_Wildlife_Sanctuary_AOI_candidate_metadata.json` and project-wide `documentation/boundary-verification-report.md` for measurements and limitations.



## 2020 notification coordinate reconstruction review

The official schedule of 1,001 survey stations was extracted to `data/forests/Bhitarkanika_Wildlife_Sanctuary/references/Bhitarkanika_2020_notification_survey_stations.csv`. Connecting the printed DMS coordinates in station order creates a valid Polygon candidate measuring 721.059 km² in EPSG:32645, 7.141% above the notification’s 673 km². Five Easting/Northing and DMS pairs differ by more than 5 m; the maximum difference is about 810 m. The schedule does not explicitly state the UTM datum, and the notification’s effective date depends on Gazette publication, not independently confirmed here.

The reconstructed candidate and its KML/preview are preserved separately from the NCSCM candidate. Neither is approved as final while these discrepancies remain.
