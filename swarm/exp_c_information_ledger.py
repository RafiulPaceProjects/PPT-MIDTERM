#!/usr/bin/env python3
"""Experiment C: the information ledger, 2026-11-29.

From stored reads only, counts correct labels entering and
leaving each stage of the probe pipeline (judging, the verdict
rule that combines choice and screen, the EvidenceGate's
delivered set, and the fitting stage read as applied against as
specified), and locates the largest single-stage loss.

Verdict definition re-implemented from the study's own scorer
(math audit 1, recompute_scoring.py): a row is uncertain when
its choice label and its screen call (fake_probability at or
over the form's threshold) disagree; headline-correct counts
decided rows whose label is the gold; forced-correct counts the
choice label against gold with uncertain ignored (the
no-abstention read).
The specified form of the fitted Stage B and Arm W rules
tempers the stored fake probability with the fit file's
temperature and then applies the fit file's threshold (the
tempered rescoring's own procedure). A first version of this
script used the rescoring's raw-space equivalent thresholds
(Stage B 0.5015 / 0.5006) instead and disagreed with the
rescoring on Stage B P1A by 21 items: every differing item
carries the stored value 0.5006 exactly, which is below the
exact raw equivalent 0.50060032 but tempers to 0.51999, at or
over the fitted 0.52. On rounded stored values the raw-space
equivalent is not equivalent; the tempering form is the
specified rule, and the boundary mass is reported in the
output as its own count.
The gated reads are math audit 1's stored recompute
(recompute_out.json, gated_selective_risk), themselves computed
from the stored assembled probe file.
"""
import json
import math
from collections import defaultdict
from pathlib import Path

ROOT = Path.home() / "workspace/misinfo_run"
V2 = ROOT / "v2_probe"
THR_A = (0.5, 0.5)
THR_B = (0.5456, 0.52)
THR_W = (0.5849, 0.2981)
FIT_B = json.load(open(V2 / "stageb_calib_fit.json"))
FIT_W = json.load(open(V2 / "wiki_calib_fit.json"))


def apply_temp(p, t):
    p = min(max(p, 1e-9), 1 - 1e-9)
    return 1 / (1 + math.exp(-math.log(p / (1 - p)) / t))


def verdict_tempered(row, fit):
    lab = row["predicted_label"]
    fake = row.get("fake_probability")
    unc = False
    if fake is not None:
        form = "pair_only" if row.get("arm") in ("P0", "P3") else "evidence"
        f = apply_temp(fake, fit["temperature"][form])
        unc = (lab == "falsified") != (f >= fit["threshold"][form])
    return lab, unc


def counts_tempered(rows, items, fit):
    forced = head = unc = 0
    for i in items:
        lab, u = verdict_tempered(rows[i], fit)
        forced += int(lab == rows[i]["gold"])
        head += int(lab == rows[i]["gold"] and not u)
        unc += int(u)
    return {"n": len(items), "forced_correct": forced,
            "headline_correct": head, "n_uncertain": unc,
            "verdict_stage_loss": forced - head}


def load(p):
    return [json.loads(l) for l in open(p) if l.strip()]


def by_arm(p):
    d = defaultdict(dict)
    for r in load(p):
        if r.get("arm") != "TIER1":
            d[r["arm"]][r["id"]] = r
    return d


def verdict(row, thrs):
    lab = row["predicted_label"]
    fake = row.get("fake_probability")
    unc = False
    if fake is not None:
        thr = thrs[0] if row.get("arm") in ("P0", "P3") else thrs[1]
        unc = (lab == "falsified") != (fake >= thr)
    return lab, unc


def counts(rows, items, thrs):
    forced = head = unc = 0
    for i in items:
        lab, u = verdict(rows[i], thrs)
        forced += int(lab == rows[i]["gold"])
        head += int(lab == rows[i]["gold"] and not u)
        unc += int(u)
    return {"n": len(items), "forced_correct": forced,
            "headline_correct": head, "n_uncertain": unc,
            "verdict_stage_loss": forced - head}


