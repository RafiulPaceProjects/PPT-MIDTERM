#!/usr/bin/env python3
"""List B test 4: G5 abstention reason census (first step) + G2 L0 read.

Stored predictions only, $0. Verdict rule copied from
v2_probe/audit_scorer.py verdict(): an item is uncertain (abstained)
when the native choice form's label side and the noul screen's
thresholded call disagree:
    unc = (predicted_label == "falsified") != (fake_probability >= thr)
thr = pair_only threshold for arms P0/P3, evidence threshold otherwise.
Native thresholds per set: Stage A (0.5, 0.5); Stage B fitted
(0.5456, 0.52) from stageb_calib_fit.json; Arm W fitted (0.5849,
0.2981) from wiki_calib_fit.json (its scorer's primary accounting);
scale probe P0 at (0.5, 0.5), the registered Run 1 pass-1 read.

Census reason rule (the labeller; fixed before counting):
for each abstained item let c = max native probability (choice form
firmness) and s = |fake_probability - thr| (screen distance from its
line). Constants: choice firm at c >= 0.60; screen near its line at
s < 0.10.
  both_near_line        c < 0.60 and s < 0.10
  choice_near_line_only c < 0.60 and s >= 0.10
  screen_near_line_only c >= 0.60 and s < 0.10
  both_firm_opposed     c >= 0.60 and s >= 0.10
Direction: screen_fired (screen said fake, choice said pristine) or
screen_cleared (choice said falsified, screen said not fake).
"""
import json, math
from collections import Counter, defaultdict
from pathlib import Path

V2 = Path.home() / "workspace/misinfo_run/v2_probe"
OUT = Path.home() / "workspace/misinfo_run/swarm_tests/listb/census_independence"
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
    fake = row.get("fake_probability")
    if fake is None:
        return None
    return (row["predicted_label"] == "falsified") != (fake >= thr_for(row["arm"], thrs))

def acc(rows, items, thrs):
    ok = incl = unc = 0
    for i in items:
        r = rows[i]
        u = is_unc(r, thrs)
        ok += int(r["predicted_label"] == r["gold"] and not u)
        incl += int(r["predicted_label"] == r["gold"])
        unc += int(bool(u))
    n = len(items)
    return {"acc_headline": ok / n, "acc_incl_uncertain": incl / n,
            "n_uncertain": unc, "n": n}

SETS = {
    "stageA": (load("preds_stageA_300.jsonl"), (0.5, 0.5)),
    "stageB": (load("preds_stageB_300.jsonl"), (0.5456, 0.52)),
    "armW": (load("preds_wiki_300.jsonl"), (0.5849, 0.2981)),
    "scale_probe": (load("preds_scale_probe_300.jsonl", "uplift"), (0.5, 0.5)),
}

# ---- sanity: reproduce stored per-arm results + registered pass-1 read
sanity = {}
for setname, stored_name in (("stageA", "stagea_results.json"), ("stageB", "stageb_results.json")):
    stored = json.loads((V2 / stored_name).read_text())
    rows_by_arm, thrs = SETS[setname]
    mine = {arm: acc(rows_by_arm[arm], order, thrs) for arm in rows_by_arm}
    sanity[setname] = {"mine": mine, "stored_keys": list(stored)[:6]}
sp = acc(SETS["scale_probe"][0]["P0"], order, (0.5, 0.5))
sanity["scale_probe_P0_at_0.5"] = sp

# ---- evidence state per item (the study's own strata grouping,
# audit_scorer.strata: tags of the item's A_headline passages)
asm = {}
for line in open(V2 / "assembled_probe_repaired.jsonl"):
    r = json.loads(line)
    asm[r["item_id"]] = r
def ev_state(i):
    ps = asm[i]["arms"]["A_headline"]["passages"]
    tags = {p["tag"] for p in ps}
    if not ps:
        return "absent_no_passages"
    if tags & {"binding_support", "binding_contradict"}:
        return "binding_found"
    if "corroboration" in tags:
        return "corroboration_only"
    return "neither_only"

