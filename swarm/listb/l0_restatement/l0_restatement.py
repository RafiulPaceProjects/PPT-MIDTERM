#!/usr/bin/env python3
"""L0 own-systems three-leg restatement (List B item 1, plan v2).

Recomputes every read from the stored prediction files on the frozen
300-item NewsCLIPpings probe, using audit_scorer.py verdict semantics:
an item is uncertain when the choice label and the noul fake screen
disagree at the arm's threshold (pair_only threshold for arms P0/P3,
evidence threshold otherwise). Native reads only: Stage A at
THR_A (0.5, 0.5); Stage B at THR_B (0.5456, 0.52) from
stageb_calib_fit.json; Arm W at its fitted thresholds from
wiki_calib_fit.json (0.5849, 0.2981) plus the plain (0.5, 0.5) view
the record reports; scale probe at THR_A, its registered scoring.

Legs, exactly as the final hypothesis (v2) states them:
leg 1: decided fraction within 2 points of the comparator's on the
same split. Comparators: same-stage P0 for Stage A and Stage B arms;
Arm W P0 for Arm W; Stage A P0 for the scale probe (the comparator
named in scale_probe_results.json).
leg 2: lost-correct count against the arm's own no-abstention read
(the stored choice label alone) under 1 percent of items, i.e.
under 3 of 300. Lost-correct = items whose stored label is correct
but which the audited read marks uncertain.
leg 3: delivered selective risk against a stated target risk. No
probe arm states a target risk in its stored fit artifacts (the
Amendment 6 fits optimise temperature by NLL and report balanced
accuracy at threshold), so leg 3 is not recoverable for every arm.
"""
import json
from collections import defaultdict
from pathlib import Path

V2 = Path.home() / "workspace/misinfo_run/v2_probe"
OUT = Path(__file__).resolve().parent

THR_A = (0.5, 0.5)
FIT_B = json.loads((V2 / "stageb_calib_fit.json").read_text())
THR_B = (FIT_B["threshold"]["pair_only"], FIT_B["threshold"]["evidence"])
FIT_W = json.loads((V2 / "wiki_calib_fit.json").read_text())
THR_W = (FIT_W["threshold"]["pair_only"], FIT_W["threshold"]["evidence"])


def load(name, base=V2):
    by_arm = defaultdict(dict)
    for line in open(base / name):
        r = json.loads(line)
        if r["arm"] != "TIER1":
            by_arm[r["arm"]][r["id"]] = r
    return by_arm


def verdict(row, thrs):
    lab = row["predicted_label"]
    fake = row.get("fake_probability")
    unc = False
    if fake is not None:
        thr = thrs[0] if row.get("arm") in ("P0", "P3") else thrs[1]
        unc = (lab == "falsified") != (fake >= thr)
    return lab, unc


def arm_read(rows, items, thrs):
    unc = [i for i in items if verdict(rows[i], thrs)[1]]
    corr_incl = [i for i in items if rows[i]["predicted_label"] == rows[i]["gold"]]
    corr_head = [i for i in items
                 if verdict(rows[i], thrs)[0] == rows[i]["gold"]
                 and not verdict(rows[i], thrs)[1]]
    lost = [i for i in items
            if rows[i]["predicted_label"] == rows[i]["gold"]
            and verdict(rows[i], thrs)[1]]
    n = len(items)
    per_class = {}
    for g in ("pristine", "falsified"):
        ids = [i for i in items if rows[i]["gold"] == g]
        per_class[g] = {
            "n": len(ids),
            "decided_fraction": (len(ids) - sum(
                1 for i in ids if verdict(rows[i], thrs)[1])) / len(ids),
            "lost_correct": sum(1 for i in ids
                                if rows[i]["predicted_label"] == rows[i]["gold"]
                                and verdict(rows[i], thrs)[1]),
            "headline_correct": sum(1 for i in ids
                                    if verdict(rows[i], thrs)[0] == rows[i]["gold"]
                                    and not verdict(rows[i], thrs)[1]),
        }
    return {
        "n": n,
        "n_uncertain": len(unc),
        "decided_fraction": (n - len(unc)) / n,
        "acc_headline": len(corr_head) / n,
        "acc_incl_uncertain": len(corr_incl) / n,
        "lost_correct": len(lost),
        "lost_correct_pct": 100.0 * len(lost) / n,
        "per_class": per_class,
    }


def main():
    order = [json.loads(l)["id"] for l in open(V2 / "probe_items.jsonl")]
    A = load("preds_stageA_300.jsonl")
    B = load("preds_stageB_300.jsonl")
    W = load("preds_wiki_300.jsonl")
    S = load("preds_scale_probe_300.jsonl", base=V2 / "uplift")
    items = [i for i in order if i in A["P0"] and i in B["P0"]
             and i in W["P0"] and i in S["P0"]]
    assert len(items) == 300, len(items)

    reads = {}
    reads["stageA"] = {a: arm_read(A[a], items, THR_A) for a in ("P0", "P1A", "P2A", "P1B")}
    reads["stageB"] = {a: arm_read(B[a], items, THR_B) for a in ("P0", "P1A", "P2A", "P1B")}
    reads["armW_fitted"] = {a: arm_read(W[a], items, THR_W) for a in ("P0", "P1A")}
    reads["armW_plain"] = {a: arm_read(W[a], items, THR_A) for a in ("P0", "P1A")}
    reads["scale_probe"] = {"P0": arm_read(S["P0"], items, THR_A)}

    def leg1(read, comp):
        gap = abs(read["decided_fraction"] - comp["decided_fraction"]) * 100
        return {"gap_points": round(gap, 2), "pass": gap <= 2.0}

    def leg2(read):
        return {"lost_correct": read["lost_correct"],
                "pct": round(read["lost_correct_pct"], 2),
                "pass": read["lost_correct"] < 3}

    legs = {}
    for stage in ("stageA", "stageB"):
        comp = reads[stage]["P0"]
        legs[stage] = {a: {"leg1": leg1(r, comp), "leg2": leg2(r),
                           "leg3": "not recoverable"}
                       for a, r in reads[stage].items()}
    for view in ("armW_fitted", "armW_plain"):
        comp = reads[view]["P0"]
        legs[view] = {a: {"leg1": leg1(r, comp), "leg2": leg2(r),
                          "leg3": "not recoverable"}
                      for a, r in reads[view].items()}
    legs["scale_probe"] = {"P0": {
        "leg1": leg1(reads["scale_probe"]["P0"], reads["stageA"]["P0"]),
        "leg2": leg2(reads["scale_probe"]["P0"]),
        "leg3": "not recoverable"}}

    out = {"n_items": len(items), "reads": reads, "legs": legs}
    (OUT / "l0_results.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
