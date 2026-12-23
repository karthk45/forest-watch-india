# Forest Watch India — Project Roadmap

This roadmap tracks what has been completed, what is currently in progress, and what remains planned. Future phases are marked clearly and must not be treated as complete until verified outputs exist.

**Last Updated:** 2026-12-23

---

## Status Summary

| Phase | Focus Area | Status |
| :--- | :--- | :--- |
| **Phase 1** | Setup, Pilot Selection & Initial Data Exploration | Completed |
| **Phase 2** | Coverage Checks & Baseline Validation | In Progress |
| **Phase 3** | Segmentation Modeling (e.g., U-Net) | Not Started |
| **Phase 4** | Multi-Year Change Detection & Forest-Area Calculation | Not Started |
| **Phase 5** | Website / Visualization & Final Packaging | Not Started |

---

## Phase 1 — Setup, Pilot Selection & Initial Data Exploration (`Completed`)

- [x] Create project folder structure (`Forest-Watch-India`).
- [x] Set up **Google Earth Engine (GEE)** and connect it to **Google Colab**.
- [x] Select **Nallamala** as the pilot study area.
- [x] Define the **large study region** and the smaller **~32.943 km² test region**.
- [x] Retrieve **Sentinel-2 Level-2A** surface reflectance imagery.
- [x] Apply **SCL cloud and shadow masking**.
- [x] Run initial **NDVI composite** experiment.
- [x] Compare **January–April**, **October–December**, and **November–February** windows (preliminary mean NDVI ≈ **0.359**, **0.638**, and **0.504**, respectively).
- [x] Test **20%**, **40%**, and **60%** scene cloud limits.
- [x] Record provisional selections: **November–February** (primary), **January–April** (secondary comparison), **20%** (initial cloud-limit candidate).
- [x] Resolve initial **Earth Engine aggregation error**.
- [x] Fix **reducer dictionary-key error**.
- [x] Run diagnostic confirmation that **valid NDVI pixels** exist after masking.
- [x] Verify **six (6) early Level-2A observations** in the **November 2016–February 2017** window.

---

## Phase 2 — Coverage Checks & Baseline Validation (`In Progress`)

- [ ] Measure **valid-pixel coverage** (%) for 20%, 40%, and 60% cloud limits across both the ~32.943 km² test region and the large study region.
- [ ] Compare coverage across multiple years (starting with the November 2016–February 2017 baseline window and subsequent years).
- [ ] Perform **reference-based threshold validation** to check how well NDVI separates forest from non-forest areas across candidate seasons.
- [ ] Finalize the **primary/secondary seasons**, **cloud-limit threshold**, and exact **SCL masking classes**.
- [ ] Update `documentation/research-notes.md` and `documentation/methodology.md` with finalized parameters, exact collection IDs, and reproducible Colab code details.
- [ ] Decide on additional spectral indices if NDVI alone shows limitations (e.g., dry-season confusion or shadows).

---

## Phase 3 — Segmentation Modeling (`Not Started`)

- [ ] Design and prepare labeled training/validation/test datasets in `data/training/`.
- [ ] Implement and evaluate a baseline segmentation approach before training deep models.
- [ ] Develop, train, and evaluate a **U-Net** (or comparable) segmentation pipeline in PyTorch (`src/segmentation/`).
- [ ] Track quantitative evaluation metrics and inspect qualitative prediction maps (`outputs/predictions/`).

*Note: No U-Net model has been built, trained, or evaluated yet.*

---

## Phase 4 — Change Detection & Annual Forest-Area Calculation (`Not Started`)

- [ ] Generate consistent multi-year composites using the validated seasonal and cloud-masking configuration.
- [ ] Implement multi-year **change detection** logic (`src/change_analysis/`) and export diagnostic maps (`outputs/change_maps/`).
- [ ] Validate detected changes against reference observations to estimate false positives/negatives.
- [ ] Compute **annual forest-area estimates** with documented assumptions and uncertainty notes.

*Note: Neither change detection nor annual forest-area calculations have been completed yet.*

---

## Phase 5 — Website & Communication (`Not Started`)

- [ ] Export finalized, lightweight geospatial summaries and visualizations to `website/data/`.
- [ ] Build the project web interface in `website/` (`index.html`, `css/`, `js/`).
- [ ] Write automated checks/tests in `tests/` for core data-processing scripts.
- [ ] Prepare final project report and reproducible setup instructions.

*Note: Website development has not been started yet (only the folder structure and placeholder `index.html` exist).*