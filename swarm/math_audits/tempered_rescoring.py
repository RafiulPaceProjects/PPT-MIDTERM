#!/usr/bin/env python3
"""Tempered-application rescoring (math audit 2, test 1; finding e1332992).

The Amendment 6B.2 fits chose thresholds over temperature-scaled
scores (fit_calib.py: candidates are apply_temp(p, T) values).
Every scorer in the record applies the stored thresholds to the
RAW fake probabilities instead. This script rescores the fitted
arms under the rule the fit actually specified: apply the arm's
fitted temperature to the fake probability first, then apply
its fitted threshold. Verdict semantics are audit_scorer.py's /
l0_restatement.py's, unchanged. Recorded rows are recomputed
first (raw application) and asserted against L0_RESTATEMENT.md
before any restated row is produced.
"""
import json
import math
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from strict_check import preflight

V2 = Path.home() / "workspace/misinfo_run/v2_probe"
OUT = Path(__file__).resolve().parent

# Fail-closed preflight (2026-11-29, revision plan M4, R09): with
# --strict, any missing required input exits 2 with a JSON
# unavailable line before anything is loaded. No-op otherwise.
preflight("tempered_rescoring.py", [
    V2 / "stageb_calib_fit.json",
    V2 / "wiki_calib_fit.json",
    V2 / "probe_items.jsonl",
    V2 / "preds_stageA_300.jsonl",
    V2 / "preds_stageB_300.jsonl",
    V2 / "preds_wiki_300.jsonl",
    V2 / "uplift/preds_scale_probe_300.jsonl",
    V2 / "uplift/stageb_tune_items.jsonl",
    V2 / "uplift/preds_stageb_tune.jsonl",
])

FIT_B = json.loads((V2 / "stageb_calib_fit.json").read_text())
FIT_W = json.loads((V2 / "wiki_calib_fit.json").read_text())


def apply_temp(p, t):
    p = min(max(p, 1e-9), 1 - 1e-9)
    logit = math.log(p / (1 - p)) / t
    return 1 / (1 + math.exp(-logit))


def load(name, base=V2):
    by_arm = defaultdict(dict)
    for line in open(base / name):
        r = json.loads(line)
        if r["arm"] != "TIER1":
            by_arm[r["arm"]][r["id"]] = r
    return by_arm


def make_verdict(fit, temper):
    """fit: a calib fit dict or None for plain 0.5. temper: apply the
    fitted temperature before thresholding (the specified rule) or
    not (the recorded rule)."""
    if fit is None:
        thr = {"pair_only": 0.5, "evidence": 0.5}
        temp = {"pair_only": 1.0, "evidence": 1.0}
    else:
        thr = fit["threshold"]
        temp = fit["temperature"] if temper else {"pair_only": 1.0, "evidence": 1.0}

    def verdict(row):
        lab = row["predicted_label"]
        fake = row.get("fake_probability")
        unc = False
        if fake is not None:
            form = "pair_only" if row.get("arm") in ("P0", "P3") else "evidence"
            f = apply_temp(fake, temp[form]) if temper else fake
            unc = (lab == "falsified") != (f >= thr[form])
        return lab, unc

    return verdict


def arm_read(rows, items, verdict):
    unc = [i for i in items if verdict(rows[i])[1]]
    corr_incl = [i for i in items if rows[i]["predicted_label"] == rows[i]["gold"]]
    corr_head = [i for i in items
                 if verdict(rows[i])[0] == rows[i]["gold"] and not verdict(rows[i])[1]]
    lost = [i for i in items
            if rows[i]["predicted_label"] == rows[i]["gold"] and verdict(rows[i])[1]]
    n = len(items)
    per_class = {}
    for g in ("pristine", "falsified"):
        ids = [i for i in items if rows[i]["gold"] == g]
        per_class[g] = {
            "n": len(ids),
            "n_uncertain": sum(1 for i in ids if verdict(rows[i])[1]),
            "lost_correct": sum(1 for i in ids
                                if rows[i]["predicted_label"] == rows[i]["gold"]
                                and verdict(rows[i])[1]),
            "headline_correct": sum(1 for i in ids
                                    if verdict(rows[i])[0] == rows[i]["gold"]
                                    and not verdict(rows[i])[1]),
        }
    screen_fake = sum(1 for i in items
                      if rows[i].get("fake_probability") is not None
                      and verdict(rows[i])[1] is not None
                      and screen_calls_fake(rows[i], verdict))
    return {
        "n": n,
        "n_uncertain": len(unc),
        "decided_fraction": (n - len(unc)) / n,
        "acc_headline": len(corr_head) / n,
        "acc_incl_uncertain": len(corr_incl) / n,
        "lost_correct": len(lost),
        "per_class": per_class,
    }


