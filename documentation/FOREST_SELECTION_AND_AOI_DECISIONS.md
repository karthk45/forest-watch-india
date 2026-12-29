# Forest Watch India --- Forest Selection and AOI Boundary Decisions

**Document type:** Project decision and methodology record\
**Decision record date:** 29 December 2026\
**Project:** Forest Watch India\
**Status:** Study regions selected; several AOI boundaries remain
candidates pending final geographical verification.

------------------------------------------------------------------------

## 1. Why this document exists

This document records the decisions made while selecting the eight study
regions for Forest Watch India and preparing their Area of Interest
(AOI) boundaries.

It explains, in simple terms:

-   which forests are included in the project;
-   what geographical area we intend to study in each forest;
-   what selection rules we are following;
-   why some exceptions were accepted;
-   what boundary files and candidate geometries currently exist;
-   what has been checked and what still needs verification.

This is a project decision record. It is not a legal certification of
forest boundaries. A technically valid GIS polygon is not automatically
an officially verified boundary.

## 2. Project objective

Forest Watch India will study vegetation and forest-cover changes across
eight selected Indian forest regions.

The intended analysis period is **2017--2026**. The 2026 observations
will be treated as incomplete because the year is not yet finished and
may not contain a comparable full-year observation period.

The project will use satellite imagery and geospatial analysis,
including:

-   Sentinel-2 imagery through Google Earth Engine;
-   natural-colour satellite composites;
-   NDVI and related vegetation indicators;
-   yearly comparisons of vegetation conditions;
-   a focused U-Net experiment after the initial Earth Engine workflow
    is established;
-   a website with an interactive map and forest-specific results.

The AOI defines exactly which geographical area is included in each
forest's satellite analysis. The same approved AOI should be used
consistently across the study years unless a documented methodological
change is made.

## 3. General AOI selection rules

The following rules guide forest selection and boundary preparation.

### 3.1 Preferred area

The project generally prefers study regions around or above **500 km²**.
This is a practical preference, not an absolute eligibility rule.

A region smaller than 500 km² can still be included when there is a
clear project reason. Dudhwa National Park is the approved exception
described below.

### 3.2 Correct geographical identity

The selected geometry must match the name and category used by the
project. These categories are not interchangeable:

-   National Park;
-   Wildlife Sanctuary;
-   Tiger Reserve;
-   Biosphere Reserve;
-   Biosphere Reserve Core, Buffer or Transition Zone;
-   Reserved Forest or a named forest component;
-   broader forest landscape.

For example, a National Park boundary should not be silently replaced by
a larger Tiger Reserve boundary. If the project studies only one
component of a larger forest region, the component must be named
clearly.

### 3.3 Geometry integrity

Candidate boundaries are checked for:

-   readable GeoJSON/KML files;
-   valid and non-empty polygon geometry;
-   correct longitude/latitude coordinate ranges;
-   polygon and multipart geometry structure;
-   disconnected components;
-   consistency between source geometry and derived AOI;
-   area and bounding-box information.

A MultiPolygon is acceptable. Disconnected components must be preserved
when they are part of the source boundary. They must not be joined
artificially.

### 3.4 Area comparison is a warning check, not proof

Published area figures and GIS-measured areas can differ because of:

-   different boundary definitions;
-   different publication dates;
-   different coordinate reference systems and measurement methods;
-   simplified or generalised source geometry;
-   coastline and water-body treatment;
-   inclusion or exclusion of core, buffer or transition areas.

A close area match is useful, but it does not prove that the boundary is
spatially correct. A large mismatch is a reason to investigate the
source and scope.

### 3.5 Preserve original data

Existing source files and candidate files must be preserved. Do not
overwrite or delete source geometry when preparing a revised AOI.

Use separate filenames and metadata for: - original source boundary; -
derived candidate AOI; - alternative or reconstructed candidate; -
approved AOI, only after approval.

## 4. Final list of eight study regions

The project has selected the following eight study regions:

1.  Great Himalayan National Park
2.  Dudhwa National Park
3.  Sariska Tiger Reserve
4.  Kanha National Park
5.  Nallamala Forest --- Amrabad Reserved Forest component
6.  Periyar Tiger Reserve
7.  Nilgiri Biosphere Reserve --- selected Core Zone component, Feature
    2 Part 6
8.  Bhitarkanika Wildlife Sanctuary

