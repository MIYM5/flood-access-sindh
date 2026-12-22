# Revision R1 results (urbansci-4796148)

Files added for the first revision of the manuscript in response to the reviewers.

| File | Content | Used in |
|---|---|---|
| `R1_district_bootstrap_intervals.csv` | Paired differences in mean AUC/AP with 95% intervals from 10,000 resamples of the nine districts, for the strict test (E2) and the federated experiment (E6) | Tables 12 and 14; Sections 6.2 and 6.6 |
| `R1_calibration.csv` | Brier score, ECE (ten equal-frequency bins), calibration slope and intercept, mean predicted and observed onset rate, for the base and full models and wealth quintiles Q1 and Q5 (from `results/model/E10_robustness.json`) | Table 19; Section 6.10 |
| `R1_mask_check_summary.csv` | Labels rebuilt with a recurrent-water mask from 2023 only (no test-event data): share of at-risk cell-windows whose onset label changed | Section 6.5 |
| `R1_mask_check_peaks.csv` | District peak shares of people newly cut off with the submitted and the 2023-only mask | Section 6.5 |
| `R1_district_timeseries.csv` | Modelled share of each district's population newly cut off in every 6-day window (main labels) | Section 6.12 |

Code:
* `scripts/R1_district_bootstrap.py` regenerates the first two files from `results/model/` (seed 2026).
* `scripts/R1_mask_check_cell.py` is the cell appended to `Labels_TwoEvent_v4` (v4.1) after setting `MASK_YEARS = (2023,)` and `SCENARIOS = ["opt"]`; it writes the last three files.
