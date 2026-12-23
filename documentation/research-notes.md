# Forest Watch India — Research Notes

**Session Date:** 2026-12-23  
**Pilot Region:** Nallamala  
**Status:** Early exploration and baseline validation (no modeling, change detection, annual area calculation, or website implementation completed yet).

---

## 1. Environment & Platform Setup

- Set up **Google Earth Engine (GEE)** and connected it to **Google Colab** to run geospatial queries without downloading large raw satellite archives locally.
- Note for future reference: Earth Engine executes computations on Google's servers rather than inside Colab's local Python memory, which affects how data aggregation and dictionary outputs behave during debugging.

---

## 2. Pilot Area Selection

- Selected **Nallamala** as the pilot region for testing the initial Sentinel-2 workflow.
- Defined two spatial scopes for experimentation:
  - **Large study region:** Used to represent the broader Nallamala area of interest.
  - **Test region (~32.943 km²):** A smaller subset used for faster iteration, cloud-masking checks, seasonal NDVI comparisons, and diagnostic verification.

*(Exact boundary files/coordinates and asset identifiers should be linked here once finalized and stored in `data/boundaries/`.)*

---

## 3. Data Retrieval & Cloud Masking Notes

- Retrieved **Sentinel-2 Level-2A** surface reflectance imagery through Google Earth Engine. Level-2A products are already atmospherically corrected, making pixel values better suited for comparing vegetation across dates than raw top-of-atmosphere imagery.
- Applied **SCL (Scene Classification Layer)** masking to remove clouds and cloud shadows prior to computing composites.
- Built an initial **NDVI (Normalized Difference Vegetation Index)** composite experiment to inspect vegetation signal quality across different time windows and cloud-cover filters.

---

## 4. Seasonal Window & Cloud-Limit Experiments

### 4.1 Tested Parameters
- **Seasonal windows compared:**
  - January–April
  - October–December
  - November–February
- **Scene-level cloud limits tested:** 20%, 40%, and 60%.

### 4.2 Preliminary Seasonal NDVI Results

| Seasonal Window | Approximate Mean NDVI | Current Role (Provisional) |
| :--- | :---: | :--- |
| **January–April** | **0.359** | Secondary comparison season |
| **October–December** | **0.638** | Tested, not selected as provisional primary |
| **November–February** | **0.504** | Provisional primary season |

### 4.3 Initial Seasonal Observations
- **October–December** produced the highest preliminary mean NDVI (≈ 0.638), reflecting stronger post-monsoon greenness.
- **January–April** produced the lowest preliminary mean NDVI (≈ 0.359), consistent with drier conditions and lower canopy/understory greenness.
- **November–February** fell between the other two windows (≈ 0.504), making it a reasonable provisional primary candidate to balance vegetation signal and seasonal consistency.
- **20%** was recorded as the initial cloud-limit candidate, as stricter cloud filtering favors cleaner pixels (subject to confirming that enough valid observations remain across the entire region).

> **Important:** These seasonal choices and the 20% cloud-limit candidate are **provisional, not final**. They must be revisited after completing valid-pixel coverage analysis and reference-based threshold validation.

*(Note: Exact year range(s), per-cloud-limit breakdown tables, and valid-pixel percentages for each window should be recorded here once exported from Colab.)*

---

## 5. Early Archive Verification

- Verified that **six (6) early Sentinel-2 Level-2A observations** are available within the **November 2016–February 2017** window for the tested setup.
- This confirms early multi-year baseline availability in the November–February window, though observation count alone does not yet guarantee complete cloud-free spatial coverage.

---

## 6. Debugging & Technical Issues Resolved

| Issue | What Went Wrong (Conceptually) | Resolution & Lesson Learned |
| :--- | :--- | :--- |
| **Earth Engine aggregation error** | A server-side aggregation operation failed when attempting to summarize imagery over the study region in GEE. | Resolved the aggregation step so seasonal statistics could execute properly. Always check band consistency, geometry scale, and masking before reducing collections or images in Earth Engine. |
| **Reducer dictionary-key error** | Accessing the summary statistic from the dictionary returned by an Earth Engine reducer failed due to a key mismatch. (In GEE, reducer output keys depend on the input band name and reducer naming rules.) | Corrected the dictionary key lookup to match the actual key returned by the reducer. Always print/inspect the returned reducer dictionary before indexing into it. |
| **Valid NDVI pixel verification** | Needed to confirm that SCL masking and compositing had not accidentally removed all usable pixels, leaving an empty or null composite. | Ran a diagnostic check that **confirmed valid NDVI pixels** are present in the masked composite. |

*(Exact Colab error messages and code snippets can be added here directly from the notebook for reproducibility.)*

---

## 7. Open Questions & Next Checks

- What percentage of the **large study region** and **~32.943 km² test region** has valid (unmasked) pixels under the 20%, 40%, and 60% cloud limits?
- Does the **20%** cloud limit drop too many images in cloudier years (especially early archive windows such as Nov 2016–Feb 2017)?
- How sensitive are forest vs. non-forest separations to choosing **November–February** versus **January–April** or **October–December**?
- What NDVI (or multi-index) threshold values match verified reference samples?
- Which exact SCL class values should be formally standardized and documented as masked vs. retained?