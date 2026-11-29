#!/usr/bin/env python3
"""Experiment B: the computation-order audit, 2026-11-29.

Recomputes every headline AUC and ECE on file under the registered
computation-order variants and counts how many reported values
move at their reported precision (4 decimals).

AUC variants (macro one-vs-rest, from stored probabilities):
  A  per-class AUCs at full precision, plain mean, final value
     rounded half-even (the study's saved recompute method,
     auc_recompute.py)
  B  per-class AUCs rounded to 4 decimals first, then averaged,
     final value rounded half-up (the candidate provenance of
     the recorded MMFakeBench validation 0.9303)
  C  pooled one-vs-rest: every class's scores and indicators
     pooled into one binary AUC
  D  as A, final value rounded half-up
Screen AUCs (single binary score, no averaging): variants reduce
to the final rounding, half-even against half-up, plus the tie
treatment held fixed (average ranks).
ECE variants (10 bins): intbin (score_noul.py: int(p*10), clamp
9), rangebin (metrics.py: [low, high), last bin takes 1.0), and
equal-mass (10 bins of equal count by confidence rank). ECE
definitions mirror math audit 1's recompute_scoring.py exactly:
noul pairs are (fake_probability, gold == falsified); CAL-1
pairs are (tempered max choice probability, argmax == gold),
tempering by p^(1/T) renormalised.
A read MOVES if any two variants disagree at 4 decimals, or if
the recorded value disagrees with variant A.
"""
import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path.home() / "workspace/misinfo_run"
V2 = ROOT / "v2_probe"
MID = ROOT / "mainrun_artifacts/data/processed/midterm"


def load(p):
    return [json.loads(l) for l in open(p) if l.strip()]


