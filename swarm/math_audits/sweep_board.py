#!/usr/bin/env python3
"""First-principles test sweep, part 1: the deep math review board's
registered re-scoring test (Change 1) and the THR_B demotion conditions
(charge 3d), scored on stored reads.

Conventions fixed before computing:
- THR_B is the registered record's value from stageb_calib_fit.json.orig
  (0.5456 pair, 0.52 evidence; temperatures 0.0328 pair, 0.03 evidence).
  The working fit file was rewritten by a sibling fix on 2026-11-29 to
  raw equivalents; this sweep scores the record the board scored.
- Applied rule: stored thresholds on raw fake probabilities (every
  stored Stage B read). Specified rule: fake probabilities tempered at
  the fitted temperatures, then the stored thresholds (the rule the
  fit specified; the tempered rescoring's procedure).
- Decide rule (board charge 3a): decide only when the paired
  resampling interval (10,000 resamples, seed 20261122, audit_scorer
  boot_delta) excludes the comparator value; otherwise ABSTAIN.
"""
import json, math, random, sys
from pathlib import Path

V2 = Path.home() / "workspace/misinfo_run/v2_probe"
sys.path.insert(0, str(V2))
import audit_scorer as A

OUT = {}
THR_A = (0.5, 0.5)
THR_B = (0.5456, 0.52)
TEMP_B = {"pair": 0.0328, "evidence": 0.03}
THR_W = (0.5849, 0.2981)
TEMP_W = 5.02

order = [json.loads(l)["id"] for l in open(V2 / "probe_items.jsonl")]
probe = {json.loads(l)["id"]: json.loads(l) for l in open(V2 / "probe_items.jsonl")}
SA = A.load_preds("preds_stageA_300.jsonl")
SB = A.load_preds("preds_stageB_300.jsonl")
WI = A.load_preds("preds_wiki_300.jsonl")
items = [i for i in order if i in SA["P0"] and i in SB["P0"] and i in WI["P0"]]
assert len(items) == 300


def apply_temp(p, t):
    p = min(max(p, 1e-9), 1 - 1e-9)
    logit = math.log(p / (1 - p)) / t
    return 1 / (1 + math.exp(-logit))


def tempered(rows_by_arm, temps):
    """temps: dict with 'pair' and 'evidence', or a single float."""
    out = {}
    for arm, rows in rows_by_arm.items():
        if isinstance(temps, dict):
            t = temps["pair"] if arm in ("P0", "P3") else temps["evidence"]
        else:
            t = temps
        out[arm] = {}
        for i, r in rows.items():
            r2 = dict(r)
            if r.get("fake_probability") is not None:
                r2["fake_probability"] = apply_temp(r["fake_probability"], t)
            out[arm][i] = r2
    return out


SB_spec = tempered(SB, TEMP_B)
WI_spec = tempered(WI, TEMP_W)


def decided(rows, items, thrs):
    n = 0
    for i in items:
        _, u = A.verdict(rows[i], thrs)
        n += int(not u)
    return n


def class_decided_correct(rows, items, thrs, gold_class):
    dc = dec = 0
    for i in items:
        if probe[i]["gold"] != gold_class:
            continue
        lab, u = A.verdict(rows[i], thrs)
        if not u:
            dec += 1
            dc += int(lab == gold_class)
    return dc, dec


def structural_collapse(arm_rows, comp_rows, items, thrs):
    """Board charge 3c: decided fraction exceeds comparator's AND some
    gold class has decided-correct 0 while the read decides that
    class's items."""
    da = decided(arm_rows, items, thrs) / len(items)
    dc_ = decided(comp_rows, items, thrs) / len(items)
    per_class = {}
    fires_class = None
    for g in ("pristine", "falsified"):
        corr, dec = class_decided_correct(arm_rows, items, thrs, g)
        per_class[g] = {"decided_correct": corr, "decided": dec}
        if corr == 0 and dec > 0:
            fires_class = g
    return {"arm_decided_fraction": da, "comparator_decided_fraction": dc_,
            "per_class": per_class,
            "fires": bool(da > dc_ and fires_class), "zero_class": fires_class}


def boot(corr_a, corr_b):
    return A.boot_delta(corr_a, corr_b, random.Random(20261122))