The study-region selection is a project decision. It does not mean that
every current candidate polygon has received final geographical
approval.

## 5. Forest-wise decisions and boundary status

### 5.1 Great Himalayan National Park

**Selected scope:** Great Himalayan National Park.

**Current candidate:** Approximately 832.019 km² in the project's
projected-area metadata. The candidate is a valid MultiPolygon with two
disconnected parts.

**Reference comparison:** The Himachal Pradesh Forest Department
reference area used in the project review is approximately 754.4 km².
The difference is material and needs explanation.

**Decision:** Keep Great Himalayan National Park in the project.
Preserve both polygon components. Do not dissolve or remove either
component without source evidence.

**Boundary status:** Candidate only. Confirm the exact National Park
boundary and investigate the area difference before approval.

### 5.2 Dudhwa National Park --- accepted area exception

**Selected scope:** Dudhwa National Park.

**Project exception:** Dudhwa is intentionally accepted even though its
published area is approximately 490.29 km², below the project's
preferred 500 km² threshold. This is an explicit exception for this
project. The 500 km² preference must not be used to remove or replace
Dudhwa.

**Current candidate:** Approximately 771.276 km² in the project's
projected-area metadata.

**Important distinction:** Accepting Dudhwa as a study region does not
automatically validate the current 771 km² candidate. The candidate is
substantially larger than the published National Park area and may
represent a different or broader geographical scope.

**Decision:** Retain Dudhwa National Park. Keep the below-500 km²
exception. Continue checking the current polygon against the correct
notified National Park boundary.

**Boundary status:** Candidate not yet approved. Do not relabel a
broader landscape or Tiger Reserve boundary as the National Park.

### 5.3 Sariska Tiger Reserve

**Selected scope:** Sariska Tiger Reserve.

**Current candidate:** Approximately 1,249.027 km² in the project's
projected-area metadata; one valid Polygon.

**Reference comparison:** The Rajasthan Forest Department area used in
the project review is approximately 1,213.34 km². The difference is
relatively small, but area similarity alone does not establish spatial
correctness.

**Source limitation:** The available Forest Department KMZ/KML is
described in the project metadata as management or information material,
not a definitive legal boundary.

**Decision:** Keep Sariska in the project and retain the current
candidate as a reference.

**Boundary status:** Conditional candidate. Verify the current legal or
authoritative reserve boundary and compare it spatially before approval.

### 5.4 Kanha National Park

**Selected scope:** Kanha National Park, not the entire Kanha Tiger
Reserve.

**Current candidate:** Approximately 933.245 km² in the project's
projected-area metadata; one valid Polygon.

**Reference comparison:** The published National Park area used in the
project review is approximately 940 km². The area difference is small.

**Decision:** Keep the National Park scope. Do not accidentally
substitute the much larger Tiger Reserve boundary.

**Boundary status:** Strong candidate by area comparison, but still
requires confirmation that the source feature represents the National
Park scope and a final source/geometry review.

### 5.5 Nallamala Forest --- Amrabad component

**Selected scope:** The Amrabad Reserved Forest component used as the
project's Nallamala study region.

**Current candidate:** Approximately 1,896.988 km² in the project's
projected-area metadata; one valid Polygon.

**Source:** Telangana Remote Sensing Applications Centre (TGRAC) feature
used for the Amrabad Reserved Forest component.

**Important naming rule:** This candidate must not be described as the
entire Nallamala Forest or as the complete Amrabad Tiger Reserve. The
project is studying the selected Amrabad component.

**Decision:** Retain the component and use precise naming consistently
in the website, metadata, maps and reports.

**Boundary status:** Candidate. Confirm the source feature's exact
forest-block scope and its relationship to the intended study area.

### 5.6 Periyar Tiger Reserve --- include the buffer

**Selected scope:** The complete Periyar Tiger Reserve, including its
buffer.

**Project decision:** The project does not need to exclude the buffer.
Including the buffer is acceptable and may provide useful context for
vegetation-change monitoring around the core habitat.

**Published reference figures used in the review:** Approximately 925
km² total, comprising about 881 km² core and 44 km² buffer.

**Current candidate:** Approximately 783.295 km² in the project's
projected-area metadata. It contains two valid polygon features sourced
from NTCA material and labelled National Park and Sanctuary.

**Problem:** The current two-feature candidate has not been shown to
cover the complete Tiger Reserve, including the full core and buffer. It
must not be treated as the complete 925 km² reserve boundary without
further evidence.