def screen_calls_fake(row, verdict):
    # recover the screen call from the verdict internals is not
    # possible; this helper is replaced below by direct computation.
    return False


def screen_count(rows, items, fit, temper, arm):
    if fit is None:
        thr, temp = 0.5, 1.0
    else:
        form = "pair_only" if arm in ("P0", "P3") else "evidence"
        thr = fit["threshold"][form]
        temp = fit["temperature"][form] if temper else 1.0
    c = 0
    for i in items:
        f = rows[i].get("fake_probability")
        if f is None:
            continue
        if temper:
            f = apply_temp(f, temp)
        c += int(f >= thr)
    return c


def zone(gap):
    if gap <= 2.00:
        return "A (survives leg 1)"
    if gap <= 12.00:
        return "B (ordinary separation)"
    if gap < 15.67:
        return "C (indeterminate)"
    return "D (collapse)"


def leg1(read, comp):
    return round(abs(read["decided_fraction"] - comp["decided_fraction"]) * 100, 2)


def bakeoff_cells(rows, items, verdict, base_rows):
    """R0 to R4 for one arm, L0/bakeoff definitions."""
    read = arm_read(rows, items, verdict)
    n = len(items)
    lost = read["lost_correct"]
    decided = n - read["n_uncertain"]
    acc_decided = (read["acc_headline"] * n / decided) if decided else 0.0
    gain_pts = (acc_decided - read["acc_incl_uncertain"]) * 100
    r3_bar = read["n_uncertain"] * read["acc_incl_uncertain"] + 0.01 * n
    r4 = r4u = 0
    for i in items:
        if base_rows[i]["predicted_label"] != base_rows[i]["gold"]:
            continue
        lab, u = verdict(rows[i])
        if u:
            r4u += 1
        if u or lab != rows[i]["gold"]:
            r4 += 1
    return {
        "R0_lost": lost, "R0_pass": lost < 3,
        "R2_gain_points": round(gain_pts, 2),
        "R2_pass": (lost / n * 100) <= gain_pts,
        "R3_lost": lost, "R3_bar": round(r3_bar, 2), "R3_pass": lost <= r3_bar,
        "R4_lost": r4, "R4_pass": r4 < 3, "R4_uncertain_only": r4u,
    }