def binary_auc(scores, labels):
    order = sorted(range(len(scores)), key=lambda i: scores[i])
    ranks = [0.0] * len(scores)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and scores[order[j + 1]] == scores[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        i = j + 1
    n_pos = sum(labels)
    n_neg = len(labels) - n_pos
    if n_pos == 0 or n_neg == 0:
        return None
    rank_pos = sum(r for r, y in zip(ranks, labels) if y == 1)
    return (rank_pos - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg)


def r4_he(x):
    return round(x, 4)


def r4_hu(x):
    return float(Decimal(repr(x)).quantize(Decimal("0.0001"),
                                            rounding=ROUND_HALF_UP))


def macro_variants(rows):
    classes = sorted({r["gold"] for r in rows})
    per = {}
    for c in classes:
        per[c] = binary_auc([r["probabilities"][c] for r in rows],
                            [1 if r["gold"] == c else 0 for r in rows])
    vals = list(per.values())
    a = sum(vals) / len(vals)
    b = sum(r4_hu(v) for v in vals) / len(vals)
    pooled_s, pooled_l = [], []
    for c in classes:
        pooled_s += [r["probabilities"][c] for r in rows]
        pooled_l += [1 if r["gold"] == c else 0 for r in rows]
    pooled = binary_auc(pooled_s, pooled_l)
    return {"A_mean_full_halfeven": r4_he(a), "B_roundfirst_halfup": r4_hu(b),
            "C_pooled": r4_he(pooled), "D_mean_full_halfup": r4_hu(a),
            "per_class": {c: round(v, 4) for c, v in per.items()}}


def ece_intbin(pairs):
    bins = [[] for _ in range(10)]
    for p, y in pairs:
        p = min(max(p, 1e-9), 1 - 1e-9)
        bins[min(int(p * 10), 9)].append((p, y))
    n = sum(len(b) for b in bins)
    return sum(abs(sum(x[0] for x in b) / len(b)
                   - sum(x[1] for x in b) / len(b)) * len(b) / n
               for b in bins if b)


def ece_rangebin(pairs):
    n = len(pairs)
    tot = 0.0
    for k in range(10):
        lo, hi = k / 10, (k + 1) / 10
        m = [(p, y) for p, y in pairs
             if lo <= p < hi or (k == 9 and p == 1.0)]
        if m:
            tot += len(m) / n * abs(sum(x[0] for x in m) / len(m)
                                    - sum(x[1] for x in m) / len(m))
    return tot


def ece_equalmass(pairs):
    s = sorted(pairs)
    n = len(s)
    tot = 0.0
    for k in range(10):
        chunk = s[k * n // 10:(k + 1) * n // 10]
        if chunk:
            tot += len(chunk) / n * abs(
                sum(x[0] for x in chunk) / len(chunk)
                - sum(x[1] for x in chunk) / len(chunk))
    return tot


def main():
    out = {"auc_reads": [], "screen_auc_reads": [], "ece_reads": []}

    auc_specs = [
        ("Stage A P0 probe", V2 / "preds_stageA_300.jsonl",
         lambda rs: [r for r in rs if r.get("arm") == "P0"], 0.5160),
        ("Scale probe P0", V2 / "uplift/preds_scale_probe_300.jsonl",
         lambda rs: rs, 0.5164),
        ("MMFakeBench winner validation",
         MID / "trained_mmfakebench_val_v1/paired.predictions.jsonl",
         lambda rs: rs, 0.9303),
        ("MMFakeBench winner test",
         MID / "trained_mmfakebench_test_v1/paired.predictions.jsonl",
         lambda rs: [r for r in rs if r.get("status") == "ok"], 0.8372),
        ("MMFakeBench baseline validation",
         MID / "baseline_mmfakebench_val_v1/paired.predictions.jsonl",
         lambda rs: rs, 0.5755),
        ("VERITE base", V2 / "verite_out/preds_base.jsonl",
         lambda rs: [r for r in rs if r.get("status") == "ok"], 0.4723),
        ("VERITE transfer", V2 / "verite_out/preds_transfer.jsonl",
         lambda rs: [r for r in rs if r.get("status") == "ok"], 0.4818),
        ("VERITE evidence", V2 / "verite_out/preds_evidence.jsonl",
         lambda rs: [r for r in rs if r.get("status") == "ok"], 0.5114),
        ("VERITE adapted", V2 / "verite_out/preds_adapted.jsonl",
         lambda rs: [r for r in rs if r.get("status") == "ok"], 0.4762),
    ]
    for name, path, sel, recorded in auc_specs:
        if not path.exists():
            out["auc_reads"].append({"name": name, "file_absent": True})
            continue
        rows = sel(load(path))
        v = macro_variants(rows)
        vals = {k: v[k] for k in ("A_mean_full_halfeven",
                                  "B_roundfirst_halfup", "C_pooled",
                                  "D_mean_full_halfup")}
        moves = len(set(vals.values())) > 1 or recorded not in vals.values()
        out["auc_reads"].append({"name": name, "n": len(rows),
                                 "recorded": recorded, "variants": vals,
                                 "per_class": v["per_class"],
                                 "moves": moves})

    # screen AUCs: arms P0 (pair_only) and P1A (evidence), both stages
    def by_arm(p):
        d = {}
        for r in load(p):
            d.setdefault(r.get("arm"), []).append(r)
        return d
    grid_recorded = {("stageA", "pair_only"): (0.5911, 0.0131),
                     ("stageA", "evidence"): (0.5819, 0.0542),
                     ("stageB", "pair_only"): (0.5917, 0.0182),
                     ("stageB", "evidence"): (0.5798, 0.0425)}
    for stage, fname in (("stageA", "preds_stageA_300.jsonl"),
                         ("stageB", "preds_stageB_300.jsonl")):
        arms = by_arm(V2 / fname)
        for form, arm in (("pair_only", "P0"), ("evidence", "P1A")):
            rows = [r for r in arms[arm]
                    if r.get("fake_probability") is not None]
            pos = [r["fake_probability"] for r in rows
                   if r["gold"] == "falsified"]
            neg = [r["fake_probability"] for r in rows
                   if r["gold"] == "pristine"]
            auc = binary_auc(pos + neg,
                             [1] * len(pos) + [0] * len(neg))
            rec_auc, rec_ece = grid_recorded[(stage, form)]
            out["screen_auc_reads"].append(
                {"name": f"noul screen {stage} {form}", "n": len(rows),
                 "recorded": rec_auc,
                 "half_even": r4_he(auc), "half_up": r4_hu(auc),
                 "moves": r4_he(auc) != r4_hu(auc)
                 or rec_auc not in (r4_he(auc), r4_hu(auc))})
            pairs = [(r["fake_probability"],
                      1 if r["gold"] == "falsified" else 0) for r in rows]
            ev = {"intbin": r4_he(ece_intbin(pairs)),
                  "rangebin": r4_he(ece_rangebin(pairs)),
                  "equalmass": r4_he(ece_equalmass(pairs))}
            out["ece_reads"].append(
                {"name": f"noul ECE {stage} {form}", "n": len(rows),
                 "recorded": rec_ece, "variants": ev,
                 "moves": len(set(ev.values())) > 1
                 or rec_ece not in ev.values()})

    # CAL-1 ECEs on the MMFakeBench winner validation predictions
    rows = load(MID / "trained_mmfakebench_val_v1/paired.predictions.jsonl")

    def cal_pairs(T):
        prs = []
        for r in rows:
            probs = r["probabilities"]
            if T != 1.0:
                adj = {c: p ** (1.0 / T) for c, p in probs.items()}
                s = sum(adj.values())
                probs = {c: v / s for c, v in adj.items()}
            conf = max(probs.values())
            pred = max(probs, key=probs.get)
            prs.append((conf, 1 if pred == r["gold"] else 0))
        return prs

    for name, T, recorded in (("CAL-1 held-out raw ECE", 1.0, 0.1056),
                              ("CAL-1 held-out tempered ECE (T=8.4214)",
                               8.4214, 0.3955)):
        pairs = cal_pairs(T)
        ev = {"intbin": r4_he(ece_intbin(pairs)),
              "rangebin": r4_he(ece_rangebin(pairs)),
              "equalmass": r4_he(ece_equalmass(pairs))}
        out["ece_reads"].append(
            {"name": name, "n": len(pairs), "recorded": recorded,
             "variants": ev,
             "moves": len(set(ev.values())) > 1
             or recorded not in ev.values(),
             "note": "recorded raw value is the finding's 0.1056; the "
                     "stored metrics value is 0.1060 (math audit 1, "
                     "Flag 3)" if T == 1.0 else
                     "recorded from the CAL-1 finding as carried in "
                     "the final record"})

    all_reads = out["auc_reads"] + out["screen_auc_reads"] + out["ece_reads"]
    out["summary"] = {
        "n_auc_reads": len(out["auc_reads"]),
        "n_screen_reads": len(out["screen_auc_reads"]),
        "n_ece_reads": len(out["ece_reads"]),
        "n_moving": sum(1 for r in all_reads if r.get("moves")),
        "moving_names": [r["name"] for r in all_reads if r.get("moves")],
    }
    print(json.dumps(out, indent=1))
    with open("exp_b_computation_order_out.json", "w") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
