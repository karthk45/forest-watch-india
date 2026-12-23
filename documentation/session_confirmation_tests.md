# Forest Watch India — November–February Observation Window Finalisation

**Project:** Forest Watch India  
**Pilot region:** Nallamala Forest (initial small test area)  
**Decision date:** 23 December 2026  
**Status:** November–February adopted as the project's common observation window; full-boundary validation remains pending for each forest.

---

## 1. Why we needed to choose one season

Forest Watch India is intended to monitor vegetation conditions and possible forest-cover changes across eight Indian forest regions from 2017 to 2026.

To compare one year with another fairly, we need to observe each forest at a consistent time of year. Vegetation changes naturally with seasons. For example, the same area can look greener in one part of the year and drier in another even when the forest itself has not been permanently lost.

We therefore tested possible observation windows before creating the historical satellite dataset. The goal was to choose **one common window for all eight forests**, not a different best-looking season for each forest.

## 2. We selected Nallamala as the pilot area

Instead of immediately processing all eight forests, we first used a small test area in Nallamala. This let us test the satellite data, cloud masking, image compositing and area calculations before scaling the method up.

The initial test rectangle was approximately 32.94 km². The later final coverage calculation measured the rasterised part of this same rectangle on a fixed 10 m analysis grid, giving approximately 32.8294 km².

**Why this mattered:** If the method did not work on a small test area, repeating the same mistake across eight large regions would waste time and produce unreliable results.

## 3. We selected the satellite dataset

We used the Google Earth Engine collection:

`COPERNICUS/S2_SR_HARMONIZED`

This is Sentinel-2 Level-2A surface-reflectance imagery. We used the red band (`B4`) and near-infrared band (`B8`) for NDVI.

NDVI is calculated as:

\[
NDVI = \frac{B8 - B4}{B8 + B4}
\]

The project uses NDVI as a vegetation-condition indicator. NDVI is not, by itself, proof that a pixel is forest or that a forest has been deforested.

## 4. We compared three possible observation windows

The first experiment compared these date windows for each observation year:

| Candidate window | Dates used for observation year `Y` |
|---|---|
| January–April | 1 January `Y` to 1 May `Y` (end date excluded) |
| October–December | 1 October `Y` to 1 January `Y+1` (end date excluded) |
| November–February | 1 November `Y-1` to 1 March `Y` (end date excluded) |

We tested three scene-level cloud limits:

- Less than 20% cloud cover
- Less than 40% cloud cover
- Less than 60% cloud cover

Across 10 observation years, three seasons and three cloud limits, this produced **90 season/year/cloud-limit combinations**.

For each combination, the experiment recorded the number of available scenes, valid area, valid-pixel percentage and NDVI statistics (mean, 10th percentile, median and 90th percentile).

## 5. The first comparison showed that November–February had enough imagery

The initial season summary at the strictest tested scene-cloud limit (below 20%) was:

| Candidate window | Average scenes per year | Minimum scenes in a year | Average NDVI in the pilot area |
|---|---:|---:|---:|
| January–April | 16.8 | 5 | 0.3591 |
| November–February | 12.0 | 6 | 0.5044 |
| October–December | 5.5 | 2 | 0.6381 |

These values helped us compare data availability and the seasonal vegetation signal.

**How we interpreted this:**

- October–December had the fewest scenes on average and only two in its least-supported year. That made it a less attractive choice for a consistent multi-year composite.
- November–February had at least six scenes in every tested year at the below-20% scene-cloud limit. This gave us a practical number of observations to build seasonal composites.
- January–April had more scenes on average, but the project still needed to choose one consistent seasonal window. The average NDVI values are seasonal measurements, not a score proving that one season is scientifically better.

We treated November–February as the leading candidate and then checked whether its satellite observations were actually usable after pixel-level cloud and shadow masking.

## 6. We fixed the initial cloud and shadow masking rule

Sentinel-2 Level-2A includes a Scene Classification Layer (SCL). Each SCL pixel has a class describing the type of surface or atmospheric condition detected.

For the pilot, we removed these classes:

| SCL class | Meaning | Action |
|---:|---|---|
| 3 | Cloud shadow | Mask |
| 8 | Cloud, medium probability | Mask |
| 9 | Cloud, high probability | Mask |
| 10 | Cirrus cloud | Mask |

The scene-level cloud filter and SCL mask do different jobs:

