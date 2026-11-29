#!/usr/bin/env python3
"""Fix 5 compute items, 2026-11-29.

D2 (avenue cd9428b4), first step: slice tags for the frozen 300 probe
items by insufficiency type, from stored fields only: the evidence
stratum of the item's frozen A_headline set (binding / corroboration
only / none), whether any binding passage contradicts, and whether
the two forms disagree at THR_A on the Stage A P0 read.

X2 (avenue 0570c22b), larger form: fit the choice temperature by NLL
in one evidence context of the Stage A P0 read and read calibration
(ECE, audit_scorer.ece) in another context, against T = 1 and the
target context's own fit.
"""
import json
import math
import sys
from collections import Counter
from pathlib import Path

HOME = Path.home()
V2 = HOME / "workspace/misinfo_run/v2_probe"
sys.path.insert(0, str(V2))
import audit_scorer as A

def load_jsonl(p):
    return [json.loads(l) for l in open(p) if l.strip()]

asm = {}
for r in load_jsonl(V2 / "assembled_probe_repaired.jsonl"):
    asm[r["item_id"]] = r
stageA = {}
for r in load_jsonl(V2 / "preds_stageA_300.jsonl"):
    if r["arm"] != "TIER1":
        stageA.setdefault(r["arm"], {})[r["id"]] = r
order = [json.loads(l)["id"] for l in open(V2 / "probe_items.jsonl")]
items = [i for i in order if i in stageA["P0"] and i in asm]
assert len(items) == 300

def scalars(i):
    ps = asm[i]["arms"]["A_headline"]["passages"]
    binding = any(p["ev_class"] == "BINDING" for p in ps)
    contradicts = any(p["ev_class"] == "BINDING" and p["stance"] == "contradicts" for p in ps)
    stratum = "binding" if binding else ("corroboration_only" if ps else "none")
    return stratum, contradicts

tags = []
for i in items:
    stratum, contradicts = scalars(i)
    r = stageA["P0"][i]
    disagree = (r["predicted_label"] == "falsified") != (
        r.get("fake_probability") is not None and r["fake_probability"] >= 0.5)
    if stratum == "none":
        insuff = "absent_evidence"
    elif contradicts:
        insuff = "contradictory_evidence"
    elif stratum == "corroboration_only":
        insuff = "weak_evidence_corroboration_only"
    else:
        insuff = "binding_evidence_no_contradiction"
    tags.append({"item": i, "gold": r["gold"], "evidence_stratum": stratum,
                 "any_binding_contradicts": contradicts,
                 "forms_disagree_at_thr_a": disagree,
                 "insufficiency_type": insuff})
outdir = Path(__file__).parent
with open(outdir / "d2_slice_tags.jsonl", "w") as fh:
    for t in tags:
        fh.write(json.dumps(t) + "\n")
counts = Counter(t["insufficiency_type"] for t in tags)
strata = Counter(t["evidence_stratum"] for t in tags)
print("D2 slice tags written:", len(tags), dict(counts), "| strata:", dict(strata))

# ---- X2 larger form: cross-context temperature transfer
def tempered_probs(pvec, T):
    z = {k: math.log(max(v, 1e-12)) / T for k, v in pvec.items()}
    m = max(z.values())
    e = {k: math.exp(v - m) for k, v in z.items()}
    s = sum(e.values())
    return {k: v / s for k, v in e.items()}

def fit_T(rows):
    def nll(T):
        tot = 0.0
        for r in rows:
            p = tempered_probs(r["probabilities"], T)[r["gold"]]
            tot += -math.log(max(p, 1e-12))
        return tot / len(rows)
    grid = [0.05 + 0.01 * i for i in range(496)]
    best = min(grid, key=nll)
    lo, hi = max(0.01, best - 0.02), best + 0.02
    for _ in range(60):
        m1 = lo + (hi - lo) / 3
        m2 = hi - (hi - lo) / 3
        if nll(m1) < nll(m2):
            hi = m2
        else:
            lo = m1
    return (lo + hi) / 2

def ece_at(rows, T):
    conf, corr = [], []
    for r in rows:
        p = tempered_probs(r["probabilities"], T)
        lab = max(p, key=p.get)
        conf.append(p[lab])
        corr.append(1 if lab == r["gold"] else 0)
    return A.ece(conf, corr)

by_stratum = {}
for i in items:
    s, _ = scalars(i)
    by_stratum.setdefault(s, []).append(stageA["P0"][i])
fits = {s: fit_T(rs) for s, rs in by_stratum.items()}
print("X2 fitted temperatures by context:", {s: round(t, 4) for s, t in fits.items()},
      "| n:", {s: len(rs) for s, rs in by_stratum.items()})
x2 = {}
for src in by_stratum:
    for tgt in by_stratum:
        if src == tgt:
            continue
        x2[f"{src}_to_{tgt}"] = {
            "source_T": fits[src], "target_n": len(by_stratum[tgt]),
            "ece_target_at_source_T": ece_at(by_stratum[tgt], fits[src]),
            "ece_target_at_T1": ece_at(by_stratum[tgt], 1.0),
            "ece_target_at_own_T": ece_at(by_stratum[tgt], fits[tgt]),
        }
print(json.dumps(x2, indent=1))
(outdir / "x2_transfer_results.json").write_text(json.dumps(
    {"fits": fits, "n_by_stratum": {s: len(rs) for s, rs in by_stratum.items()},
     "transfers": x2}, indent=1))
