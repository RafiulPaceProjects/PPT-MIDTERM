#!/usr/bin/env python3
"""Comparative math autopsy computations, 2026-11-29.
Every number in WHY_MMF_WON_2026-11-29.md comes out of this script,
run on the stored prediction files named in READS below.
Definitions:
- choice margin: top1 minus top2 of the stored choice probabilities.
- screen distance: |fake_probability - governing threshold|.
- uncertain (gated arms): audit_scorer.verdict rule, (label==fake class)
  != (fake_probability >= thr), thr = pair threshold for arm P0/P3,
  evidence threshold otherwise.
- binary ECE: 10 equal-width bins over fake_probability against the
  binary gold (fake = gold is not the real class).
- top-label ECE: 10 bins over max choice probability against argmax
  correctness.
"""
import json, math, statistics
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path.home() / "workspace/misinfo_run"
V2 = ROOT / "v2_probe"
MID = ROOT / "mainrun_artifacts/data/processed/midterm"

def load(p):
    return [json.loads(l) for l in open(p) if l.strip()]

def q(vals, ps=(0.5,)):
    vals = sorted(vals)
    return {p: vals[min(len(vals)-1, int(p*len(vals)))] for p in ps}

def margin_stats(rows):
    ms, top1 = [], []
    for r in rows:
        ps = sorted(r["probabilities"].values(), reverse=True)
        ms.append(ps[0]-ps[1]); top1.append(ps[0])
    n = len(ms)
    return {"n": n, "margin_median": round(statistics.median(ms), 4),
            "margin_p90": round(q(ms, (0.9,))[0.9], 4),
            "share_margin_lt_0.01": round(sum(m < 0.01 for m in ms)/n, 4),
            "share_margin_lt_0.05": round(sum(m < 0.05 for m in ms)/n, 4),
            "share_margin_ge_0.20": round(sum(m >= 0.20 for m in ms)/n, 4),
            "mean_top1": round(statistics.mean(top1), 4)}

def screen_stats(rows, thr):
    ds = [abs(r["fake_probability"]-thr) for r in rows]
    n = len(ds)
    return {"thr": thr, "dist_median": round(statistics.median(ds), 4),
            "share_dist_lt_0.01": round(sum(d < 0.01 for d in ds)/n, 4),
            "share_dist_lt_0.05": round(sum(d < 0.05 for d in ds)/n, 4)}

def ece_bin(rows, real):
    bins = defaultdict(lambda: [0.0, 0, 0])
    for r in rows:
        y = 0 if r["gold"] == real else 1
        b = min(9, int(r["fake_probability"]*10))
        bins[b][0] += r["fake_probability"]; bins[b][1] += y; bins[b][2] += 1
    n = len(rows); e = 0.0
    for s, y, c in bins.values():
        e += (c/n) * abs(s/c - y/c)
    return round(e, 4)

def ece_top(rows):
    bins = defaultdict(lambda: [0.0, 0, 0])
    for r in rows:
        p = max(r["probabilities"].values())
        ok = int(r["predicted_label"] == r["gold"])
        b = min(9, int(p*10))
        bins[b][0] += p; bins[b][1] += ok; bins[b][2] += 1
    n = len(rows); e = 0.0
    for s, y, c in bins.values():
        e += (c/n) * abs(s/c - y/c)
    return round(e, 4)

def per_class(rows, decided=None):
    """decided: optional fn(row)->bool; counts decided-correct per gold class."""
    tot, cor, dec = Counter(), Counter(), Counter()
    for r in rows:
        g = r["gold"]; tot[g] += 1
        d = True if decided is None else decided(r)
        if d:
            dec[g] += 1
            if r["predicted_label"] == g: cor[g] += 1
    return {g: {"n": tot[g], "decided": dec[g], "decided_correct": cor[g]}
            for g in sorted(tot)}