- The **20% scene-cloud filter** rejects scenes whose overall cloud percentage is too high.
- The **SCL pixel mask** removes identified cloud, cirrus and cloud-shadow pixels within the selected scenes.

A scene can have a non-zero overall cloud percentage while the small pilot area itself has no pixels in the SCL classes we mask. That is why we checked the actual SCL pixels in the study area rather than relying only on the scene-level cloud percentage.

## 7. We inspected individual scenes to test the masking rule

We inspected representative scenes and their SCL class distributions. Two November 2022 examples showed why individual scenes can have very different usable coverage:

| Scene date | Cloud shadows (class 3) | Medium cloud (class 8) | High cloud (class 9) | Total pixels in masked classes |
|---|---:|---:|---:|---:|
| 9 November 2022 | 28.00% | 16.00% | 23.48% | 67.48% |
| 29 November 2022 | 0% | 0% | 0% | 0% |

For 9 November, the individual-scene coverage diagnostic measured about **32.44%** valid coverage in the test area. For 29 November, it measured about **99.66%**. A 29 January 2023 scene also had no pixels in the four masked classes.

This was an important finding: **not every individual image needs to cover the whole study area**. A seasonal composite can use clear observations from other dates to fill places obscured in one scene.

## 8. We checked the November–February image availability year by year

We then checked the November–February window for all 10 observation years using the below-20% scene-cloud filter.

| Observation year | Exact date window | Available scenes |
|---:|---|---:|
| 2017 | 1 Nov 2016 – 1 Mar 2017 | 6 |
| 2018 | 1 Nov 2017 – 1 Mar 2018 | 8 |
| 2019 | 1 Nov 2018 – 1 Mar 2019 | 14 |
| 2020 | 1 Nov 2019 – 1 Mar 2020 | 13 |
| 2021 | 1 Nov 2020 – 1 Mar 2021 | 18 |
| 2022 | 1 Nov 2021 – 1 Mar 2022 | 13 |
| 2023 | 1 Nov 2022 – 1 Mar 2023 | 13 |
| 2024 | 1 Nov 2023 – 1 Mar 2024 | 10 |
| 2025 | 1 Nov 2024 – 1 Mar 2025 | 9 |
| 2026 | 1 Nov 2025 – 1 Mar 2026 | 16 |

Every tested season-year had at least six scenes. The average was 12 scenes per year.

### A note about 2017

The initial experiment CSV labelled the 2017 November–February window as unavailable because it used a broad assumption about the general start date of the Sentinel-2 Level-2A archive. A later query of the actual Nallamala test area found six matching scenes in the 1 November 2016–1 March 2017 window. Therefore, the earlier unavailable label was not correct for this specific test area.

This does not mean early Level-2A coverage is complete everywhere. The availability of early observations must still be checked separately for each forest boundary.

## 9. We resolved the suspicious coverage result

The first experiment reported exactly **99.661519%** valid coverage for many different seasons, years and cloud limits. Because the value repeated so precisely, we did not accept it without checking.

We investigated it in stages:

1. We calculated valid coverage for individual scenes. This showed that some individual scenes had substantially lower coverage, including the 9 November 2022 scene.
2. We inspected SCL class histograms. The November 9 scene contained cloud-shadow and cloud classes that the mask was designed to remove, while November 29 did not.
3. We compared the individual-scene results with the seasonal-composite idea. Other dates can supply clear pixels where one date is cloudy.
4. We rebuilt the coverage calculation so that total area and valid area were measured on the same fixed raster grid.

### The technical correction

An earlier code attempt compared valid pixel area with the geometric ROI area. These were not measured in exactly the same way, which produced the repeated value near 99.66% and a misleading apparent gap.

A subsequent attempt to use `projection.transform().getInfo()` as `crsTransform` failed because Earth Engine returned an affine projection object, not the six-number list expected by that argument.

The final working calculation removed `crsTransform` and used the same explicit settings for all area reductions:

- CRS: `EPSG:32644`
- Scale: 10 metres
- Same region geometry
- Same `ee.Image.pixelArea()` area image

It measured total area, unmasked composite coverage and SCL-masked composite coverage on the same grid. This made the percentages directly comparable.

## 10. Final November–February composite coverage result

The final uploaded validation CSV reports the following measurements:

