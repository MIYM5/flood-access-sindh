# Result tables

These files are written by the notebooks to `MyDrive/flood_access_pilot/` and copied here unchanged. Label tag: `x1_fd59ee`.

## labels/ (from `02_access_labels.ipynb`, Drive folder `v4/`)

| File | Content | Article |
|---|---|---|
| `peaks_x1_fd59ee.csv` | Peak share of population newly cut off, by year, scenario and district | Table 6 |
| `source_shares_x1_fd59ee.csv` | Share of road points labelled by GFM, by own SAR, or never observed | Table 4, Section 3.3 |
| `gfm_vs_sar_x1_fd59ee.csv` | GFM vs own SAR agreement (CSI) where both observe | Section 3.3 |
| `stability_x1_fd59ee.csv` | Label stability between windows | Section 3.4 |
| `window_log_{year}_x1_fd59ee.csv` | Per-window flooded area, roads cut and population cut, by year and scenario | Figure 3 |
| `provenance_x1_fd59ee.json` | Exact inputs, versions and parameters of the label run | Section 3.2 |

## model/ (from `03_forecasting_experiments.ipynb`, Drive folder `v5/`)

| File | Experiment | Article |
|---|---|---|
| `E1_leave_one_event_out.csv` | E1 transfer to a new flood | Table 9, Figure 4 |
| `E2_strict_unseen_district_event.csv` | E2 strict test | Table 10, Figure 5 |
| `E3_within_event_lodo.csv` | E3 optimism of within-event validation | Section 6.3 |
| `E4_area_of_applicability.csv` | E4 area of applicability | Section 6.4 |
| `E5_label_sensitivity.csv` | E5 label scenarios | Section 6.5 |
| `E6_federated.csv`, `E6_part_*.csv`, `E6_central_epochs_check.csv`, `E6_comm.json` | E6 federated learning | Table 11, Figure 6 |
| `E7_equity.csv`, `E7_equity_gaps.csv` | E7 equity audit | Table 12, Figure 7 |
| `E8_shap_features.csv`, `E8_shap_districts.csv` | E8 SHAP explanations | Table 13, Figure 8 |
| `E9_graph_E1.csv` | E9 GraphSAGE test (the strict-test run was skipped by the pre-registered stop rule) | Table 14 |
| `E10_robustness.json` | E10 robustness and calibration | Table 15, Figure 9 |
| `E11_map_benchmark.csv` | E11 travel-time benchmark (one row per populated cell) | Section 6.11 |
| `E12_unosat.csv` | E12 UNOSAT benchmark | Table 16 |
| `summary_x1_fd59ee.json` | All headline numbers in one file | — |

Large intermediate rasters and `.npz` arrays are not stored here; the notebooks regenerate them.
