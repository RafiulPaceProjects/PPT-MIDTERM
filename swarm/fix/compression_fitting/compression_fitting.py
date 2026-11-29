#!/usr/bin/env python3
"""FIX B: compression index (avenue 8215ac59) + Stage B plain-threshold
recompute for the fitting-cost ledger (avenue 8e04b4b8).

Stored outputs only, $0. Verdict rule copied from
v2_probe/audit_scorer.py and the census script: an item is uncertain
when the choice form's label side and the screen's thresholded call
disagree: unc = (predicted_label == "falsified") != (fake_probability >= thr),
thr = pair-only threshold for arms P0/P3, evidence threshold otherwise.

COMPRESSION INDEX, definition fixed before computing (from dream 5
avenue Y2, whose named components are the gate knob, the census
both-near-line class, and the screen call range):
Read the checkpoint's P0 arm over the 300 probe items at the
checkpoint's registered thresholds. An item is compressed when BOTH
hold, with the census's own constants:
  choice near its line: max choice probability < 0.60
    (for a two-label form the same as top-2 margin < 0.20, the gate knob)
  screen near its line: |fake_probability - screen threshold| < 0.10
Index = compressed items / 300.
Supporting components printed beside it:
  C1 share of P0 items under the gate knob (choice top prob < 0.60)
  C2 share of the checkpoint's abstentions (all arms pooled) in the
     both-near-line census class, census rule, each arm at its own thr
  C3 screen call range on P0: distinct thresholded calls, n saying fake
Registered demand (dream 5): the checkpoints whose stratified reads
came back degenerate (Stage A, Stage B, scale probe) must score
above the one whose reads did not (Arm W).
"""
import json
from collections import defaultdict
from pathlib import Path

V2 = Path.home() / "workspace/misinfo_run/v2_probe"
OUT = Path.home() / "workspace/misinfo_run/swarm_tests/fix/compression_fitting"
C_FIRM, S_NEAR = 0.60, 0.10

order = [json.loads(l)["id"] for l in open(V2 / "probe_items.jsonl")]

def load(name, sub=""):
    by_arm = defaultdict(dict)
    for line in open(V2 / sub / name):
        r = json.loads(line)
        if r["arm"] != "TIER1":
            by_arm[r["arm"]][r["id"]] = r
    return by_arm

def thr_for(arm, thrs):
    return thrs[0] if arm in ("P0", "P3") else thrs[1]

def is_unc(row, thrs):
    return (row["predicted_label"] == "falsified") != (row["fake_probability"] >= thr_for(row["arm"], thrs))

def reads(rows, thrs):
    n = len(order)
    unc = sum(1 for i in order if is_unc(rows[i], thrs))
    head = sum(1 for i in order if rows[i]["predicted_label"] == rows[i]["gold"] and not is_unc(rows[i], thrs)) / n
    incl = sum(1 for i in order if rows[i]["predicted_label"] == rows[i]["gold"]) / n
    lost = sum(1 for i in order if rows[i]["predicted_label"] == rows[i]["gold"] and is_unc(rows[i], thrs))
    return {"n": n, "n_uncertain": unc, "decided_fraction": (n - unc) / n,
            "acc_headline": head, "acc_incl_uncertain": incl, "lost_correct": lost}

SETS = {
    "stageA": (load("preds_stageA_300.jsonl"), (0.5, 0.5)),
    "stageB": (load("preds_stageB_300.jsonl"), (0.5456, 0.52)),
    "armW": (load("preds_wiki_300.jsonl"), (0.5849, 0.2981)),
    "scale_probe": (load("preds_scale_probe_300.jsonl", "uplift"), (0.5, 0.5)),
}
PLAIN = (0.5, 0.5)

out = {"sanity": {}, "compression": {}, "stageB_plain": {}, "armW_plain": {},
       "stageB_fitted": {}, "armW_fitted": {}, "screen_calls": {}}

# ---- sanity: reproduce census uncertain counts at registered thresholds
expect_unc = {"stageA": {"P0": 44, "P1A": 56, "P2A": 56, "P1B": 80},
              "stageB": {"P0": 155, "P1A": 6, "P2A": 6, "P1B": 0},
              "armW": {"P0": 16, "P1A": 63},
              "scale_probe": {"P0": 274}}
for name, (by_arm, thrs) in SETS.items():
    got = {arm: reads(rows, thrs)["n_uncertain"] for arm, rows in by_arm.items()}
    out["sanity"][name] = {"expected": expect_unc[name], "got": got,
                           "match": got == expect_unc[name]}

# ---- compression index on P0 + components
for name, (by_arm, thrs) in SETS.items():
    rows = by_arm["P0"]
    thr = thrs[0]
    comp = knob = 0
    screen_fake = 0
    for i in order:
        r = rows[i]
        c = max(r["probabilities"].values())
        under_knob = c < C_FIRM
        knob += int(under_knob)
        comp += int(under_knob and abs(r["fake_probability"] - thr) < S_NEAR)
        screen_fake += int(r["fake_probability"] >= thr)
    # C2: pooled abstentions across arms, census classes
    tot_unc = both_near = 0
    for arm, arows in by_arm.items():
        athr = thr_for(arm, thrs)
        for i in order:
            r = arows[i]
            if not is_unc(r, thrs):
                continue
            tot_unc += 1
            c = max(r["probabilities"].values())
            s = abs(r["fake_probability"] - athr)
            both_near += int(c < C_FIRM and s < S_NEAR)
    out["compression"][name] = {
        "thresholds": thrs, "n": 300,
        "index_compressed_n": comp, "index": comp / 300,
        "C1_under_gate_knob_n": knob, "C1": knob / 300,
        "C2_abstentions_n": tot_unc, "C2_both_near_line_n": both_near,
        "C2": (both_near / tot_unc) if tot_unc else None,
        "C3_screen_says_fake_n_P0": screen_fake,
        "C3_screen_calls_P0": 2 if 0 < screen_fake < 300 else 1,
    }

# ---- full reads at fitted and plain thresholds, Stage B and Arm W
for name, key in (("stageB", "stageB"), ("armW", "armW")):
    by_arm, thrs = SETS[name]
    for label, use_thrs, dest in (("fitted", thrs, key + "_fitted"), ("plain", PLAIN, key + "_plain")):
        per = {}
        p0_dec = reads(by_arm["P0"], use_thrs)["decided_fraction"]
        for arm, rows in sorted(by_arm.items()):
            rd = reads(rows, use_thrs)
            rd["leg1_gap_points"] = round(abs(rd["decided_fraction"] - p0_dec) * 100, 2)
            per[arm] = rd
        out[dest] = per
    # screen call counts per arm at both threshold sets
    sc = {}
    for arm, rows in sorted(by_arm.items()):
        sc[arm] = {}
        for label, use_thrs in (("fitted", thrs), ("plain", PLAIN)):
            thr = thr_for(arm, use_thrs)
            sc[arm][label] = sum(1 for i in order if rows[i]["fake_probability"] >= thr)
    out["screen_calls"][name] = sc

(OUT / "results.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out["sanity"], indent=1))
print(json.dumps(out["compression"], indent=1))
print(json.dumps({k: out[k] for k in ("stageB_fitted", "stageB_plain", "armW_fitted", "armW_plain")}, indent=1))
print(json.dumps(out["screen_calls"], indent=1))
