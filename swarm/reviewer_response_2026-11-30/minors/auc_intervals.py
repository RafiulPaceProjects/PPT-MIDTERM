"""Minor 8 (and minor 6's sign test): intervals for the short paper's
AUCs, computed from the stored per-item files. DeLong intervals.
Also verifies the 6-of-6 sign test p value."""
import json, math
from pathlib import Path
import numpy as np

def delong(scores, labels):
    scores = np.asarray(scores, float); labels = np.asarray(labels, int)
    pos = scores[labels == 1]; neg = scores[labels == 0]
    K = (pos[:, None] > neg[None, :]).astype(float) + 0.5 * (pos[:, None] == neg[None, :])
    auc = float(K.mean())
    v10 = K.mean(axis=1); v01 = K.mean(axis=0)
    var = v10.var(ddof=1) / len(pos) + v01.var(ddof=1) / len(neg)
    se = math.sqrt(var)
    return auc, se, [auc - 1.96 * se, auc + 1.96 * se]

out = {}
# 1) NewsCLIPpings trained screen AUC (paper: 0.529)
P = Path.home() / "workspace/misinfo_run/mainrun_artifacts/data/processed/midterm/trained_newsclippings_val_v1/paired.predictions.jsonl"
rows = [json.loads(l) for l in open(P)]
ok = [r for r in rows if r["status"] == "ok"]
auc, se, ci = delong([r["fake_probability"] for r in ok], [1 if r["gold"] == "falsified" else 0 for r in ok])
out["ncp_trained_screen"] = {"file": str(P), "n": len(ok), "auc": round(auc, 4), "se": round(se, 4), "ci95": [round(ci[0], 4), round(ci[1], 4)]}

# 2) G12 confirmation screen: control (variant 0) and W1 (variant 1), gap scores
P2 = Path.home() / "workspace/misinfo_run/v2_probe/runs/noul_drilldown/mmf/capture_val_base_G12.jsonl"
rows = [json.loads(l) for l in open(P2)]
ok = [r for r in rows if r["status"] == "ok"]
labels = [1 if r["gold"] != "original" else 0 for r in ok]
for var, name in [("0", "g12_control"), ("1", "g12_w1")]:
    gaps = [r["variants"][var]["gap"] for r in ok]
    res = {}
    for orient, s in [("gap", gaps), ("neg_gap", [-g for g in gaps])]:
        a, se2, ci2 = delong(s, labels)
        res[orient] = {"auc": round(a, 4), "se": round(se2, 4), "ci95": [round(ci2[0], 4), round(ci2[1], 4)]}
    out[name] = {"file": str(P2), "n": len(ok), **res}

# 3) Phase 3 W1 screen on confirmation 300 (paper: 0.8730, captured-gap score)
P3 = Path.home() / "workspace/misinfo_run/v2_probe/runs/noul_drilldown/mmf/capture_val_S.jsonl"
rows = [json.loads(l) for l in open(P3)]
ok = [r for r in rows if r["status"] == "ok"]
labels = [1 if r["gold"] != "original" else 0 for r in ok]
gaps = [r["variants"]["1"]["gap"] for r in ok]
res = {}
for orient, s in [("gap", gaps), ("neg_gap", [-g for g in gaps])]:
    a, se2, ci2 = delong(s, labels)
    res[orient] = {"auc": round(a, 4), "se": round(se2, 4), "ci95": [round(ci2[0], 4), round(ci2[1], 4)]}
out["phase3_w1_screen"] = {"file": str(P3), "n": len(ok), **res}

# 4) sign test for 6 of 6, two-sided
from math import comb
p_two = 2 * sum(comb(6, k) for k in range(6, 7)) / 2**6
out["sign_test_6of6"] = {"p_two_sided": p_two}
print(json.dumps(out, indent=2))
Path(__file__).with_name("auc_intervals_out.json").write_text(json.dumps(out, indent=2) + "\n")