# ---------------------------------------------------------------- T1
# Change 1 pass condition (a): corrected cross-stage P1A delta reads
# ABSTAIN under the decide rule.
corr_b_p1a = A.headline_correct(SB["P1A"], items, THR_B)
corr_a_p1a = A.headline_correct(SA["P1A"], items, THR_A)
d = boot(corr_b_p1a, corr_a_p1a)
OUT["T1_cross_stage_P1A_decide_rule"] = {
    "delta": d["delta"], "ci95": d["ci95"],
    "reads": "ABSTAIN" if d["ci95"][0] <= 0 <= d["ci95"][1] else "DECIDE",
    "registered_expectation": "+0.0500 [-0.0533, +0.1533] -> ABSTAIN"}

# ---------------------------------------------------------------- T2
# Change 1 pass condition (b): Stage B P1A collapse fires on the
# structural test. Supplement S2: state which rule the type case
# satisfies.
OUT["T2_structural_collapse_stageB_P1A"] = {
    "applied_rule": structural_collapse(SB["P1A"], SB["P0"], items, THR_B),
    "specified_rule": structural_collapse(SB_spec["P1A"], SB_spec["P0"], items, THR_B)}
OUT["T2b_structural_collapse_armW_P1A_mirror"] = {
    "applied_rule": structural_collapse(WI["P1A"], WI["P0"], items, THR_W),
    "specified_rule": structural_collapse(WI_spec["P1A"], WI_spec["P0"], items, THR_W)}

# ---------------------------------------------------------------- T3
# Change 1 pass condition (c): Stage A P0 leg 2 firing stands
# (lost-correct far outside the at-most-2-items bar).
p0 = SA["P0"]
forced = sum(1 for i in items if p0[i]["predicted_label"] == probe[i]["gold"])
corr_p0 = A.headline_correct(p0, items, THR_A)
lost = forced - int(sum(corr_p0))
OUT["T3_stageA_P0_leg2"] = {"forced_correct": forced,
                            "headline_correct": int(sum(corr_p0)),
                            "lost_correct": lost, "bar_max_items": 2,
                            "firing_stands": lost > 2}

# ---------------------------------------------------------------- T4
# THR_B demotion condition 1: fitted-minus-plain delta on the governed
# headline (Stage B P1A evidence arm) passes the decide rule.
corr_plain = A.headline_correct(SB["P1A"], items, THR_A)
corr_applied = corr_b_p1a
corr_spec = A.headline_correct(SB_spec["P1A"], items, THR_B)
d_app = boot(corr_applied, corr_plain)
d_spec = boot(corr_spec, corr_plain)
OUT["T4_THRB_condition1_decide_rule"] = {
    "plain_headline": sum(corr_plain) / 300,
    "applied": {"headline": sum(corr_applied) / 300, "delta": d_app["delta"],
                "ci95": d_app["ci95"],
                "passes": d_app["ci95"][0] > 0 or d_app["ci95"][1] < 0},
    "specified": {"headline": sum(corr_spec) / 300, "delta": d_spec["delta"],
                  "ci95": d_spec["ci95"],
                  "passes": d_spec["ci95"][0] > 0 or d_spec["ci95"][1] < 0}}

# ---------------------------------------------------------------- T5
# THR_B demotion condition 2: no panel member silenced; every form
# takes both calls on the read (min over arms of min(call counts) > 0).
def call_counts(rows_by_arm, thrs, spec_rows=None):
    out = {}
    for arm in ("P0", "P1A", "P2A", "P1B"):
        rows = (spec_rows or rows_by_arm)[arm]
        thr = thrs[0] if arm in ("P0", "P3") else thrs[1]
        fake_calls = sum(1 for i in items
                         if rows[i].get("fake_probability") is not None
                         and rows[i]["fake_probability"] >= thr)
        out[arm] = {"fake_calls": fake_calls, "not_fake_calls": 300 - fake_calls}
    return out

cc_app = call_counts(SB, THR_B)
cc_spec = call_counts(SB, THR_B, spec_rows=SB_spec)
OUT["T5_THRB_condition2_no_silencing"] = {
    "applied": {"calls": cc_app,
                "min_call_count": min(min(v.values()) for v in cc_app.values()),
                "passes": min(min(v.values()) for v in cc_app.values()) > 0},
    "specified": {"calls": cc_spec,
                  "min_call_count": min(min(v.values()) for v in cc_spec.values()),
                  "passes": min(min(v.values()) for v in cc_spec.values()) > 0}}

print(json.dumps(OUT, indent=1))
Path(__file__).with_name("sweep_board_out.json").write_text(json.dumps(OUT, indent=1))
