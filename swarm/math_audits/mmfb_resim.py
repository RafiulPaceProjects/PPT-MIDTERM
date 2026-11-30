#!/usr/bin/env python3
"""MMFakeBench re-simulation, 2026-11-29. Stored predictions only.
No new judging. Test reads are re-scorings of the single closed test read.
Conventions: paired resampling, 10,000 resamples, seed 20261122,
percentile interval at sorted positions 250 and 9750 (the study's
boot_delta convention). Macro-F1: metrics.py formula, 4 fixed classes,
zero-division read as 0. Resampling draws use numpy PCG64 seeded
20261122 (the stdlib randrange stream of boot_delta cannot be run at
n=9999 x 10,000 within reason; the statistic and positions are the
study's, the draw stream is numpy's and is named as such in the report).
"""
import json
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from strict_check import preflight

MR = Path.home() / "workspace/misinfo_run"
P = MR / "mainrun_artifacts/data/processed/midterm"

# Fail-closed preflight (2026-11-29, revision plan M4, R09;
# strict made the default in the second-round response, referee
# minor 2): any missing required input exits 2 with a JSON
# unavailable line before anything is loaded, unless --inventory
# selects the permissive mode.
preflight("mmfb_resim.py", [
    P / "trained_mmfakebench_test_v1/paired.predictions.jsonl",
    MR / "mainrun_artifacts/data/reports/ablation_test_paired.predictions.jsonl",
    P / "trained_mmfakebench_val_v1/paired.predictions.jsonl",
    P / "baseline_mmfakebench_val_v1/paired.predictions.jsonl",
])
LABELS = ["original", "textual_veracity_distortion", "visual_veracity_distortion", "mismatch"]
LIDX = {l: i for i, l in enumerate(LABELS)}
SEED = 20261122
NRES = 10000

def load(p):
    return [json.loads(l) for l in open(p) if l.strip()]

def paired_rows(pa, pb):
    """Align two prediction files by id; keep rows usable in both."""
    A = {r["id"]: r for r in load(pa)}
    B = {r["id"]: r for r in load(pb)}
    ids = sorted(set(A) & set(B), key=lambda s: (len(s), s))
    out = []
    gold_mismatch = 0
    for i in ids:
        a, b = A[i], B[i]
        if a.get("gold") != b.get("gold"):
            gold_mismatch += 1
            continue
        if a.get("status") != "ok" or b.get("status") != "ok":
            continue
        if a.get("predicted_label") not in LIDX or b.get("predicted_label") not in LIDX:
            continue
        out.append((a, b))
    return out, gold_mismatch

def metrics_from_codes(gold, pred):
    M = np.zeros((4, 4), dtype=np.int64)
    np.add.at(M, (gold, pred), 1)
    f1s = []
    for k in range(4):
        tp = M[k, k]; sup = M[k].sum(); pr = M[:, k].sum()
        prec = tp / pr if pr else 0.0; rec = tp / sup if sup else 0.0
        f1s.append(2 * prec * rec / (prec + rec) if prec + rec else 0.0)
    return {"n": int(len(gold)), "accuracy": float((gold == pred).mean()),
            "macro_f1": float(np.mean(f1s)), "per_class_f1": [float(x) for x in f1s]}

def codes(rows, which):
    gold = np.array([LIDX[r[which]["gold"]] for r in rows])
    pred = np.array([LIDX[r[which]["predicted_label"]] for r in rows])
    return gold, pred

def boot_delta_acc(corr_a, corr_b, rng):
    diffs = (corr_a - corr_b).astype(np.float64)
    point = float(diffs.mean())
    boots = np.empty(NRES)
    n = len(diffs)
    for k in range(NRES):
        idx = rng.integers(0, n, n)
        boots[k] = diffs[idx].mean()
    boots.sort()
    return {"delta": point, "ci95": [float(boots[250]), float(boots[9750])]}

def boot_delta_f1(gold, pred_a, pred_b, rng):
    def f1_of(idx):
        out = []
        for pred in (pred_a, pred_b):
            M = np.bincount((gold[idx] * 4 + pred[idx]), minlength=16).reshape(4, 4).astype(np.float64)
            f1s = []
            for k in range(4):
                tp = M[k, k]; sup = M[k].sum(); pr = M[:, k].sum()
                prec = tp / pr if pr else 0.0; rec = tp / sup if sup else 0.0
                f1s.append(2 * prec * rec / (prec + rec) if prec + rec else 0.0)
            out.append(np.mean(f1s))
        return out[0] - out[1]
    point = float(f1_of(np.arange(len(gold))))
    boots = np.empty(NRES)
    n = len(gold)
    for k in range(NRES):
        idx = rng.integers(0, n, n)
        boots[k] = f1_of(idx)
    boots.sort()
    return {"delta": point, "ci95": [float(boots[250]), float(boots[9750])]}