**Decision:** Keep Periyar Tiger Reserve in the project. The intended
AOI is the complete reserve, core plus buffer. Preserve core and buffer
as separate layers if suitable official geometries can be obtained, and
also maintain a combined outer study boundary for analysis.

**Boundary status:** Current candidate is incomplete for the selected
scope. Obtain or reconstruct the complete authoritative core and buffer
boundary. Do not enlarge the existing polygon merely to match the
published area.

### 5.7 Nilgiri Biosphere Reserve --- selected Core Zone component

**Selected scope:** One connected component within the Nilgiri Biosphere
Reserve Core Zone: **Feature 2, Part 6** from the simplified UNESCO
zonation geometry.

**Project decision:** The project will not analyse the entire Nilgiri
Biosphere Reserve or all seven disconnected Core Zone components in the
current phase. It will focus on the selected Part 6 component to keep
the satellite-processing area, data storage and website visualisation
manageable.

**Current candidate:** Approximately 517.091 km² in the project's
projected-area metadata. It is one valid Polygon.

**Naming rule:** Do not call this the entire Nilgiri Biosphere Reserve
or the complete Nilgiri Core Zone. Use a clear label such as:

> Nilgiri Biosphere Reserve --- Selected Core Zone Study Area (Feature
> 2, Part 6)

Suggested website description:

> This project examines a selected connected component within the Core
> Zone of the Nilgiri Biosphere Reserve. The analysis is limited to this
> defined study area and does not represent the entire Biosphere Reserve
> or the complete Core Zone.

**Source limitation:** The component comes from a simplified UNESCO
zonation dataset. No separate official published area for Part 6 has
been identified. The simplified geometry and parent-zone area figures do
not perfectly reconcile.

**Decision:** Retain Part 6 as the chosen project study scope. Preserve
the original UNESCO geometry and the other components as reference data.
Verify the selected component's position and shape against the best
available authoritative zonation map before final AOI approval.

**Boundary status:** Selected candidate, not yet finally geographically
verified.

### 5.8 Bhitarkanika Wildlife Sanctuary

**Selected scope:** Bhitarkanika Wildlife Sanctuary.

**Current candidate:** Approximately 695.292 km² in the project's
projected-area metadata, derived from an NCSCM source boundary.

**Reference comparison:** The 2020 rationalised notification area used
in the project review is approximately 673 km².

**Additional candidate:** The project also contains a separate
reconstruction based on coordinates in the 2020 notification. Its
measured area is approximately 721.059 km², and some coordinate pairs
have discrepancies requiring investigation.

**Decision:** Keep Bhitarkanika in the project. Preserve the NCSCM
candidate and the notification-based reconstruction separately. Do not
select one merely because its area is closer to the published figure.

**Boundary status:** Conditional; reconcile the candidate geometry with
the 2020 notification schedule and map before approval. Ensure the study
boundary represents the Wildlife Sanctuary, not only the National Park
polygon.

## 6. Current candidate-area summary

The following are approximate areas recorded in the project's
projected-area metadata. They are not all approved final areas.

  ------------------------------------------------------------------------
  Study region                  Candidate area (km²) Current status
  --------------------- ---------------------------- ---------------------
  Great Himalayan                            832.019 Conditional
  National Park                                      

  Dudhwa National Park                       771.276 Candidate; correct
                                                     scope unresolved

  Sariska Tiger Reserve                    1,249.027 Conditional

  Kanha National Park                        933.245 Strong candidate;
                                                     source review pending

  Amrabad Reserved                         1,896.988 Candidate; component
  Forest component                                   scope must remain
                                                     explicit

  Periyar Tiger Reserve                      783.295 Incomplete for
                                                     intended full reserve
                                                     scope

  Nilgiri selected Core                      517.091 Selected component;
  Zone component                                     source verification
                                                     pending

  Bhitarkanika Wildlife                      695.292 Conditional; 2020
  Sanctuary                                          notification
                                                     reconciliation
                                                     pending
  ------------------------------------------------------------------------

Area figures should always be accompanied by their measurement method
and CRS. Projected-area values and WGS84 geodesic values may differ
slightly.

## 7. What has been prepared so far

The uploaded project archive contained forest folders with boundary,
metadata and references subfolders. The review found candidate GeoJSON
and KML files for the eight study regions, together with supporting
metadata and source-reference files.

