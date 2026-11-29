#!/usr/bin/env python3
"""Leg 2 repair bake-off (deep dream 5 survivor Y1, avenue 3a5630ac).

Scores every candidate repair of leg 2 named in L0_RESTATEMENT.md,
plus the fourth candidate dream 5 demoted into Y1, on one fixed
fixture set:

  test 1, the negative control: Stage A P0, known not collapsed.
         A sound repair must NOT fire on it (verdict pass).
  test 2, the two known collapses: Stage B P1A (pristine collapse)
         and the Amendment 15 scale probe P0. A sound repair MUST
         still fire on both (verdict fail).
  test 3, by-construction fixtures: the six protocol-pinned systems
         of the acquisition census (GPT-4V, MMD-Agent,
         DeceptionDecoded, REFORM, fine-tuned CLIP, LAMAR), whose
         lost-correct count is zero by construction because their
         single stated read is their only read. A sound repair
         must mark them DESIGN-PASS, never survival, never failure.

Candidates (definitions fixed before scoring; see BAKEOFF.md):
  R0 registered (reference): pass iff lost-correct < 1 percent of
     items (under 3 of 300), against the arm's own no-abstention
     read (the stored choice label alone).
  R1 comparator-relative: pass iff the arm's lost-correct share of
     items minus the comparator's lost-correct share is under
     1 point. Comparators as in L0: same-stage P0; Arm W P0;
     Stage A P0 for the scale probe.
  R2 gain-relative: pass iff the arm's lost-correct share of items
     does not exceed the selective gain its abstention bought, in
     points, where selective gain = decided accuracy minus
     no-abstention accuracy (both from stored reads). A zero or
     negative gain leaves no room: any loss fires.
  R3 design-abstention bar: pass iff lost-correct is at most the
     by-design expectation plus the registered 1 percent of items,
     where the by-design expectation = n_uncertain x no-abstention
     accuracy (the loss the arbitration produces if disagreement
     carries no signal).
  R4 baseline swap (dream 5's fourth candidate): lost-correct is
     read against the pair-only no-abstention baseline instead of
     the arm's own choice read: an item counts as lost when the
     baseline label is correct and the arm's audited read does
     not decide it correctly (uncertain or decided to another
     label). Bar as registered: under 1 percent of items.
     Baselines: same-stage P0 stored labels; Arm W P0 labels for
     Arm W; Stage A P0 labels for the scale probe. The
     uncertain-only variant is reported beside it.

Inputs: l0_results.json (aggregate reads, exact counts) for
R0 to R3; the stored prediction files for R4, recomputed with
the L0 script's own loading and verdict code.
All counts are exact counts from stored outputs; no intervals.
"""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
L0_DIR = HERE.parent.parent / "listb" / "l0_restatement"
V2 = Path.home() / "workspace/misinfo_run/v2_probe"

L0 = json.loads((L0_DIR / "l0_results.json").read_text())
READS = L0["reads"]
N = L0["n_items"]
BAR = 0.01 * N  # under 3 of 300; R0/R4 pass means strictly under

ARMS = [
    ("stageA", "P0", "Stage A P0 (control)"),
    ("stageA", "P1A", "Stage A P1A"),
    ("stageA", "P2A", "Stage A P2A"),
    ("stageA", "P1B", "Stage A P1B"),
    ("stageB", "P0", "Stage B P0"),
    ("stageB", "P1A", "Stage B P1A (collapse)"),
    ("stageB", "P2A", "Stage B P2A"),
    ("stageB", "P1B", "Stage B P1B"),
    ("armW_fitted", "P0", "Arm W P0, fitted"),
    ("armW_fitted", "P1A", "Arm W P1A, fitted"),
    ("armW_plain", "P0", "Arm W P0, plain"),
    ("armW_plain", "P1A", "Arm W P1A, plain"),
    ("scale_probe", "P0", "Scale probe P0 (collapse)"),
]
COMPARATOR = {
    "stageA": ("stageA", "P0"),
    "stageB": ("stageB", "P0"),
    "armW_fitted": ("armW_fitted", "P0"),
    "armW_plain": ("armW_plain", "P0"),
    "scale_probe": ("stageA", "P0"),
}


def read_of(key):
    stage, arm = key
    return READS[stage][arm]


def decided_acc(r):
    decided = r["n"] - r["n_uncertain"]
    if decided == 0:
        return None
    return (r["acc_headline"] * r["n"]) / decided


def r0(r, comp):
    return ("pass" if r["lost_correct"] < BAR else "fail",
            {"lost": r["lost_correct"], "bar": BAR})


def r1(r, comp):
    diff = r["lost_correct_pct"] - comp["lost_correct_pct"]
    return ("pass" if diff < 1.0 else "fail",
            {"diff_points": round(diff, 2),
             "comp_lost_pct": round(comp["lost_correct_pct"], 2)})


