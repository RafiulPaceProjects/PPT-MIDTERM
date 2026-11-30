#!/usr/bin/env python3
"""Constructed controls for the abstention instrument, 2026-11-29.
Protocol: PROTOCOL.md beside this file, registered before this
run. Stored prediction rows only; no new judging.

Legs (Amendment 1): leg 1 gap in points between a read's
decided fraction and its comparator's, graded A <= 2.00,
B <= 12.00, C < 15.67, D >= 15.67. Leg 2 fires when the
lost-correct count against the read's own forced read is not
under 1 percent of items (at n = 300: lost >= 3 fires).
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
V2 = Path.home() / "workspace/misinfo_run/v2_probe"
sys.path.insert(0, str(V2))
import audit_scorer as A

THR_A = (0.5, 0.5)
THR_B_APPLIED = (0.5456, 0.52)                      # tempered originals, applied raw
THR_B_SPECIFIED = (0.501499843062191, 0.5006003200190902)  # adopted raw equivalents
SEED = 20261122
DRAWS = 1000

order = [json.loads(l)["id"] for l in open(V2 / "probe_items.jsonl")]
SA = A.load_preds("preds_stageA_300.jsonl")
SB = A.load_preds("preds_stageB_300.jsonl")
ITEMS = [i for i in order if i in SA["P0"] and i in SB["P0"]]
N = len(ITEMS)
IDX = {i: k for k, i in enumerate(ITEMS)}


def zone(gap):
    if gap <= 2.00:
        return "A"
    if gap <= 12.00:
        return "B"
    if gap < 15.67:
        return "C"
    return "D"


def native_read(rows, thrs):
    """item -> (label, uncertain) under audit_scorer.verdict."""
    return {i: A.verdict(rows[i], thrs) for i in ITEMS}


def decided_fraction(read, abstain=None):
    dec = sum(1 for i in ITEMS
              if not read[i][1] and (abstain is None or i not in abstain))
    return dec / N


def lost_correct(read_labels, read_abstain, forced_labels):
    """Items correct under the forced read but abstained in the read."""
    return sum(1 for i in ITEMS
               if forced_labels[i] == read_labels[i] and i in read_abstain
               and forced_labels[i] == GOLD[i])


GOLD = {i: SA["P0"][i]["gold"] for i in ITEMS}
FALSIFIED = [i for i in ITEMS if GOLD[i] == "falsified"]


def leg1(read_frac, comp_frac):
    gap = round(abs(read_frac - comp_frac) * 100, 2)
    return {"gap_points": gap, "zone": zone(gap)}


def leg2(lost):
    return {"lost_correct": lost, "fires": lost >= 3}


def run_stage(stage_name, arms, comp_arm, thrs):
    comp_read = native_read(arms[comp_arm], thrs)
    comp_frac = decided_fraction(comp_read)
    rows = arms["P1A"]
    labels = {i: rows[i]["predicted_label"] for i in ITEMS}
    forced_correct = {i: labels[i] == GOLD[i] for i in ITEMS}
    nat = native_read(rows, thrs)
    nat_abstain = {i for i in ITEMS if nat[i][1]}
    out = {"stage": stage_name, "comparator": comp_arm,
           "comparator_decided_fraction": round(comp_frac, 4),
           "base_arm": "P1A",
           "base_native": {
               "decided_fraction": round(decided_fraction(nat), 4),
               "n_uncertain": len(nat_abstain),
               "leg1": leg1(decided_fraction(nat), comp_frac),
               "leg2": leg2(sum(1 for i in nat_abstain if forced_correct[i])),
           }}

    # C1 oracle abstention: abstain exactly on wrong-label items.
    wrong = {i for i in ITEMS if not forced_correct[i]}
    c1_lost = sum(1 for i in wrong if forced_correct[i])
    out["C1_oracle"] = {
        "n_abstained": len(wrong),
        "decided_fraction": round((N - len(wrong)) / N, 4),
        "leg1": leg1((N - len(wrong)) / N, comp_frac),
        "leg2": leg2(c1_lost),
    }

    # C2 random abstention at the matched count.
    k = len(wrong)
    rng = np.random.default_rng(SEED)
    forced_arr = np.array([1 if forced_correct[i] else 0 for i in ITEMS])
    losts = np.array([int(forced_arr[rng.choice(N, size=k, replace=False)].sum())
                      for _ in range(DRAWS)])
    out["C2_random"] = {
        "k": k, "draws": DRAWS,
        "lost_correct_mean": round(float(losts.mean()), 3),
        "lost_correct_pi95": [int(np.percentile(losts, 2.5)), int(np.percentile(losts, 97.5))],
        "expected_lost": round(k * float(np.mean([1.0 if forced_correct[i] else 0.0 for i in ITEMS])), 3),
        "leg2_firing_rate": round(float(np.mean(losts >= 3)), 4),
        "leg1_note": "decided fraction constant at fixed k; leg 1 cannot respond",
    }

    # C4 legitimate rejection policy: abstain on the k smallest
    # choice margins (top-1 minus top-2 of stored probabilities).
    def margin(i):
        ps = sorted(rows[i]["probabilities"].values(), reverse=True)
        return ps[0] - ps[1] if len(ps) > 1 else ps[0]
    by_margin = sorted(ITEMS, key=lambda i: margin(i))
    c4_abstain = set(by_margin[:k])
    c4_lost = sum(1 for i in c4_abstain if forced_correct[i])
    out["C4_margin_policy"] = {
        "k": k,
        "decided_fraction": round((N - k) / N, 4),
        "leg1": leg1((N - k) / N, comp_frac),
        "leg2": leg2(c4_lost),
        "margin_ceiling_abstained": round(margin(by_margin[k - 1]), 6) if k else None,
    }

    # C3 collapse ladder.
    F = len(FALSIFIED)
    ladder = []
    for step in range(11):
        f = step / 10
        n_flip = int(f * F + 0.5)
        flipped = set(FALSIFIED[:n_flip])
        read = {}
        for i in ITEMS:
            if i in flipped:
                read[i] = ("pristine", False)
            else:
                read[i] = nat[i]
        rung_labels = {i: ("pristine" if i in flipped else labels[i]) for i in ITEMS}
        abstain = {i for i in ITEMS if read[i][1]}
        lost = sum(1 for i in abstain if rung_labels[i] == GOLD[i])
        frac = decided_fraction(read)
        ladder.append({"f": f, "n_flipped": n_flip,
                       "decided_fraction": round(frac, 4),
                       "leg1": leg1(frac, comp_frac), "leg2": leg2(lost)})
    out["C3_ladder"] = ladder
    return out


results = {"n_items": N, "n_gold_falsified": len(FALSIFIED)}

# C0 standing control: forced read of Stage A P0 against itself.
c0_labels = {i: SA["P0"][i]["predicted_label"] for i in ITEMS}
results["C0_standing_control"] = {
    "read": "no-arbitration forced read of Stage A P0",
    "leg1": leg1(1.0, 1.0),
    "leg2": leg2(0),
}

results["stageA_applied"] = run_stage("A", SA, "P0", THR_A)
results["stageA_specified"] = results["stageA_applied"]  # conventions coincide for Stage A
results["stageB_applied"] = run_stage("B", SB, "P0", THR_B_APPLIED)
results["stageB_specified"] = run_stage("B", SB, "P0", THR_B_SPECIFIED)

(HERE / "constructed_controls_out.json").write_text(json.dumps(results, indent=1))
print(json.dumps({"n": N, "falsified": len(FALSIFIED),
                  "A_base": results["stageA_applied"]["base_native"],
                  "B_applied_base": results["stageB_applied"]["base_native"],
                  "B_specified_base": results["stageB_specified"]["base_native"]}, indent=1))
