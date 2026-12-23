# Forest Watch India — Methodology

**Status:** Draft baseline methodology covering data acquisition, cloud masking, compositing, and diagnostic checks completed so far. Downstream modeling, change detection, annual forest-area estimation, and web visualization steps are **not yet implemented or validated**.

---

## 1. Platform & Workflow Overview

Processing is currently prototyped using:
- **Google Earth Engine (GEE):** Cloud platform used for filtering, masking, compositing, and summarizing satellite imagery server-side.
- **Google Colab:** Interactive Python notebook environment connected to GEE for running experiments and inspecting diagnostic results.

The current experimental pipeline covers only the foundational data stage:

1. Define pilot study region and smaller test region.
2. Retrieve Sentinel-2 Level-2A imagery for selected date windows and cloud limits.
3. Apply SCL-based cloud and shadow masking.
4. Compute NDVI and generate an initial seasonal composite.
5. Run reducer-based statistics and valid-pixel diagnostics.

---

## 2. Study Area Definition

- **Pilot area:** Nallamala.
- **Large study region:** Represents the broader pilot area for eventual scaling.
- **Test region (~32.943 km²):** Smaller footprint used during early development to verify data retrieval, masking logic, reducer outputs, and seasonal behavior quickly before running larger jobs.

---

## 3. Satellite Data Source

- **Dataset:** Sentinel-2 **Level-2A** (surface reflectance).
- **Why Level-2A:** Level-2A imagery corrects for atmospheric effects (unlike raw top-of-atmosphere data), which improves comparability across different dates and seasons.
- **Early-archive check:** Six (6) early Level-2A observations were verified in the **November 2016–February 2017** window.

*(Record the exact GEE image collection ID, spatial resolution/scale parameter, and CRS used in the Colab notebook when locking the final pipeline.)*

---

## 4. Preprocessing: SCL Cloud & Shadow Masking

- **Approach:** Use Sentinel-2's **Scene Classification Layer (SCL)** band to mask out clouds and cloud shadows before compositing or computing regional statistics.
- **Why masking matters:** Unmasked clouds reflect strongly and distort spectral indices, while cloud shadows artificially darken pixels and can mimic water or dense vegetation/change errors.

*(Document the exact list of retained/excluded SCL class codes once reviewed against reference imagery.)*

---

## 5. Vegetation Index & Initial Compositing

- **Index:** **NDVI (Normalized Difference Vegetation Index)**, commonly calculated from Sentinel-2 Near-Infrared (NIR, Band 8) and Red (Band 4) reflectance:

  $$\text{NDVI} = \frac{\text{NIR} - \text{Red}}{\text{NIR} + \text{Red}}$$

- Values typically range from `-1` to `+1`, where higher positive values generally indicate denser, greener vegetation.
- **Compositing:** Multiple masked observations within a seasonal window are combined into an initial composite to reduce the impact of missing/masked pixels and single-date noise.

*(Record the exact composite reducer — e.g., median or mean — and exact cloud-filtering metadata field used once finalized in code.)*

---

## 6. Experimental Design: Seasons & Cloud Limits

### 6.1 Seasonal Windows Tested
- **January–April** (preliminary mean NDVI ≈ **0.359**)
- **October–December** (preliminary mean NDVI ≈ **0.638**)
- **November–February** (preliminary mean NDVI ≈ **0.504**)

### 6.2 Cloud Limits Tested
- **20%**
- **40%**
- **60%**

### 6.3 Provisional Selections (Subject to Change)
- **Provisional primary season:** **November–February**
- **Secondary comparison season:** **January–April**
- **Initial cloud-limit candidate:** **20%**

> **Decision Gate:** None of these selections are final. Before locking them for production runs, the project must complete:
> 1. **Valid-pixel coverage analysis** across both the test region and the large study region for each season and cloud limit (ensuring strict filtering does not leave excessive data gaps).
> 2. **Reference-based threshold validation** comparing NDVI composites against verified reference data (to confirm that the chosen season separates target forest cover reliably and to justify any threshold values).

---

## 7. Quality Checks & Diagnostics

The following verification checks are part of the current baseline workflow:

- **Aggregation sanity check:** Verify that GEE aggregation operations succeed without errors on the filtered, masked collection and target geometry.
- **Reducer output key inspection:** Inspect the dictionary returned by GEE reducers before reading statistic keys (preventing dictionary-key mismatch errors).
- **Valid NDVI pixel confirmation:** Confirm that the masked NDVI composite contains valid, unmasked pixels over the test region before trusting summary statistics.
- **Temporal availability check:** Count available Sentinel-2 Level-2A observations for early target windows (e.g., 6 early observations verified for November 2016–February 2017).

---

## 8. Scope Boundaries & Current Limitations

The following components are **planned future phases** and are **not** part of the completed methodology yet:

- Deep-learning segmentation (e.g., **U-Net**)
- Multi-year **change detection**
- **Annual forest-area calculations**
- **Interactive website / dashboard development**

At this stage, no accuracy metrics, validated forest masks, or deforestation/afforestation estimates exist.