The archive also included additional boundary material for some regions,
including: - source GeoJSON and KML files; - shapefile components and
shapefile ZIPs; - coordinate CSV files; - the Bhitarkanika 2020
notification coordinate reconstruction; - the Nilgiri source zonation
geometry and selected Part 6 candidate.

The candidate GeoJSON files were reopened and checked for basic geometry
integrity. They were valid and non-empty at the time of review. This is
a technical file check, not proof that the boundaries are legally or
geographically exact.

## 8. Boundary approval workflow

The following workflow should be followed before an AOI is marked as
final.

1.  **Confirm the study scope.** Write down the exact protected-area or
    forest-component category being studied.
2.  **Identify the authoritative source.** Prefer the relevant
    government notification, official map, official geospatial layer or
    responsible department dataset.
3.  **Record source details.** Save the organisation, title, URL, date,
    access date, scale/resolution where available, CRS and reuse/licence
    information.
4.  **Preserve the original source.** Do not overwrite the source
    boundary.
5.  **Compare geometries in GIS.** Load the source and candidate in QGIS
    or another suitable GIS tool and overlay them.
6.  **Check the differences.** Look for missing areas, extra areas,
    displaced edges, disconnected components and differences in
    core/buffer coverage.
7.  **Record the outcome.** Mark the boundary as approved, conditional,
    or not approved, and explain why.
8.  **Create the approved AOI separately.** Only after the review should
    a clearly named approved AOI be created.
9.  **Update project records.** Update the forest registry, master data
    manifest and boundary register consistently.
10. **Use the approved AOI for production analysis.** Apply the same
    approved geometry across the yearly satellite workflow.

Do not create an artificial boundary to force the GIS area to equal a
published area. Do not use a buffer or dissolve operation to conceal a
scope mismatch.

## 9. Current priority work

The next boundary tasks are:

1.  **Periyar:** Obtain the complete Tiger Reserve boundary, including
    core and buffer.
2.  **Nilgiri:** Verify the selected Feature 2, Part 6 geometry against
    the best available authoritative Core Zone zonation map. Keep the
    selected component scope; do not expand to the entire Core Zone for
    the current project phase.
3.  **Dudhwa:** Retain the National Park and its below-500 km²
    exception, but resolve the mismatch between the current 771 km²
    candidate and the published National Park extent.
4.  **Bhitarkanika:** Reconcile the NCSCM candidate and notification
    reconstruction with the 2020 notification.
5.  **Great Himalayan and Sariska:** Resolve the area/source
    discrepancies through authoritative boundary comparison.
6.  **Kanha and Amrabad:** Complete scope/source confirmation and final
    spatial review.

## 10. Rules for future project changes

-   Do not silently change the eight selected study regions.
-   Do not remove Dudhwa because it is below 500 km².
-   Do not expand Nilgiri to the entire Core Zone or Biosphere Reserve
    unless the project scope is deliberately revised.
-   Do not describe Nilgiri Part 6 as the entire Biosphere Reserve or
    Core Zone.
-   Do not describe the current Periyar candidate as the complete Tiger
    Reserve until the full core and buffer extent is established.
-   Do not overwrite original source files or candidate boundaries.
-   Record every boundary revision, source change and approval decision.
-   Keep the forest registry, manifest, boundary register, metadata and
    website labels consistent.
-   Keep candidate and approved AOIs clearly distinguishable.

## 11. Final project position

The eight study regions are selected for Forest Watch India. The project
has also made specific scope decisions:

-   Dudhwa National Park is retained as the only accepted below-500 km²
    exception.
-   Periyar is intended to include the complete Tiger Reserve, including
    its buffer.
-   Nilgiri is limited to the selected Core Zone component, Feature 2
    Part 6, to keep processing and visualisation manageable.
-   Nallamala is represented by the selected Amrabad Reserved Forest
    component, not the entire Nallamala landscape.
-   Kanha refers to the National Park, not the entire Tiger Reserve.

The current boundary files are candidates. Final approval requires
geographical comparison against authoritative sources. Once that is
complete, the approved AOIs will become the fixed spatial basis for the
2017--2026 satellite analysis.

------------------------------------------------------------------------

**Suggested repository location**

`documentation/forest_projects/FOREST_SELECTION_AND_AOI_DECISIONS.md`

**Suggested Git commit message**

`docs: record forest selection and AOI boundary decisions`
