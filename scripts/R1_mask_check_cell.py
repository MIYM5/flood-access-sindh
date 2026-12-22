# =====================================================================================
# Revision R1 check (Reviewer 2, comment 2b): recurrent-water mask without 2024 data
# -------------------------------------------------------------------------------------
# HOW TO RUN (notebook: Labels_TwoEvent_v4.ipynb, v4.1, same Drive folder as before)
#   1. In the configuration cell (cell 2) change ONLY these two lines:
#        MASK_YEARS = (2023,)          # was (2023, 2024): no information from a test event
#        SCENARIOS  = ["opt"]          # main labels only, to save time
#      (MASK_YEARS is on the line that starts "MASK_YEARS, MASK_MONTHS, ...": set it to (2023,)
#       and keep the other three values as they are.)
#   2. Runtime > Run all. The new labels get a new tag, so the submitted labels
#      (tag x1_fd59ee) are not overwritten.
#   3. Paste this whole cell at the END of the notebook and run it.
#   4. Send back the three files it writes to the v4/ folder:
#        R1_mask_check_summary.csv, R1_mask_check_peaks.csv, R1_district_timeseries.csv
# =====================================================================================
import numpy as np, pandas as pd, os

OLD_TAG = "x1_fd59ee"                       # labels used in the submitted manuscript
NEW_TAG = TAG                               # labels just built with MASK_YEARS = (2023,)
assert NEW_TAG != OLD_TAG, "MASK_YEARS was not changed: the tag is still the old one"
f_old = lambda yr: f"{DRIVE_DIR}/labels_{yr}_opt_{OLD_TAG}.npz"
f_new = lambda yr: f"{DRIVE_DIR}/labels_{yr}_opt_{NEW_TAG}.npz"
C = CUT_MIN * 60

def onsets(L):
    tt, tt0 = L["tt"], L["tt0"]
    at_risk = (tt[:-1] <= C) & (tt0 <= C)[None, :]          # window k, lead 1
    y = (tt[1:] > C)                                         # cut off in window k+1
    return at_risk, y

summ, prow, ts = [], [], []
for yr in EVENTS:
    Lo, Ln = np.load(f_old(yr)), np.load(f_new(yr))
    ro, yo = onsets(Lo); rn, yn = onsets(Ln)
    w = np.broadcast_to(dem_pop[None, :], ro.shape)
    both = ro & rn
    summ.append({
        "year": yr, "mask_years_new": str(MASK_YEARS), "recurrent_km2_new": rec_info.get("recurrent_km2"),
        "at_risk_cellwindows_old": int(ro.sum()), "at_risk_cellwindows_new": int(rn.sum()),
        "onset_rate_old_%": 100 * np.average(yo[ro], weights=w[ro]),
        "onset_rate_new_%": 100 * np.average(yn[rn], weights=w[rn]),
        "label_changed_%_of_at_risk": 100 * np.mean(yo[both] != yn[both]),
        "label_changed_pop_weighted_%": 100 * np.average(yo[both] != yn[both], weights=w[both]),
        "at_risk_set_changed_%": 100 * np.mean(ro != rn),
    })
    win = windows(yr)
    for tag, L in (("old", Lo), ("new", Ln)):
        new_cut = (L["tt"] > C) & (L["tt0"] <= C)[None, :]
        for d in DISTRICTS:
            m = dname == d; P = dem_pop[m].sum()
            sh = (new_cut[:, m] * dem_pop[m]).sum(1) / P
            k = int(sh.argmax())
            prow.append({"year": yr, "labels": tag, "district": d, "peak_newly_cut_%": 100 * sh[k],
                         "peak_window": win["start"].iloc[k].date()})
            if tag == "old":                                   # district time series for Reviewer 2, comment 1
                for kk in range(len(sh)):
                    ts.append({"year": yr, "district": d, "window_start": win["start"].iloc[kk].date(),
                               "newly_cut_%": round(100 * sh[kk], 2)})

summ = pd.DataFrame(summ); peaks_cmp = pd.DataFrame(prow)
pv = peaks_cmp.pivot_table(index=["year", "district"], columns="labels", values="peak_newly_cut_%").reset_index()
pv["diff_pp"] = pv["new"] - pv["old"]
summ.to_csv(f"{DRIVE_DIR}/R1_mask_check_summary.csv", index=False)
pv.to_csv(f"{DRIVE_DIR}/R1_mask_check_peaks.csv", index=False)
pd.DataFrame(ts).to_csv(f"{DRIVE_DIR}/R1_district_timeseries.csv", index=False)
print(summ.round(3).to_string(index=False))
print("\nLargest change in a district peak (percentage points):", round(pv["diff_pp"].abs().max(), 2))
print(pv.round(2).to_string(index=False))
