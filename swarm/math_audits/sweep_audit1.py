#!/usr/bin/env python3
"""First-principles test sweep, part 3: math audit 1 (scoring) tests.

T6  Phase 3 citation test (audit 1 item 1): both stored score lines
    recomputed from their own files at the frozen point (T 2.4617,
    tau 0.65): capture score sigmoid(gap/T) from capture_val_S.jsonl,
    and the preds file's fake_probability column from
    preds_val_S.jsonl. alpha = false-positive rate on gold-original
    items (drill_score2 acc_alpha). ECE: 10 equal-width bins.
T9  Drill intervals at registered strength (audit 1 item 4): G12
    variant deltas recomputed with paired_delta_ci at 10,000
    resamples (drill convention otherwise: fresh Random(20261122)
    inside the call, percentile positions int(0.025 n), int(0.975 n)).
    Claim: no registered verdict changes side.
T12 Test delta interval (audit 1 item 7): macro-F1 delta +0.3983
    resampled from the two stored test prediction files, 10,000
    resamples. Condition set in this pass, before computing: HOLDS
    if the point matches exactly, the interval excludes 0, and both
    endpoints land within 0.0002 of the stored [0.3853, 0.4108]
    (two units in the fourth decimal; the MMFB re-simulation already
    recorded a 0.0001 stream deviation on the upper endpoint).
"""
import json, math, random
from pathlib import Path

import numpy as np

ROOT = Path.home() / "workspace/misinfo_run"
V2 = ROOT / "v2_probe"
OUT = {}


def sigmoid(x):
    return 1 / (1 + math.exp(-x)) if x >= -500 else 0.0


def auc_mw(scores, ys):
    pos = [s for s, y in zip(scores, ys) if y == 1]
    neg = [s for s, y in zip(scores, ys) if y == 0]
    wins = 0.0
    for s in pos:
        for t in neg:
            wins += 1.0 if s > t else 0.5 if s == t else 0.0
    return wins / (len(pos) * len(neg))


def ece10(scores, ys):
    tot = 0.0
    n = len(ys)
    for b in range(10):
        lo, hi = b / 10, (b + 1) / 10
        idx = [k for k, s in enumerate(scores) if (lo <= s < hi or (b == 9 and s == 1.0))]
        if not idx:
            continue
        ms = sum(scores[k] for k in idx) / len(idx)
        my = sum(ys[k] for k in idx) / len(idx)
        tot += len(idx) / n * abs(ms - my)
    return tot


def acc_alpha(scores, ys, tau):
    calls = [1 if p >= tau else 0 for p in scores]
    acc = sum(1 for c, y in zip(calls, ys) if c == y) / len(ys)
    neg = [c for c, y in zip(calls, ys) if y == 0]
    alpha = sum(neg) / len(neg) if neg else None
    return acc, alpha


# ---------------------------------------------------------------- T6
mmf = V2 / "runs/noul_drilldown/mmf"
frozen = json.loads((mmf / "frozen_phase3.json").read_text())
T_frozen = frozen["T"]["1"]
tau = frozen["tau"]
cap = [json.loads(l) for l in open(mmf / "capture_val_S.jsonl")]
cap = [r for r in cap if r.get("status") == "ok"]
ys_cap = [1 if r["gold"] != "original" else 0 for r in cap]
cap_scores = [sigmoid(r["variants"]["1"]["gap"] / T_frozen) for r in cap]
preds = {}
for l in open(mmf / "preds_val_S.jsonl"):
    r = json.loads(l)
    if r.get("status") == "ok":
        preds[r["id"]] = r
common = [r["id"] for r in cap if r["id"] in preds]
ys_p = [1 if preds[i]["gold"] != "original" else 0 for i in common]
p_scores = [preds[i]["fake_probability"] for i in common]


def line(scores, ys):
    acc, alpha = acc_alpha(scores, ys, tau)
    return {"auc": round(auc_mw(scores, ys), 4), "acc_at_tau": round(acc, 4),
            "alpha_at_tau": round(alpha, 4), "ece": round(ece10(scores, ys), 4)}


OUT["T6_phase3_citation"] = {
    "n_capture": len(cap), "n_preds": len(common),
    "capture_score_line": line(cap_scores, ys_cap),
    "stored_capture_line": {"auc": 0.8730, "acc_at_tau": 0.7967, "alpha_at_tau": 0.2556, "ece": 0.0713},
    "preds_column_line": line(p_scores, ys_p),
    "stored_preds_line": {"auc": 0.8775, "acc_at_tau": 0.8000, "alpha_at_tau": 0.3889, "ece": 0.1044}}

