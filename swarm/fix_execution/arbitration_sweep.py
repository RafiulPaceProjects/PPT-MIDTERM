#!/usr/bin/env python3
"""Failure 7.6 named sweep, run 2026-11-29: the S2.3 arbitration
cutoffs (passage-clustering Jaccard, independent-cluster count,
agree_scalar) swept once on the stored reads, the way the gate knob
was swept in Fix C. Machinery copied from Fix C's gate_knob.py
(itself the stratified reads rebuild, verdicts through
v2_probe/audit_scorer.py), with the three cutoffs as parameters.

Stage B is read at the RECORDED applied thresholds (0.5456, 0.52),
not the adopted raw equivalents, so the base case is comparable to
the record: at the registered cutoffs (Jaccard 0.5, clusters 2,
agree -0.5) and knob 0.20 it must reproduce the board's counts,
Stage B 122 blocked and 29 allowed, Stage A 50 blocked and 3
allowed, before any swept value is reported.
"""
import json
import sys
from pathlib import Path

HOME = Path.home()
V2 = HOME / "workspace/misinfo_run/v2_probe"
sys.path.insert(0, str(V2))
import audit_scorer as A

probe = {}
order = []
for line in open(V2 / "probe_items.jsonl"):
    r = json.loads(line)
    probe[r["id"]] = r
    order.append(r["id"])
stageA = A.load_preds("preds_stageA_300.jsonl")
stageB = A.load_preds("preds_stageB_300.jsonl")
items = [i for i in order if i in stageA["P0"] and i in stageB["P0"]]
assert len(items) == 300
asm = {}
for line in open(V2 / "assembled_probe_repaired.jsonl"):
    r = json.loads(line)
    asm[r["item_id"]] = r


def scalars(i, jac):
    ps = asm[i]["arms"]["A_headline"]["passages"]
    n = len(ps)
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def tokset(p):
        return set(p["snippet"].lower().split())

    for a in range(n):
        for b in range(a + 1, n):
            ta, tb = tokset(ps[a]), tokset(ps[b])
            j = len(ta & tb) / max(len(ta | tb), 1)
            if j >= jac:
                parent[find(a)] = find(b)
    clusters = {}
    for idx in range(n):
        clusters.setdefault(find(idx), []).append(idx)
    clist = list(clusters.values())
    binding_clusters = [c for c in clist if any(ps[j]["ev_class"] == "BINDING" for j in c)]

    def cluster_stance(c):
        return ps[c[0]]["stance"]

    stances = [cluster_stance(c) for c in clist]
    agree = (stances.count("supports") - stances.count("contradicts")) / max(len(clist), 1)
    return {"binding_clusters": len(binding_clusters),
            "indep_clusters": len(clist),
            "agree_scalar": agree,
            "binding_stance": cluster_stance(binding_clusters[0]) if binding_clusters else None,
            "any_binding_contradicts": any(
                ps[j]["ev_class"] == "BINDING" and ps[j]["stance"] == "contradicts"
                for j in range(n))}


def flip_counts(rows_by_arm, thrs, knob, jac, min_clusters, agree_cut):
    SC = {i: scalars(i, jac) for i in items}
    p0, p1 = rows_by_arm["P0"], rows_by_arm["P1A"]
    blocked = allowed = 0
    for i in items:
        probs = p0[i]["probabilities"]
        top2 = sorted(probs.values(), reverse=True)
        margin = (top2[0] - top2[1]) if len(top2) > 1 else 1.0
        _, p0_unc = A.verdict(p0[i], thrs)
        fire = margin < knob or p0_unc
        if not fire:
            continue
        base = p1[i]
        blab, _ = A.verdict(base, thrs)
        p0lab, _ = A.verdict(p0[i], thrs)
        if blab == p0lab:
            continue
        sc = SC[i]
        if blab == "pristine":
            ok = sc["binding_clusters"] >= 1 and sc["binding_stance"] != "contradicts"
        else:
            ok = sc["any_binding_contradicts"] or \
                (sc["indep_clusters"] >= min_clusters and sc["agree_scalar"] <= agree_cut)
        if ok:
            allowed += 1
        else:
            blocked += 1
    return {"flips_blocked": blocked, "flips_allowed": allowed}


THR_B_RECORDED = (0.5456, 0.52)
out = {}
base_b = flip_counts(stageB, THR_B_RECORDED, 0.20, 0.5, 2, -0.5)
base_a = flip_counts(stageA, A.THR_A, 0.20, 0.5, 2, -0.5)
out["base_case"] = {"stageB": base_b, "stageA": base_a}
assert base_b == {"flips_blocked": 122, "flips_allowed": 29}, base_b
assert base_a == {"flips_blocked": 50, "flips_allowed": 3}, base_a
print("BASE CASE REPRODUCED: stageB 122 blocked / 29 allowed; stageA 50 / 3")

sweeps = {}
for jac in (0.3, 0.5, 0.7):
    sweeps[f"jaccard_{jac}"] = {
        "stageB": flip_counts(stageB, THR_B_RECORDED, 0.20, jac, 2, -0.5),
        "stageA": flip_counts(stageA, A.THR_A, 0.20, jac, 2, -0.5)}
for mc in (1, 2, 3):
    sweeps[f"min_clusters_{mc}"] = {
        "stageB": flip_counts(stageB, THR_B_RECORDED, 0.20, 0.5, mc, -0.5),
        "stageA": flip_counts(stageA, A.THR_A, 0.20, 0.5, mc, -0.5)}
for ac in (-0.3, -0.5, -0.7):
    sweeps[f"agree_cut_{ac}"] = {
        "stageB": flip_counts(stageB, THR_B_RECORDED, 0.20, 0.5, 2, ac),
        "stageA": flip_counts(stageA, A.THR_A, 0.20, 0.5, 2, ac)}
out["sweeps"] = sweeps
print(json.dumps(sweeps, indent=1))
Path(__file__).with_name("arbitration_sweep_results.json").write_text(json.dumps(out, indent=1))