def gated(rows, thr_pair, thr_ev, fake_label):
    def unc(r):
        thr = thr_pair if r["arm"] in ("P0", "P3") else thr_ev
        return (r["predicted_label"] == fake_label) != (r["fake_probability"] >= thr)
    n = len(rows); u = sum(unc(r) for r in rows)
    hl = sum(r["predicted_label"] == r["gold"] and not unc(r) for r in rows)
    incl = sum(r["predicted_label"] == r["gold"] for r in rows)
    return {"n": n, "n_uncertain": u, "decided_fraction": round(1-u/n, 4),
            "acc_headline": round(hl/n, 4), "acc_incl": round(incl/n, 4),
            "per_class": per_class(rows, decided=lambda r: not unc(r))}

def plain(rows):
    n = len(rows)
    acc = sum(r["predicted_label"] == r["gold"] for r in rows)/n
    return {"n": n, "acc": round(acc, 4), "per_class": per_class(rows)}

def by_arm(rows):
    d = defaultdict(list)
    for r in rows: d[r["arm"]].append(r)
    return d

out = {}

# ---------- MMFakeBench ----------
mmf_val = load(MID/"trained_mmfakebench_val_v1/paired.predictions.jsonl")
mmf_test = [r for r in load(MID/"trained_mmfakebench_test_v1/paired.predictions.jsonl")
            if r.get("status") == "ok"]
mmf_base = load(MID/"baseline_mmfakebench_val_v1/paired.predictions.jsonl")
for name, rows in [("winner_val", mmf_val), ("winner_test", mmf_test), ("baseline_val", mmf_base)]:
    out[f"mmf_{name}"] = {**margin_stats(rows), **screen_stats(rows, 0.5),
                         "ece_binary": ece_bin(rows, "original"),
                         "ece_top": ece_top(rows), **plain(rows)}

# ---------- NewsCLIPpings ----------
sA = by_arm(load(V2/"preds_stageA_300.jsonl"))
sB = by_arm(load(V2/"preds_stageB_300.jsonl"))
sP = by_arm(load(V2/"uplift/preds_scale_probe_300.jsonl"))
sW = by_arm(load(V2/"preds_wiki_300.jsonl"))
THR_A = (0.5, 0.5); THR_B = (0.5456, 0.52); THR_W = (0.5849, 0.2981)
for tag, arms, thrs in [("stageA", sA, THR_A), ("stageB", sB, THR_B),
                        ("scale", sP, THR_A), ("armW", sW, THR_W)]:
    for arm in ("P0", "P1A"):
        if arm not in arms: continue
        rows = arms[arm]
        thr = thrs[0] if arm == "P0" else thrs[1]
        out[f"ncp_{tag}_{arm}"] = {**margin_stats(rows), **screen_stats(rows, thr),
            "ece_binary": ece_bin(rows, "pristine"), "ece_top": ece_top(rows),
            **gated(rows, thrs[0], thrs[1], "falsified")}
ncp_tr = load(MID/"trained_newsclippings_val_v1/paired.predictions.jsonl")
ncp_bl = load(MID/"baseline_newsclippings_val_v1/paired.predictions.jsonl")
for name, rows in [("trained_val", ncp_tr), ("baseline_val", ncp_bl)]:
    out[f"ncp_{name}"] = {**margin_stats(rows), **screen_stats(rows, 0.5),
                          "ece_binary": ece_bin(rows, "pristine"),
                          "ece_top": ece_top(rows), **plain(rows)}

# ---------- VERITE ----------
for arm in ("base", "transfer", "evidence", "adapted"):
    rows = load(V2/f"verite_out/preds_{arm}.jsonl")
    out[f"verite_heldout_{arm}"] = {**margin_stats(rows), **screen_stats(rows, 0.5),
        "ece_binary": ece_bin(rows, "true"), "ece_top": ece_top(rows), **plain(rows)}
for arm in ("base", "transfer", "adapted"):
    rows = load(V2/f"uplift/preds_verite_full_{arm}.jsonl")
    out[f"verite_full_{arm}"] = {**margin_stats(rows), **plain(rows)}

print(json.dumps(out, indent=1))
