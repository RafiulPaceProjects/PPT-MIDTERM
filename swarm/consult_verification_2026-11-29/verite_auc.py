#!/usr/bin/env python3
"""VERITE held-out 200: per-class and macro one-vs-rest AUC of the choice
probabilities, DeLong intervals, Hanley-McNeil comparison, and a paired
resampling cross-check for the out-of-context class.
Files: ~/workspace/misinfo_run/v2_probe/verite_out/preds_{base,transfer,evidence,adapted}.jsonl
Each file: 200 rows, all status ok, ids verite:val:*, golds 70 out-of-context,
65 true, 65 miscaptioned (the registered held-out sidearm read).
"""
import json, math, os
import numpy as np

OUT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.expanduser("~/workspace/misinfo_run/v2_probe/verite_out")
ARMS = ["base", "transfer", "evidence", "adapted"]
CLASSES = ["true", "miscaptioned", "out-of-context"]
SEED = 20261129
N_RESAMPLES = 10000


def load(arm):
    rows = [json.loads(l) for l in open(os.path.join(SRC, f"preds_{arm}.jsonl"))]
    rows = [r for r in rows if r["status"] == "ok"]
    y = np.array([r["gold"] for r in rows])
    P = {c: np.array([r["probabilities"][c] for r in rows]) for c in CLASSES}
    return y, P


def auc_rank(pos, neg):
    """Mann-Whitney AUC with midranks for ties."""
    s = np.concatenate([pos, neg])
    order = np.argsort(s, kind="mergesort")
    ranks = np.empty(len(s), dtype=float)
    sorted_s = s[order]
    i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and sorted_s[j + 1] == sorted_s[i]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2.0 + 1.0
        i = j + 1
    m = len(pos)
    return (ranks[:m].sum() - m * (m + 1) / 2.0) / (m * (len(s) - m))


def delong(pos, neg):
    """DeLong AUC, variance, 95% interval, z against 0.5."""
    m, n = len(pos), len(neg)
    def psi(a, b):
        return 1.0 if a > b else (0.5 if a == b else 0.0)
    V10 = np.array([np.mean([psi(p, q) for q in neg]) for p in pos])
    V01 = np.array([np.mean([psi(p, q) for p in pos]) for q in neg])
    auc = V10.mean()
    var = V10.var(ddof=1) / m + V01.var(ddof=1) / n
    se = math.sqrt(var)
    z = (auc - 0.5) / se if se > 0 else float("nan")
    return auc, se, (auc - 1.96 * se, auc + 1.96 * se), z


def hanley_mcneil_se(auc, m, n):
    q1 = auc / (2 - auc)
    q2 = 2 * auc * auc / (1 + auc)
    var = (auc * (1 - auc) + (m - 1) * (q1 - auc * auc) + (n - 1) * (q2 - auc * auc)) / (m * n)
    return math.sqrt(var)


results = {}
rng = np.random.default_rng(SEED)
for arm in ARMS:
    y, P = load(arm)
    entry = {"n": int(len(y)), "per_class": {}}
    aucs = []
    for c in CLASSES:
        pos = P[c][y == c]
        neg = P[c][y != c]
        auc, se, ci, z = delong(pos, neg)
        hm = hanley_mcneil_se(auc, len(pos), len(neg))
        aucs.append(auc)
        entry["per_class"][c] = {
            "auc": round(auc, 4), "n_pos": int(len(pos)), "n_neg": int(len(neg)),
            "delong_se": round(se, 4), "delong_ci95": [round(ci[0], 4), round(ci[1], 4)],
            "delong_z_vs_0.5": round(z, 2),
            "hanley_mcneil_se": round(hm, 4), "hanley_mcneil_z_vs_0.5": round((auc - 0.5) / hm, 2),
        }
    entry["macro_auc"] = round(float(np.mean(aucs)), 4)
    # paired resampling cross-check on the out-of-context class
    c = "out-of-context"
    idx_pos = np.where(y == c)[0]
    idx_neg = np.where(y != c)[0]
    boots = []
    for _ in range(N_RESAMPLES):
        bp = P[c][rng.choice(idx_pos, size=len(idx_pos), replace=True)]
        bn = P[c][rng.choice(idx_neg, size=len(idx_neg), replace=True)]
        boots.append(auc_rank(bp, bn))
    boots = np.array(boots)
    entry["ooc_resampling"] = {
        "resamples": N_RESAMPLES, "seed": SEED,
        "ci95": [round(float(np.percentile(boots, 2.5)), 4), round(float(np.percentile(boots, 97.5)), 4)],
        "share_below_0.5": round(float(np.mean(boots < 0.5)), 4),
    }
    results[arm] = entry

with open(os.path.join(OUT, "verite_auc_out.json"), "w") as f:
    json.dump(results, f, indent=2)
for arm, e in results.items():
    ooc = e["per_class"]["out-of-context"]
    print(f"{arm:9s} macro {e['macro_auc']:.4f} | OOC AUC {ooc['auc']:.4f} DeLong CI {ooc['delong_ci95']} z {ooc['delong_z_vs_0.5']:+.2f} | HM z {ooc['hanley_mcneil_z_vs_0.5']:+.2f} | resampling CI {e['ooc_resampling']['ci95']} share<0.5 {e['ooc_resampling']['share_below_0.5']}")
    for c in CLASSES:
        pc = e["per_class"][c]
        print(f"          {c:15s} AUC {pc['auc']:.4f}  CI {pc['delong_ci95']}  z {pc['delong_z_vs_0.5']:+.2f}")
