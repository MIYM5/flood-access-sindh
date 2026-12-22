"""Revision R1 (urbansci-4796148): district-block bootstrap intervals and calibration table.

Reproduces results/revision/R1_district_bootstrap_intervals.csv and R1_calibration.csv
from the saved experiment tables in results/model/. Run from the repository root:
    python scripts/R1_district_bootstrap.py
"""
import json
import numpy as np
import pandas as pd

R = "results/model/"
rng = np.random.default_rng(2026)
B = 10000

def boot_mean(d):
    d = np.asarray(d); n = len(d)
    m = d[rng.integers(0, n, (B, n))].mean(1)
    return d.mean(), np.percentile(m, 2.5), np.percentile(m, 97.5)

out = []
e2 = pd.read_csv(R + "E2_strict_unseen_district_event.csv")
for ev, g in e2.groupby("test_event"):
    for a, b in [("AUC_base", "AUC_heur"), ("AUC_full", "AUC_heur"), ("AUC_full", "AUC_base"),
                 ("AP_base", "AP_heur"), ("AP_full", "AP_base")]:
        m, lo, hi = boot_mean(g[a] - g[b]); out.append(dict(exp="E2", event=ev, comparison=f"{a} - {b}", mean=m, lo=lo, hi=hi))
w = e2.pivot(index="district", columns="test_event")
for a, b in [("AUC_base", "AUC_heur"), ("AUC_full", "AUC_heur"), ("AUC_full", "AUC_base")]:
    m, lo, hi = boot_mean((w[a] - w[b]).mean(axis=1)); out.append(dict(exp="E2", event="all", comparison=f"{a} - {b}", mean=m, lo=lo, hi=hi))

e6 = pd.read_csv(R + "E6_federated.csv")
seen, un = e6[e6.setting == "seen"], e6[e6.setting != "seen"]
pairs_seen = [("AUC FedAvg", "AUC Local"), ("AUC FedProx", "AUC Local"), ("AUC FedAvg", "AUC Central MLP"),
              ("AUC FedAvg", "AUC Central HGB"), ("AUC FedProx", "AUC Central HGB")]
pairs_un = [("AUC FedAvg", "AUC Heuristic"), ("AUC FedAvg", "AUC Central MLP")]
for ev, g in seen.groupby("test_event"):
    gd = g.groupby("district").mean(numeric_only=True)
    for a, b in pairs_seen:
        m, lo, hi = boot_mean(gd[a] - gd[b]); out.append(dict(exp="E6 seen", event=ev, comparison=f"{a} - {b}", mean=m, lo=lo, hi=hi))
for ev, g in un.groupby("test_event"):
    gd = g.groupby("district").mean(numeric_only=True)
    for a, b in pairs_un:
        m, lo, hi = boot_mean(gd[a] - gd[b]); out.append(dict(exp="E6 unseen", event=ev, comparison=f"{a} - {b}", mean=m, lo=lo, hi=hi))
gd = seen.groupby("district").mean(numeric_only=True)
for a, b in pairs_seen:
    m, lo, hi = boot_mean(gd[a] - gd[b]); out.append(dict(exp="E6 seen", event="all", comparison=f"{a} - {b}", mean=m, lo=lo, hi=hi))
gu = un.groupby("district").mean(numeric_only=True)
for a, b in pairs_un:
    m, lo, hi = boot_mean(gu[a] - gu[b]); out.append(dict(exp="E6 unseen", event="all", comparison=f"{a} - {b}", mean=m, lo=lo, hi=hi))

pd.DataFrame(out).to_csv("results/revision/R1_district_bootstrap_intervals.csv", index=False)
pd.DataFrame(json.load(open(R + "E10_robustness.json"))["calibration"]).to_csv("results/revision/R1_calibration.csv", index=False)
print("written", len(out), "intervals")
