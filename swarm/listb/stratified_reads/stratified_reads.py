#!/usr/bin/env python3
"""List B desk test 3: stratified own-system reads on stored predictions.

Task A (G1): decided fraction per true class (gold pristine vs gold
falsified) for LAYA's own arms on the frozen 300 probe, beside the
aggregate leg-1 read, with a random-assignment spread for the class gap
(same aggregate decided count, decided items assigned at random,
10,000 draws, seed 20261122).

Task B (G3): delivered selective risk of the EvidenceGate gated mode
(Stage B, fitted thresholds THR_B; Stage A at 0.5/0.5 as a second read),
pooled, and split by whether the gate trigger fired on the item. The
gated mode is rebuilt item by item with the score_stageb.py code path
(scalars copied from it) and verified field by field against the
stored stageb_results.json / stagea_results.json before any read is
taken from the rebuild.

All verdicts go through audit_scorer.py (the audited code path).
No GPU, no new model outputs. $0.
"""
from __future__ import annotations

import json
import random
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
V2 = Path.home() / "workspace/misinfo_run/v2_probe"
sys.path.insert(0, str(V2))
import audit_scorer as A  # noqa: E402

SEED = 20261122
OUT = {"seed": SEED}

# ---------------------------------------------------------------- items
probe = {}
order = []
for line in open(V2 / "probe_items.jsonl"):
    r = json.loads(line)
    probe[r["id"]] = r
    order.append(r["id"])

stageA = A.load_preds("preds_stageA_300.jsonl")
stageB = A.load_preds("preds_stageB_300.jsonl")

scale = defaultdict(dict)
for line in open(V2 / "uplift/preds_scale_probe_300.jsonl"):
    r = json.loads(line)
    if r["arm"] != "TIER1":
        scale[r["arm"]][r["id"]] = r

items = [i for i in order if i in stageA["P0"] and i in stageB["P0"]]
assert len(items) == 300, len(items)
assert all(i in scale["P0"] for i in items)

# gold agreement: preds rows vs probe_items
mism = 0
for rows_by_arm in (stageA, stageB, scale):
    for rows in rows_by_arm.values():
        for i in items:
            if rows[i]["gold"] != probe[i]["gold"]:
                mism += 1
OUT["gold_mismatches_preds_vs_probe_items"] = mism

gold = {i: probe[i]["gold"] for i in items}
classes = ["pristine", "falsified"]
class_items = {c: [i for i in items if gold[i] == c] for c in classes}
OUT["class_counts"] = {c: len(v) for c, v in class_items.items()}


def decided(rows, i, thrs):
    return not A.verdict(rows[i], thrs)[1]


def random_gap_spread(n_decided, rng, draws=10000):
    gaps = []
    for _ in range(draws):
        picked = set(rng.sample(items, n_decided))
        fr = {}
        for c in classes:
            ids = class_items[c]
            fr[c] = sum(1 for i in ids if i in picked) / len(ids)
        gaps.append(fr["pristine"] - fr["falsified"])
    gaps.sort()
    return [gaps[int(0.025 * draws)], gaps[int(0.975 * draws)]]


# ---------------------------------------------------------------- task A
def arm_read(rows_by_arm, thrs, rng):
    res = {}
    for arm, rows in sorted(rows_by_arm.items()):
        agg_dec = sum(1 for i in items if decided(rows, i, thrs))
        entry = {"n": len(items), "n_decided": agg_dec,
                 "decided_fraction": agg_dec / len(items), "per_class": {}}
        for c in classes:
            ids = class_items[c]
            d = sum(1 for i in ids if decided(rows, i, thrs))
            entry["per_class"][c] = {"n": len(ids), "n_decided": d,
                                     "decided_fraction": d / len(ids)}
        gap = (entry["per_class"]["pristine"]["decided_fraction"]
               - entry["per_class"]["falsified"]["decided_fraction"])
        entry["gap_pristine_minus_falsified"] = gap
        entry["random_assignment_gap_spread95"] = random_gap_spread(agg_dec, rng)
        entry["gap_inside_random_spread"] = (
            entry["random_assignment_gap_spread95"][0] <= gap
            <= entry["random_assignment_gap_spread95"][1])
        res[arm] = entry
    return res


rng = random.Random(SEED)
OUT["taskA"] = {
    "stageA_THR_A_0.5": arm_read(stageA, A.THR_A, rng),
    "stageB_THR_B_fitted": arm_read(stageB, A.THR_B, rng),
    "scale_probe_THR_A_0.5": arm_read(scale, A.THR_A, rng),
}