# ---- Task A: census
census = {}
for setname, (rows_by_arm, thrs) in SETS.items():
    census[setname] = {}
    for arm, rows in sorted(rows_by_arm.items()):
        thr = thr_for(arm, thrs)
        reasons = Counter(); direction = Counter(); evtab = Counter()
        n_unc = 0
        for i in order:
            r = rows[i]
            if not is_unc(r, thrs):
                continue
            n_unc += 1
            c = max(r["probabilities"].values())
            s = abs(r["fake_probability"] - thr)
            if c < C_FIRM and s < S_NEAR:
                reasons["both_near_line"] += 1
            elif c < C_FIRM:
                reasons["choice_near_line_only"] += 1
            elif s < S_NEAR:
                reasons["screen_near_line_only"] += 1
            else:
                reasons["both_firm_opposed"] += 1
            direction["screen_fired"] += int(r["predicted_label"] == "pristine")
            direction["screen_cleared"] += int(r["predicted_label"] == "falsified")
            if arm == "P1A":
                evtab[ev_state(i)] += 1
        a = acc(rows, order, thrs)
        census[setname][arm] = {
            "n_items": 300, "n_uncertain": n_unc,
            "decided_fraction": (300 - n_unc) / 300,
            "reasons": dict(reasons), "direction": dict(direction),
            "evidence_state_of_abstentions_P1A_only": dict(evtab) if arm == "P1A" else None,
        }

# ---- Task B: G2 L0 read
def native_call(r):
    return r["predicted_label"] == "falsified"  # True = says falsified
def screen_call(r, thrs):
    return r["fake_probability"] >= thr_for(r["arm"], thrs)

g2 = {"within_row_form_agreement": {}, "cross_arm_evidence_added": {},
      "cross_stage_checkpoint_changed": {}, "effective_votes": {}}
for setname, (rows_by_arm, thrs) in SETS.items():
    g2["within_row_form_agreement"][setname] = {}
    g2["effective_votes"][setname] = {}
    for arm, rows in sorted(rows_by_arm.items()):
        agree = sum(1 for i in order if native_call(rows[i]) == screen_call(rows[i], thrs))
        # phi correlation between the two forms' binary calls
        a = b = c_ = d = 0
        for i in order:
            x, y = native_call(rows[i]), screen_call(rows[i], thrs)
            a += x and y; b += x and not y; c_ += (not x) and y; d += (not x) and (not y)
        margins = (a + b, c_ + d, a + c_, b + d)
        if any(m == 0 or m == 300 for m in margins):
            phi, n_eff = None, None  # a form's call is constant: phi not defined
        else:
            den = math.sqrt((a + b) * (c_ + d) * (a + c_) * (b + d))
            phi = (a * d - b * c_) / den
            n_eff = round(2 / (1 + phi), 3)
        g2["within_row_form_agreement"][setname][arm] = {"agree": agree, "n": 300,
                                                         "rate": agree / 300}
        g2["effective_votes"][setname][arm] = {"phi": (round(phi, 4) if phi is not None else "not_defined_constant_call"),
                                               "n_eff_of_2": n_eff,
                                               "cells": {"both_fake": a, "choice_only": b,
                                                         "screen_only": c_, "both_pristine": d}}
    if "P0" in rows_by_arm and "P1A" in rows_by_arm:
        na = sum(1 for i in order if native_call(rows_by_arm["P0"][i]) == native_call(rows_by_arm["P1A"][i]))
        sc = sum(1 for i in order if screen_call(rows_by_arm["P0"][i], thrs) == screen_call(rows_by_arm["P1A"][i], thrs))
        g2["cross_arm_evidence_added"][setname] = {"native_form_P0_vs_P1A": {"agree": na, "n": 300, "rate": na / 300},
                                                   "screen_form_P0_vs_P1A": {"agree": sc, "n": 300, "rate": sc / 300}}
A, B = SETS["stageA"], SETS["stageB"]
for arm in ("P0", "P1A", "P2A", "P1B"):
    na = sum(1 for i in order if native_call(A[0][arm][i]) == native_call(B[0][arm][i]))
    sc = sum(1 for i in order if screen_call(A[0][arm][i], A[1]) == screen_call(B[0][arm][i], B[1]))
    g2["cross_stage_checkpoint_changed"][arm] = {"native_form_A_vs_B": {"agree": na, "n": 300, "rate": na / 300},
                                                 "screen_form_A_vs_B": {"agree": sc, "n": 300, "rate": sc / 300}}

out = {"sanity": sanity, "census": census, "g2": g2}
(OUT / "results.json").write_text(json.dumps(out, indent=1))
print(json.dumps({"sanity_scale_probe": sp}, indent=1))
for setname in census:
    for arm, c in census[setname].items():
        print(setname, arm, "unc", c["n_uncertain"], c["reasons"], c["direction"])
print(json.dumps(g2, indent=1))