# ---------------------------------------------------------------- T9
def paired_delta_ci(calls_a, calls_b, ys, n_res):
    n = len(ys)
    da = [1 if c == y else 0 for c, y in zip(calls_a, ys)]
    db = [1 if c == y else 0 for c, y in zip(calls_b, ys)]
    point = sum(da) / n - sum(db) / n
    rng = random.Random(20261122)
    deltas = []
    for _ in range(n_res):
        idx = [rng.randrange(n) for _ in range(n)]
        deltas.append(sum(da[i] for i in idx) / n - sum(db[i] for i in idx) / n)
    deltas.sort()
    return point, [deltas[int(0.025 * n_res)], deltas[int(0.975 * n_res)]]


g12 = [json.loads(l) for l in open(mmf / "capture_val_base_G12.jsonl")]
g12 = [r for r in g12 if r.get("status") == "ok"]
ys_g = [1 if r["gold"] != "original" else 0 for r in g12]
calls = {}
for k in "012345":
    calls[k] = [1 if r["variants"][k]["p_T1"] >= 0.5 else 0 for r in g12]
stored_g12 = {"1": (-0.1533, [-0.2433, -0.0633]), "2": (-0.1867, [-0.2833, -0.0900]),
              "3": (-0.2067, [-0.3067, -0.1100]), "4": (-0.1267, [-0.2267, -0.0300]),
              "5": (-0.2033, [-0.3033, -0.1067])}
t9 = {}
for k in "12345":
    pt, ci = paired_delta_ci(calls[k], calls["0"], ys_g, 10000)
    sp, sci = stored_g12[k]
    t9[f"W{k}"] = {"point": round(pt, 4), "ci95_10000": [round(ci[0], 4), round(ci[1], 4)],
                   "stored_point": sp, "stored_ci95_2000": sci,
                   "same_side": (ci[1] < 0) == (sci[1] < 0) and (ci[0] < 0) == (sci[0] < 0),
                   "point_matches": abs(pt - sp) < 0.00005}
OUT["T9_g12_drill_intervals_10000"] = {"n": len(g12), "variants": t9,
                                       "no_verdict_changes_side": all(v["same_side"] and v["point_matches"] for v in t9.values())}

# ---------------------------------------------------------------- T12
def load_test_preds(path):
    rows = []
    for l in open(path):
        r = json.loads(l)
        if r.get("status") == "ok":
            rows.append(r)
    return rows


win = load_test_preds(ROOT / "mainrun_artifacts/data/processed/midterm/trained_mmfakebench_test_v1/paired.predictions.jsonl")
base = load_test_preds(ROOT / "mainrun_artifacts/data/reports/ablation_test_paired.predictions.jsonl")
base_by_id = {r["id"]: r for r in base}
pairs = [(r, base_by_id[r["id"]]) for r in win if r["id"] in base_by_id]
classes = sorted({r["gold"] for r, _ in pairs})
cidx = {c: k for k, c in enumerate(classes)}
gold = np.array([cidx[r["gold"]] for r, _ in pairs])
pw = np.array([cidx[r["predicted_label"]] for r, _ in pairs])
pb = np.array([cidx[b["predicted_label"]] for _, b in pairs])
K = len(classes)
N = len(pairs)


def macro_f1(g, p):
    cm = np.bincount(g * K + p, minlength=K * K).reshape(K, K).astype(float)
    f1s = []
    for k in range(K):
        tp = cm[k, k]
        prec = tp / cm[:, k].sum() if cm[:, k].sum() else 0.0
        rec = tp / cm[k, :].sum() if cm[k, :].sum() else 0.0
        f1s.append(2 * prec * rec / (prec + rec) if (prec + rec) else 0.0)
    return float(np.mean(f1s))


point = macro_f1(gold, pw) - macro_f1(gold, pb)
rng = np.random.default_rng(20261122)
deltas = []
chunk = 250
done = 0
while done < 10000:
    m = min(chunk, 10000 - done)
    idx = rng.integers(0, N, size=(m, N))
    for row in idx:
        deltas.append(macro_f1(gold[row], pw[row]) - macro_f1(gold[row], pb[row]))
    done += m
deltas.sort()
lo, hi = deltas[250], deltas[9750]
OUT["T12_test_delta_interval"] = {
    "n_pairs": N, "winner_macroF1": round(macro_f1(gold, pw), 4),
    "baseline_macroF1": round(macro_f1(gold, pb), 4),
    "point": round(point, 4), "ci95": [round(lo, 4), round(hi, 4)],
    "stored": {"point": 0.3983, "ci95": [0.3853, 0.4108]},
    "endpoint_deviations": [round(abs(lo - 0.3853), 4), round(abs(hi - 0.4108), 4)],
    "holds": bool(abs(point - 0.3983) < 0.00005 and lo > 0
                  and abs(lo - 0.3853) <= 0.0002 and abs(hi - 0.4108) <= 0.0002)}

print(json.dumps(OUT, indent=1))
Path(__file__).with_name("sweep_audit1_out.json").write_text(json.dumps(OUT, indent=1))
