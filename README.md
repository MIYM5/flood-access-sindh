# Flood-Induced Loss of Healthcare Access in Northern Sindh — Code and Data

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24774974.svg)](https://doi.org/10.5281/zenodo.24774974)

This repository holds the code, derived labels and result tables for the article

> A. H. Sodhro and M. I. Y. Mughal, "Toward Early Warning of Flood-Induced Loss of Healthcare Access—Transferable and Federated Forecasting from Open Satellite Data," submitted to *Urban Science* (MDPI), Special Issue "Data-Driven Urban Mobility: Advancing Sustainable, Inclusive and Healthy Cities".

The study forecasts the **onset of flood-induced loss of healthcare access** (a populated 1 km cell crossing 60 min of travel to the nearest functioning facility) up to 12 days ahead in nine districts of northern Sindh, Pakistan. Labels are built for the 2022, 2024 and 2025 monsoon floods from open Sentinel-1 flood maps, OpenStreetMap roads and open facility registries. The models are evaluated on floods and districts that were never seen in training, trained in a federated manner across district clients, and audited for equity across wealth quintiles.

All inputs are public. No personal or patient data are used.

**New to the topic?** Start with the [beginner's guide](docs/TUTORIAL.md): every step, platform, experiment, figure and table explained with everyday examples.

## Repository layout

```
notebooks/
  01_GFM_flood_maps.ipynb          GFM ensemble flood extent from the EODC STAC catalogue -> 6-day, 50 m composites (2022-2025)
  02_access_labels.ipynb           three-source flood fusion, road network, travel time, 2SFCA, onset labels, 4 label scenarios
  03_forecasting_experiments.ipynb experiments E1-E12 (transfer, strict test, AoA, label sensitivity, FL, equity, SHAP,
                                   GraphSAGE, robustness, travel-time and UNOSAT benchmarks)
figures/
  gen.py, map.py, map_points.csv   generators of the TikZ/PGFPlots figures of the article
  figstyle.tex                     shared preamble (Okabe-Ito palette, PGFPlots settings)
  tex/fig_*.tex                    the nine figures; \input them after figstyle.tex
docs/
  TUTORIAL.md                      plain-language guide to the whole study, with all nine figures
results/
  labels/                          per-district peaks, source shares, GFM-SAR agreement, window logs (from notebook 02)
  model/                           experiment tables E1-E12 (from notebook 03)
```

## How to reproduce

The notebooks are written for **Google Colab** and keep every intermediate file on Google Drive under `MyDrive/flood_access_pilot/`. Each stage caches its outputs, so an interrupted run resumes where it stopped.

1. **Flood maps** — run `01_GFM_flood_maps.ipynb`. No account is needed; only the pixels inside the study box are read from the public GFM Cloud-Optimised GeoTIFFs.
2. **Access labels** — run `02_access_labels.ipynb`. It needs
   - a Google Earth Engine project (set `GEE_PROJECT`) for IMERG, WorldPop, GHSL, SRTM, MERIT Hydro and JRC layers;
   - the OCHA COD-AB boundaries for Pakistan and the HDX *Pakistan Health Facilities* layer, downloaded once into `flood_access_pilot/extra/`.
   The label tag printed by the notebook (`x1_fd59ee` in the article) identifies the exact configuration.
3. **Experiments** — run `03_forecasting_experiments.ipynb` (a T4 GPU speeds up E6 and E9). GloFAS discharge is requested from the Copernicus Early Warning Data Store; store your own EWDS API key as the Colab secret `EWDS_KEY`. No key is stored in this repository.
4. **Figures** — run `python gen.py` and `python map.py` inside `figures/` to rewrite `figures/tex/*.tex`; the plotted values are transcribed from the tables in `results/`.

Hyper-parameters are fixed in the notebooks and were not tuned on any test event. Random seeds are fixed (three seeds for neural models).

## Data sources

| Component | Source |
|---|---|
| Flood extent (primary) | Copernicus Emergency Management Service, Global Flood Monitoring (GFM), via the EODC STAC catalogue |
| Flood extent (secondary) | Sentinel-1 GRD (Copernicus), own change detection |
| Rainfall | NASA GPM IMERG V07 Final run |
| River discharge | GloFAS v4.0 reanalysis, Copernicus Early Warning Data Store |
| Population | WorldPop 2020 (100 m) |
| Urban mask | JRC GHSL GHS-BUILT-S R2023A |
| Terrain | SRTM, MERIT Hydro (HAND), JRC Global Surface Water |
| Roads | OpenStreetMap (Geofabrik extract) |
| Health facilities | OpenStreetMap and HDX Pakistan Health Facilities |
| Boundaries | OCHA COD-AB Pakistan (HDX) |
| Wealth | Meta Relative Wealth Index (HDX) |
| Validation | UNITAR-UNOSAT flood extents; Malaria Atlas Project travel time to healthcare (2019) |

Each input remains under its provider's licence and terms of use. Derived travel times and labels are based on OpenStreetMap data, © OpenStreetMap contributors, available under the Open Database License (ODbL).

## Licence

- Code (notebooks, scripts): MIT Licence, see `LICENSE`.
- Derived tables in `results/`: Creative Commons Attribution 4.0 (CC BY 4.0), subject to the licences of the underlying inputs listed above.

## Citation

Please cite the article and this archive (see `CITATION.cff`):

> A. H. Sodhro and M. I. Y. Mughal, *Flood-induced loss of healthcare access in northern Sindh: code and data* (v1.0.0), Zenodo, 2026, doi: 10.5281/zenodo.24774974.

## Contact

Muhammad Irfan Younas Mughal, Sukkur IBA University — irfan.younas@iba-suk.edu.pk