def verdict_accounting(rows, which):
    """Study verdict rule at plain 0.5: uncertain when the choice form
    (fake iff predicted_label != original) and the noul screen
    (fake iff fake_probability >= 0.5) disagree."""
    n = len(rows); dec_correct = dec = unc = 0
    dec_gold, dec_pred = [], []
    for a, b in rows:
        r = (a, b)[which]
        choice_fake = r["predicted_label"] != "original"
        screen_fake = r["fake_probability"] >= 0.5
        u = choice_fake != screen_fake
        unc += int(u)
        if not u:
            dec += 1
            dec_correct += int(r["predicted_label"] == r["gold"])
            dec_gold.append(LIDX[r["gold"]]); dec_pred.append(LIDX[r["predicted_label"]])
    allm = metrics_from_codes(*codes(rows, which))
    dm = metrics_from_codes(np.array(dec_gold), np.array(dec_pred)) if dec else {"accuracy": None, "macro_f1": None}
    return {"n": n, "n_uncertain": unc, "n_decided": dec, "decided_fraction": dec / n,
            "headline_accuracy": dec_correct / n,
            "including_uncertain_accuracy": allm["accuracy"],
            "decided_only_accuracy": dm["accuracy"],
            "all_items_macro_f1": allm["macro_f1"],
            "decided_subset_macro_f1": dm["macro_f1"]}

OUT = {}

# ---------- Task 1: test delta intervals (RE-SCORING of the closed read)
test_rows, gm = paired_rows(P / "trained_mmfakebench_test_v1/paired.predictions.jsonl",
                            MR / "mainrun_artifacts/data/reports/ablation_test_paired.predictions.jsonl")
OUT["test_alignment"] = {"paired_n": len(test_rows), "gold_mismatches": gm}
g, pw = codes(test_rows, 0); _, pb = codes(test_rows, 1)
OUT["test_winner"] = metrics_from_codes(g, pw)
OUT["test_baseline"] = metrics_from_codes(g, pb)
rng = np.random.default_rng(SEED)
OUT["test_delta_accuracy"] = boot_delta_acc((pw == g).astype(float), (pb == g).astype(float), rng)
rng = np.random.default_rng(SEED)
OUT["test_delta_macro_f1"] = boot_delta_f1(g, pw, pb, rng)
OUT["test_winner_verdict_accounting"] = verdict_accounting(test_rows, 0)
OUT["test_baseline_verdict_accounting"] = verdict_accounting(test_rows, 1)

# ---------- Task 2: validation (full 1,000) winner vs baseline
val_rows, gm = paired_rows(P / "trained_mmfakebench_val_v1/paired.predictions.jsonl",
                           P / "baseline_mmfakebench_val_v1/paired.predictions.jsonl")
OUT["val_alignment"] = {"paired_n": len(val_rows), "gold_mismatches": gm}
g, pw = codes(val_rows, 0); _, pb = codes(val_rows, 1)
OUT["val_winner"] = metrics_from_codes(g, pw)
OUT["val_baseline"] = metrics_from_codes(g, pb)
rng = np.random.default_rng(SEED)
OUT["val_delta_accuracy"] = boot_delta_acc((pw == g).astype(float), (pb == g).astype(float), rng)
rng = np.random.default_rng(SEED)
OUT["val_delta_macro_f1"] = boot_delta_f1(g, pw, pb, rng)
OUT["val_winner_verdict_accounting"] = verdict_accounting(val_rows, 0)
OUT["val_baseline_verdict_accounting"] = verdict_accounting(val_rows, 1)

# ---------- Task 2: tune partition inside the paired val files (105 items)
tune_rows = [(a, b) for a, b in val_rows if a.get("partition") == "tune"]
OUT["tune_partition_n"] = len(tune_rows)
g, pw = codes(tune_rows, 0); _, pb = codes(tune_rows, 1)
OUT["tune_partition_winner"] = metrics_from_codes(g, pw)
OUT["tune_partition_baseline"] = metrics_from_codes(g, pb)
rng = np.random.default_rng(SEED)
OUT["tune_partition_delta_accuracy"] = boot_delta_acc((pw == g).astype(float), (pb == g).astype(float), rng)
rng = np.random.default_rng(SEED)
OUT["tune_partition_delta_macro_f1"] = boot_delta_f1(g, pw, pb, rng)
OUT["tune_partition_winner_verdict_accounting"] = verdict_accounting(tune_rows, 0)
OUT["tune_partition_baseline_verdict_accounting"] = verdict_accounting(tune_rows, 1)

# confirmation partition (300), for completeness of the val re-simulation
conf_rows = [(a, b) for a, b in val_rows if a.get("partition") == "confirmation"]
OUT["confirmation_n"] = len(conf_rows)
g, pw = codes(conf_rows, 0); _, pb = codes(conf_rows, 1)
OUT["confirmation_winner"] = metrics_from_codes(g, pw)
OUT["confirmation_baseline"] = metrics_from_codes(g, pb)

print(json.dumps(OUT, indent=1))
(MR / "math_audits/mmfb_resim_out.json").write_text(json.dumps(OUT, indent=1))
