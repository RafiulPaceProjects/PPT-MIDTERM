#!/usr/bin/env python3
"""Verify the external review's VERITE inversion claim from stored per-item files.
Claim (REVIEW_FINDINGS_2026-11-29.md sec.4): out-of-context one-vs-rest AUC on the
held-out 200 is 0.3920 (TRANSFER) and 0.3810 (ADAPTED), z approx -2.65 / -2.95 by
Hanley-McNeil SE at 70 positives vs 130 negatives.
Method: rank AUC with average ranks for ties; DeLong variance; Hanley-McNeil SE
for direct comparability with the review's approximation."""
import json, math
from pathlib import Path

BASE = Path.home() / "workspace/misinfo_run/v2_probe"
split = json.loads((BASE / "verite_sidearm_split.json").read_text())
held_ids = set(split.get("test", {}).get("ids", []))
if not held_ids:
    # fall back: complement of train+tune
    used = set()
    for k in ("train", "tune"):
        used |= set(split.get(k, {}).get("ids", []))
    allids = {f"verite:val:{i}" for i in range(1001)}
    held_ids = allids - used
print(f"held-out ids: {len(held_ids)}")

CLASSES = ["true", "miscaptioned", "out-of-context"]

def rank_auc(scores, labels):
    # labels: 1 positive, 0 negative. Average ranks for ties.
    order = sorted(range(len(scores)), key=lambda i: scores[i])
    ranks = [0.0] * len(scores)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and scores[order[j + 1]] == scores[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        i = j + 1
    n1 = sum(labels); n0 = len(labels) - n1
    s = sum(r for r, l in zip(ranks, labels) if l == 1)
    auc = (s - n1 * (n1 + 1) / 2.0) / (n1 * n0)
    return auc, n1, n0

def delong(scores, labels):
    # Structural-components DeLong variance for one AUC.
    pos = [s for s, l in zip(scores, labels) if l == 1]
    neg = [s for s, l in zip(scores, labels) if l == 0]
    n1, n0 = len(pos), len(neg)
    def psi(a, b):
        return 1.0 if a > b else (0.5 if a == b else 0.0)
    v10 = [sum(psi(p, q) for q in neg) / n0 for p in pos]
    v01 = [sum(psi(p, q) for p in pos) / n1 for q in neg]
    auc = sum(v10) / n1
    s10 = sum((v - auc) ** 2 for v in v10) / (n1 - 1) if n1 > 1 else 0.0
    s01 = sum((v - auc) ** 2 for v in v01) / (n0 - 1) if n0 > 1 else 0.0
    var = s10 / n1 + s01 / n0
    return auc, math.sqrt(var)

def hm_se(auc, n1, n0):
    q1 = auc / (2 - auc); q2 = 2 * auc * auc / (1 + auc)
    var = (auc * (1 - auc) + (n1 - 1) * (q1 - auc * auc) + (n0 - 1) * (q2 - auc * auc)) / (n1 * n0)
    return math.sqrt(var)

def zstat(auc, se):
    return (auc - 0.5) / se if se > 0 else float("nan")

arms = {
    "BASE": BASE / "uplift/preds_verite_full_base.jsonl",
    "TRANSFER": BASE / "uplift/preds_verite_full_transfer.jsonl",
    "ADAPTED": BASE / "uplift/preds_verite_full_adapted.jsonl",
}
out = {}
for arm, path in arms.items():
    rows = [json.loads(l) for l in path.read_text().splitlines() if l.strip()]
    rows = [r for r in rows if r.get("status") == "ok"]
    held = [r for r in rows if r["id"] in held_ids]
    res = {"n_full": len(rows), "n_held": len(held), "classes": {}}
    for subset_name, subset in (("held200", held), ("full1001", rows)):
        aucs = {}
        for c in CLASSES:
            sc = [r["probabilities"][c] for r in subset]
            lb = [1 if r["gold"] == c else 0 for r in subset]
            a, n1, n0 = rank_auc(sc, lb)
            aucs[c] = a
            if subset_name == "held200" and c == "out-of-context":
                da, dse = delong(sc, lb)
                hse = hm_se(a, n1, n0)
                res["ooc_held200"] = {
                    "auc_rank": round(a, 4), "auc_delong": round(da, 4),
                    "n_pos": n1, "n_neg": n0,
                    "delong_se": round(dse, 4), "delong_z": round(zstat(da, dse), 2),
                    "delong_ci95": [round(da - 1.96 * dse, 4), round(da + 1.96 * dse, 4)],
                    "hm_se": round(hse, 4), "hm_z": round(zstat(a, hse), 2),
                }
        aucs["macro"] = sum(aucs[c] for c in CLASSES) / 3.0
        res[subset_name] = {k: round(v, 4) for k, v in aucs.items()}
    out[arm] = res
    print(arm, json.dumps(res, indent=1))

dest = Path.home() / "workspace/misinfo_run/math_audits/verite_inversion_check_out.json"
dest.write_text(json.dumps(out, indent=1))
print("wrote", dest)