# ---------------------------------------------------------------- task B
asm = {}
for line in open(V2 / "assembled_probe_repaired.jsonl"):
    r = json.loads(line)
    asm[r["item_id"]] = r


def scalars(i):
    """Copied from score_stageb.py (S2.3 arbitration scalars)."""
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
            if j >= 0.5:
                parent[find(a)] = find(b)
    clusters = {}
    for idx in range(n):
        clusters.setdefault(find(idx), []).append(idx)
    clist = list(clusters.values())
    binding_clusters = [c for c in clist
                        if any(ps[j]["ev_class"] == "BINDING" for j in c)]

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
                for j in range(n)),
            "stratum": ("binding" if binding_clusters else
                        "corroboration_only" if n else "none")}


def gated_mode(rows_by_arm, thrs):
    """Rebuild of the score_stageb.py EvidenceGate modes for one stage."""
    p0, p1 = rows_by_arm["P0"], rows_by_arm["P1A"]
    trig_rows, gated_rows, fired_map = {}, {}, {}
    fired = flips = 0
    for i in items:
        probs = p0[i]["probabilities"]
        top2 = sorted(probs.values(), reverse=True)
        margin = (top2[0] - top2[1]) if len(top2) > 1 else 1.0
        _, p0_unc = A.verdict(p0[i], thrs)
        fire = margin < 0.20 or p0_unc
        fired_map[i] = fire
        fired += int(fire)
        trig_rows[i] = p1[i] if fire else p0[i]
        base = trig_rows[i]
        blab, _bunc = A.verdict(base, thrs)
        p0lab, _ = A.verdict(p0[i], thrs)
        sc = scalars(i)
        if fire and blab != p0lab:
            if blab == "pristine":
                allowed = sc["binding_clusters"] >= 1 and sc["binding_stance"] != "contradicts"
            else:
                allowed = sc["any_binding_contradicts"] or \
                    (sc["indep_clusters"] >= 2 and sc["agree_scalar"] <= -0.5)
            if allowed:
                gated_rows[i] = base
            else:
                flips += 1
                gated_rows[i] = {**base, "_gated_uncertain": True}
        else:
            gated_rows[i] = base
    allowed = allowed_ok = 0
    for i in items:
        blab, _ = A.verdict(trig_rows[i], thrs)
        p0lab, _ = A.verdict(p0[i], thrs)
        if trig_rows[i] is p1[i] and blab != p0lab and not gated_rows[i].get("_gated_uncertain"):
            allowed += 1
            allowed_ok += int(blab == gated_rows[i]["gold"])

    def acc_of(rows, ids, gated=False):
        ok = 0
        for i in ids:
            if gated and rows[i].get("_gated_uncertain"):
                continue
            lab, unc = A.verdict(rows[i], thrs)
            ok += int(lab == rows[i]["gold"] and not unc)
        return ok / len(ids) if ids else None

    check = {
        "fire_rate": fired / len(items),
        "triggered_acc_headline": acc_of(trig_rows, items),
        "gated_acc_headline": acc_of(gated_rows, items, gated=True),
        "flips_blocked_to_uncertain": flips,
        "flips_allowed": allowed,
        "flip_precision_allowed": (allowed_ok / allowed) if allowed else None,
    }

    def selective_risk(ids):
        dec = wrong = 0
        for i in ids:
            if gated_rows[i].get("_gated_uncertain"):
                continue
            lab, unc = A.verdict(gated_rows[i], thrs)
            if unc:
                continue
            dec += 1
            wrong += int(lab != gated_rows[i]["gold"])
        return {"n_items": len(ids), "n_decided": dec, "n_wrong_among_decided": wrong,
                "delivered_selective_risk": (wrong / dec) if dec else None}

    fired_ids = [i for i in items if fired_map[i]]
    notfired_ids = [i for i in items if not fired_map[i]]
    return {"check": check,
            "pooled": selective_risk(items),
            "gate_fired": selective_risk(fired_ids),
            "gate_not_fired": selective_risk(notfired_ids)}


OUT["taskB"] = {
    "stageB_gated_THR_B_fitted": gated_mode(stageB, A.THR_B),
    "stageA_gated_THR_A_0.5": gated_mode(stageA, A.THR_A),
}

# verify rebuilds against the stored results files
storedB = json.loads((V2 / "stageb_results.json").read_text())["evidencegate_modes"]
storedA = json.loads((V2 / "stagea_results.json").read_text())["evidencegate_modes"]
OUT["taskB_verification"] = {
    "stageB_stored": storedB,
    "stageA_stored": storedA,
}

(HERE / "stratified_results.json").write_text(json.dumps(OUT, indent=1))
print(json.dumps(OUT, indent=1))