def main():
    order = [json.loads(l)["id"] for l in open(V2 / "probe_items.jsonl")]
    A = by_arm(V2 / "preds_stageA_300.jsonl")
    B = by_arm(V2 / "preds_stageB_300.jsonl")
    W = by_arm(V2 / "preds_wiki_300.jsonl")
    items = [i for i in order if i in A["P0"] and i in B["P0"]]
    sp_rows = [r for r in load(V2 / "uplift/preds_scale_probe_300.jsonl")
               if r.get("status") == "ok" and r.get("arm") == "P0"]
    SP = {r["id"]: r for r in sp_rows}
    sp_items = [i for i in order if i in SP]

    chains = {}
    chains["stageA_P0_plain"] = counts(A["P0"], items, THR_A)
    chains["scale_probe_P0_plain"] = counts(SP, sp_items, THR_A)
    chains["stageB_P0_applied"] = counts(B["P0"], items, THR_B)
    chains["stageB_P1A_applied"] = counts(B["P1A"], items, THR_B)
    chains["stageB_P1A_specified"] = counts_tempered(B["P1A"], items, FIT_B)
    chains["stageB_P0_specified"] = counts_tempered(B["P0"], items, FIT_B)
    w_items = [i for i in order if i in W["P1A"]]
    chains["armW_P1A_applied"] = counts(W["P1A"], w_items, THR_W)
    chains["armW_P1A_specified"] = counts_tempered(W["P1A"], w_items, FIT_W)

    # boundary mass: items whose stored fake probability equals
    # the rounded raw equivalent of the fitted evidence rule
    boundary = [i for i in items
                if B["P1A"][i].get("fake_probability") == 0.5006]

    gated = json.load(open(ROOT / "math_audits/recompute_out.json"))[
        "gated_selective_risk"]
    gate = {}
    for stage, key in (("stageA", "stageA"), ("stageB", "stageB")):
        g = gated[key]
        delivered_correct = g["n_decided"] - g["n_wrong"]
        entering = (chains["stageA_P0_plain"]["forced_correct"]
                    if stage == "stageA"
                    else chains["stageB_P0_applied"]["forced_correct"])
        gate[stage] = {"n_decided": g["n_decided"],
                       "delivered_correct": delivered_correct,
                       "entering_forced_correct": entering,
                       "gate_stage_loss": entering - delivered_correct,
                       "selective_risk": g["selective_risk"]}

    fitting = {
        "stageB_P1A": {
            "apparent_loss_applied":
                chains["stageB_P1A_applied"]["verdict_stage_loss"],
            "loss_specified":
                chains["stageB_P1A_specified"]["verdict_stage_loss"],
            "concealed_by_applied_rule":
                chains["stageB_P1A_specified"]["verdict_stage_loss"]
                - chains["stageB_P1A_applied"]["verdict_stage_loss"],
            "phantom_headline_correct":
                chains["stageB_P1A_applied"]["headline_correct"]
                - chains["stageB_P1A_specified"]["headline_correct"]},
        "armW_P1A": {
            "apparent_loss_applied":
                chains["armW_P1A_applied"]["verdict_stage_loss"],
            "loss_specified":
                chains["armW_P1A_specified"]["verdict_stage_loss"],
            "concealed_by_applied_rule":
                chains["armW_P1A_specified"]["verdict_stage_loss"]
                - chains["armW_P1A_applied"]["verdict_stage_loss"],
            "phantom_headline_correct":
                chains["armW_P1A_applied"]["headline_correct"]
                - chains["armW_P1A_specified"]["headline_correct"]},
    }

    stage_losses = {
        "verdict stage, scale probe P0 (plain)":
            chains["scale_probe_P0_plain"]["verdict_stage_loss"],
        "verdict stage, Stage B P1A (specified rule)":
            chains["stageB_P1A_specified"]["verdict_stage_loss"],
        "verdict stage, Arm W P1A (specified rule)":
            chains["armW_P1A_specified"]["verdict_stage_loss"],
        "gate stage, Stage A P0":
            gate["stageA"]["gate_stage_loss"],
        "gate stage, Stage B P0":
            gate["stageB"]["gate_stage_loss"],
        "verdict stage, Stage A P0 (plain)":
            chains["stageA_P0_plain"]["verdict_stage_loss"],
        "verdict stage, Stage B P0 (specified rule)":
            chains["stageB_P0_specified"]["verdict_stage_loss"],
    }
    ranked = sorted(stage_losses.items(), key=lambda kv: -kv[1])
    out = {"chains": chains, "gate": gate, "fitting": fitting,
           "stage_losses_ranked": ranked,
           "largest_single_stage_loss": ranked[0],
           "unique_maximum": ranked[0][1] > ranked[1][1],
           "boundary_mass_stageB_P1A": {
               "n_items_at_stored_0.5006": len(boundary),
               "note": "these items read differently under the "
                       "raw-equivalent threshold and under the "
                       "specified tempering rule; the tempering "
                       "read governs and is what the chains above "
                       "use"}}
    print(json.dumps(out, indent=1))
    with open("exp_c_information_ledger_out.json", "w") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