| Observation year | Scenes | Rasterised ROI area (km²) | Unmasked composite area (km²) | SCL-valid composite area (km²) | SCL-valid coverage |
|---:|---:|---:|---:|---:|---:|
| 2017 | 6 | 32.829442 | 32.829442 | 32.829442 | 100% |
| 2018 | 8 | 32.829442 | 32.829442 | 32.829442 | 100% |
| 2019 | 14 | 32.829442 | 32.829442 | 32.829442 | 100% |
| 2020 | 13 | 32.829442 | 32.829442 | 32.829442 | 100% |
| 2021 | 18 | 32.829442 | 32.829442 | 32.829442 | 100% |
| 2022 | 13 | 32.829442 | 32.829442 | 32.829442 | 100% |
| 2023 | 13 | 32.829442 | 32.829442 | 32.829442 | 100% |
| 2024 | 10 | 32.829442 | 32.829442 | 32.829442 | 100% |
| 2025 | 9 | 32.829442 | 32.829442 | 32.829442 | 100% |
| 2026 | 16 | 32.829442 | 32.829442 | 32.829442 | 100% |

For this small Nallamala test area, every November–February seasonal median composite had valid B4 and B8 observations across the full rasterised study area after the SCL mask.

**What 100% means here:** At every pixel in the rasterised test area, the seasonal composite had at least one valid observation for the bands used in the calculation after masking. It does not mean that every individual satellite scene was cloud-free, that every pixel had the same number of observations, or that all image-quality issues have been eliminated.

## 11. The final project observation protocol

Based on the pilot tests, we adopted November–February as the common observation window for all eight forests.

| Parameter | Adopted setting |
|---|---|
| Common observation window | November–February |
| Date window for observation year `Y` | 1 November `Y-1` to 1 March `Y` (end date excluded) |
| Satellite data | Sentinel-2 Level-2A Surface Reflectance |
| Earth Engine collection | `COPERNICUS/S2_SR_HARMONIZED` |
| Scene-level cloud filter | `CLOUDY_PIXEL_PERCENTAGE < 20` |
| SCL classes masked | 3, 8, 9 and 10 |
| Seasonal composite | Median composite |
| Primary vegetation index | NDVI, calculated from B8 and B4 |

The same seasonal definition and processing settings will be used for every forest and observation year unless a documented data-availability issue requires a quality flag or an exception.

## 12. What has been finalised — and what has not

### Finalised

- November–February is the common project observation window.
- The year-label convention is fixed: observation year `Y` uses imagery from November of `Y-1` through February of `Y`.
- Sentinel-2 Level-2A Harmonized is the selected satellite collection for this workflow.
- The initial scene-cloud filter is below 20%.
- The SCL classes 3, 8, 9 and 10 are masked.
- The seasonal composite method is median.
- NDVI is the primary vegetation index for the initial analysis.

### Still required before claiming all eight forests are validated

- Run the same image-availability and coverage checks on each **complete forest boundary**, not only the small Nallamala test rectangle.
- Check that each forest has adequate observations for every year. Record low-scene-count or incomplete years rather than silently treating them as normal.
- Inspect the quality and temporal spread of observations in each composite. Full pixel coverage alone does not guarantee equal observation quality.
- Confirm any early-year archive limitations separately for each forest.
- Only after those checks should we describe the common protocol as validated across all eight forests.

## 13. Final conclusion

The Nallamala pilot demonstrated that November–February provides multiple Sentinel-2 scenes in every tested year from 2017 to 2026 and that, in the small test area, the SCL-masked seasonal median composite achieved 100% valid coverage on a consistent 10 m raster grid.

Therefore, **November–February is adopted as the fixed observation window for Forest Watch India**. The decision is final as a project-wide methodology choice. However, the 100% coverage result applies only to the tested Nallamala area; each full forest boundary still requires its own coverage validation.

---

## Supporting experiment files

The following files were produced during this finalisation work:

- `nallamala_season_cloud_metrics.csv` — year-, season- and cloud-limit-level experiment results.
- `nallamala_season_summary.csv` — summary comparison of the three candidate seasons.
- `nallamala_individual_image_coverage.csv` — individual-scene coverage checks for selected 2023 scenes.
- `nallamala_scl_diagnostic.csv` — SCL class distributions for representative scenes.
- `nallamala_jan_apr_scene_summary.csv` — SCL summary for the January–April 2023 comparison scenes.
- `nallamala_nov_feb_coverage_validation.csv` — final November–February coverage validation across 2017–2026 on a consistent 10 m grid.

**Documentation note:** Keep the CSV files with the experiment records. This Markdown file explains the reasoning and decisions; it does not replace the raw results.