def main():
    order = [json.loads(l)["id"] for l in open(V2 / "probe_items.jsonl")]
    A = load("preds_stageA_300.jsonl")
    B = load("preds_stageB_300.jsonl")
    W = load("preds_wiki_300.jsonl")
    S = load("preds_scale_probe_300.jsonl", base=V2 / "uplift")
    items = [i for i in order if i in A["P0"] and i in B["P0"]
             and i in W["P0"] and i in S["P0"]]
    assert len(items) == 300

    out = {}

    # ---- control: reproduce the recorded (raw) rows, assert vs L0
    rec = {
        "stageB": {a: arm_read(B[a], items, make_verdict(FIT_B, False))
                   for a in ("P0", "P1A", "P2A", "P1B")},
        "armW": {a: arm_read(W[a], items, make_verdict(FIT_W, False))
                 for a in ("P0", "P1A")},
    }
    expect = {  # (headline, incl, uncertain, lost) from L0_RESTATEMENT.md
        ("stageB", "P0"): (0.2533, 0.5167, 155, 79),
        ("stageB", "P1A"): (0.5000, 0.5133, 6, 4),
        ("stageB", "P2A"): (0.5000, 0.5133, 6, 4),
        ("stageB", "P1B"): (0.5067, 0.5067, 0, 0),
        ("armW", "P0"): (0.4933, 0.5233, 16, 9),
        ("armW", "P1A"): (0.4433, 0.5567, 63, 34),
    }
    for (stage, arm), (h, incl, unc, lost) in expect.items():
        r = rec[stage][arm]
        got = (round(r["acc_headline"], 4), round(r["acc_incl_uncertain"], 4),
               r["n_uncertain"], r["lost_correct"])
        assert got == (h, incl, unc, lost), (stage, arm, got)
    out["recorded_reproduced"] = True
    out["recorded"] = rec

    # ---- the specified rule: temper first, then threshold
    tmp = {
        "stageB": {a: arm_read(B[a], items, make_verdict(FIT_B, True))
                   for a in ("P0", "P1A", "P2A", "P1B")},
        "armW": {a: arm_read(W[a], items, make_verdict(FIT_W, True))
                 for a in ("P0", "P1A")},
    }
    out["tempered"] = tmp

    legs = {}
    for stage in ("stageB", "armW"):
        legs[stage] = {}
        for arm, r in tmp[stage].items():
            g = leg1(r, tmp[stage]["P0"])
            legs[stage][arm] = {"leg1_gap": g, "zone": zone(g),
                                "leg2_lost": r["lost_correct"],
                                "leg2_pass": r["lost_correct"] < 3}
    out["tempered_legs"] = legs

    # recorded legs for beside-printing
    legs_rec = {}
    for stage in ("stageB", "armW"):
        legs_rec[stage] = {}
        for arm, r in rec[stage].items():
            g = leg1(r, rec[stage]["P0"])
            legs_rec[stage][arm] = {"leg1_gap": g, "zone": zone(g),
                                    "leg2_lost": r["lost_correct"],
                                    "leg2_pass": r["lost_correct"] < 3}
    out["recorded_legs"] = legs_rec

    # ---- screen calls fake per arm, both rules
    sc = {}
    for stage, rows_by_arm, fit in (("stageB", B, FIT_B), ("armW", W, FIT_W)):
        sc[stage] = {}
        for arm in rows_by_arm:
            if arm not in ("P0", "P1A", "P2A", "P1B"):
                continue
            sc[stage][arm] = {
                "recorded": screen_count(rows_by_arm[arm], items, fit, False, arm),
                "tempered": screen_count(rows_by_arm[arm], items, fit, True, arm),
            }
    out["screen_calls_fake"] = sc

    # ---- bake-off cells under the tempered rule (Stage B P1A, Arm W P1A,
    #      plus their comparators for R1)
    bo = {}
    bo["stageB_P1A"] = bakeoff_cells(B["P1A"], items, make_verdict(FIT_B, True), B["P0"])
    bo["stageB_P0"] = bakeoff_cells(B["P0"], items, make_verdict(FIT_B, True), B["P0"])
    bo["armW_P1A"] = bakeoff_cells(W["P1A"], items, make_verdict(FIT_W, True), W["P0"])
    bo["armW_P0"] = bakeoff_cells(W["P0"], items, make_verdict(FIT_W, True), W["P0"])
    for k in ("stageB_P1A", "armW_P1A"):
        stage = "stageB" if k.startswith("stageB") else "armW"
        arm = "P1A"
        comp_lost = bo[f"{stage}_P0"]["R0_lost"]
        bo[k]["R1_diff_points"] = round(
            (bo[k]["R0_lost"] - comp_lost) / len(items) * 100, 2)
        bo[k]["R1_pass"] = bo[k]["R1_diff_points"] < 1.0
    out["bakeoff_tempered"] = bo

    # ---- Amendment 16 Stage B tune read, tempered (n = 100)
    tune_items = [json.loads(l)["id"] for l in open(V2 / "uplift" / "stageb_tune_items.jsonl")]
    tb = defaultdict(dict)
    for line in open(V2 / "uplift" / "preds_stageb_tune.jsonl"):
        r = json.loads(line)
        if r.get("status") == "ok":
            tb[r["arm"]][r["id"]] = r
    titems = [i for i in tune_items if i in tb["P0"] and i in tb["P1A"]]
    tune = {}
    for temper in (False, True):
        v = make_verdict(FIT_B, temper)
        tune["tempered" if temper else "recorded"] = {
            a: arm_read(tb[a], titems, v) for a in ("P0", "P1A")}

    def headline_correct(rows, items_, v):
        return [1.0 if (v(rows[i])[0] == rows[i]["gold"] and not v(rows[i])[1]) else 0.0
                for i in items_]

    def boot_delta(ca, cb, rng):
        diffs = [a - b for a, b in zip(ca, cb)]
        point = sum(diffs) / len(diffs)
        boots = []
        for _ in range(10000):
            boots.append(sum(diffs[rng.randrange(len(diffs))]
                             for _ in diffs) / len(diffs))
        boots.sort()
        return {"delta": round(point, 4), "ci95": [round(boots[250], 4), round(boots[9750], 4)]}

    rng = random.Random(20261122)
    tune["delta_recorded"] = boot_delta(
        headline_correct(tb["P1A"], titems, make_verdict(FIT_B, False)),
        headline_correct(tb["P0"], titems, make_verdict(FIT_B, False)), rng)
    rng = random.Random(20261122)
    tune["delta_tempered"] = boot_delta(
        headline_correct(tb["P1A"], titems, make_verdict(FIT_B, True)),
        headline_correct(tb["P0"], titems, make_verdict(FIT_B, True)), rng)
    out["stageb_tune"] = tune

    # ---- diagnostic: Stage A rows under THR_B, tempered with Stage B's
    #      temperatures (audit_scorer.py's cross-as-stored side)
    diag = {}
    for temper in (False, True):
        v = make_verdict(FIT_B, temper)
        diag["tempered" if temper else "recorded"] = {
            a: arm_read(A[a], items, v) for a in ("P0", "P1A", "P1B")}
    out["stageA_under_thrB"] = diag

    (OUT / "tempered_rescoring_results.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