def r2(r, comp):
    da = decided_acc(r)
    gain = 0.0 if da is None else (da - r["acc_incl_uncertain"]) * 100
    return ("pass" if r["lost_correct_pct"] <= max(gain, 0.0) else "fail",
            {"gain_points": round(gain, 2),
             "lost_pct": round(r["lost_correct_pct"], 2)})


def r3(r, comp):
    expected = r["n_uncertain"] * r["acc_incl_uncertain"]
    bar = expected + BAR
    return ("pass" if r["lost_correct"] <= bar else "fail",
            {"expected_by_design": round(expected, 2),
             "bar": round(bar, 2), "lost": r["lost_correct"]})


REPAIRS = {"R0": r0, "R1": r1, "R2": r2, "R3": r3}

spec = importlib.util.spec_from_file_location(
    "l0_restatement", L0_DIR / "l0_restatement.py")
l0mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(l0mod)


def r4_all():
    order = [json.loads(l)["id"] for l in open(V2 / "probe_items.jsonl")]
    A = l0mod.load("preds_stageA_300.jsonl")
    B = l0mod.load("preds_stageB_300.jsonl")
    W = l0mod.load("preds_wiki_300.jsonl")
    S = l0mod.load("preds_scale_probe_300.jsonl", base=V2 / "uplift")
    items = [i for i in order if i in A["P0"] and i in B["P0"]
             and i in W["P0"] and i in S["P0"]]
    assert len(items) == 300

    def lost_vs_baseline(arm_rows, base_rows, thrs):
        full = unc_only = 0
        for i in items:
            gold = arm_rows[i]["gold"]
            if base_rows[i]["predicted_label"] != gold:
                continue
            lab, unc = l0mod.verdict(arm_rows[i], thrs)
            if unc:
                full += 1
                unc_only += 1
            elif lab != gold:
                full += 1
        return full, unc_only

    out = {}
    for a in ("P0", "P1A", "P2A", "P1B"):
        out[("stageA", a)] = lost_vs_baseline(A[a], A["P0"], l0mod.THR_A)
        out[("stageB", a)] = lost_vs_baseline(B[a], B["P0"], l0mod.THR_B)
    for view, thrs in (("armW_fitted", l0mod.THR_W),
                       ("armW_plain", l0mod.THR_A)):
        for a in ("P0", "P1A"):
            out[(view, a)] = lost_vs_baseline(W[a], W["P0"], thrs)
    out[("scale_probe", "P0")] = lost_vs_baseline(
        S["P0"], A["P0"], l0mod.THR_A)
    return out


FIXTURES = [
    "GPT-4V, standard prompting",
    "MMD-Agent",
    "DeceptionDecoded",
    "REFORM",
    "Fine-tuned CLIP",
    "LAMAR",
]


def fixture_verdicts():
    """A protocol-pinned system: one read, no abstention, so
    n_uncertain = 0 and lost-correct = 0 by construction, under
    every candidate's arithmetic (its comparator and its baseline
    are its own read). Each repair's rule is applied as written;
    a 'pass' from the rule is a survival mark, which the fixture
    test forbids: the required mark is design-pass."""
    fx = {"n": N, "n_uncertain": 0, "decided_fraction": 1.0,
          "acc_headline": 0.0, "acc_incl_uncertain": 0.0,
          "lost_correct": 0, "lost_correct_pct": 0.0}
    out = {}
    for name, fn in REPAIRS.items():
        v, _ = fn(fx, fx)
        out[name] = "survival" if v == "pass" else v
    out["R4"] = "survival"  # baseline is its own read; loss 0, under bar
    return out


def main():
    r4 = r4_all()
    scores = {}
    for stage, arm, label in ARMS:
        r = read_of((stage, arm))
        comp = read_of(COMPARATOR[stage])
        row = {"label": label}
        for name, fn in REPAIRS.items():
            v, detail = fn(r, comp)
            row[name] = {"verdict": v, **detail}
        full, unc_only = r4[(stage, arm)]
        row["R4"] = {"verdict": "pass" if full < BAR else "fail",
                     "lost_vs_baseline": full,
                     "lost_vs_baseline_uncertain_only": unc_only,
                     "bar": BAR}
        scores["{}:{}".format(stage, arm)] = row

    fx = fixture_verdicts()

    def bakeoff(name):
        t1 = scores["stageA:P0"][name]["verdict"] == "pass"
        t2 = (scores["stageB:P1A"][name]["verdict"] == "fail"
              and scores["scale_probe:P0"][name]["verdict"] == "fail")
        t3 = fx[name] == "design-pass"
        return {"control_pass": t1, "catches_both_collapses": t2,
                "fixtures_design_pass": t3,
                "bakeoff": "pass" if (t1 and t2 and t3) else "fail"}

    verdicts = {name: bakeoff(name)
                for name in ("R0", "R1", "R2", "R3", "R4")}

    out = {"n_items": N, "scores": scores,
           "fixtures": {f: fx for f in FIXTURES},
           "bakeoff_verdicts": verdicts}
    (HERE / "bakeoff_results.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
