#!/usr/bin/env python3
"""MJ1 (second-round referee): the MMFakeBench winner's choice-score
macro one-vs-rest AUC on the clean confirmation 300, with DeLong
intervals.

The recorded validation read (0.9302, corrected value) was computed
on all 1,000 validation items, including the 490 items the winner
trained on. This script recomputes the same quantity on the
confirmation partition only: the 300 validation items that sit in
no development roster (train 490, tune 105, calib 105). The stored
file carries a partition column whose counts (490/105/105/300)
match the M1 exposure ledger's roster computation exactly.

Definition, identical to the autopsy's saved recompute
(math_audits/auc_recompute.py): for each gold class c, the binary
AUC of the stored choice probability for c against the indicator
(gold == c), by the rank method with average ranks for ties (the
Mann-Whitney form); the macro value is the plain mean over the
four classes.

Intervals: DeLong. Per class, the classic structural-component
variance. For the macro mean, the covariance of the four per-class
estimators comes from their influence functions on the shared
items (the DeLong-consistent form), so
Var(macro) = (1/16) * sum of all entries of the 4x4 covariance.
A delete-one jackknife standard error for the macro value is
computed as an independent cross-check and reported beside it.

Reproduction gates, checked before any new number is claimed:
the full-1,000 macro AUC must round to 0.9302 (the corrected
value; averaging the rounded per-class values gives 0.9303, which
was the original rounding-order error), and the confirmation
accuracy must round to 0.6067 (the M1 ledger's value). If either
gate fails, the script exits 2 and reports the mismatch instead
of a new number.
"""
import json, math, sys
from pathlib import Path

SRC = (Path.home() / "workspace/misinfo_run/mainrun_artifacts/data/"
       "processed/midterm/trained_mmfakebench_val_v1/"
       "paired.predictions.jsonl")
OUT = Path(__file__).with_name("mj1_confirmation_auc_out.json")
Z = 1.959963984540054  # 97.5th percentile of the standard normal


def load(p):
    return [json.loads(l) for l in open(p) if l.strip()]


def psi(a, b):
    return 1.0 if a > b else (0.5 if a == b else 0.0)


def binary_auc(scores, labels):
    """Rank method with average ranks for ties (as auc_recompute.py)."""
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
    rank_pos = sum(r for r, y in zip(ranks, labels) if y == 1)
    return (rank_pos - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg)


def macro_ovr_auc(rows):
    classes = sorted({r["gold"] for r in rows})
    per_class = {}
    for c in classes:
        scores = [r["probabilities"][c] for r in rows]
        labels = [1 if r["gold"] == c else 0 for r in rows]
        per_class[c] = binary_auc(scores, labels)
    return sum(per_class.values()) / len(per_class), per_class


def delong(rows):
    """Per-class DeLong variances and the macro interval.

    Returns per-class AUC, SE and CI, the 4x4 influence-function
    covariance of the per-class estimators, and the macro AUC with
    its DeLong SE and CI.
    """
    classes = sorted({r["gold"] for r in rows})
    n = len(rows)
    aucs, ifs = {}, {}
    per_class = {}
    for c in classes:
        s = [r["probabilities"][c] for r in rows]
        pos = [i for i, r in enumerate(rows) if r["gold"] == c]
        neg = [i for i, r in enumerate(rows) if r["gold"] != c]
        np_, nn = len(pos), len(neg)
        auc = binary_auc(s, [1 if r["gold"] == c else 0 for r in rows])
        aucs[c] = auc
        # structural components
        v10 = {i: sum(psi(s[i], s[j]) for j in neg) / nn for i in pos}
        v01 = {j: sum(psi(s[i], s[j]) for i in pos) / np_ for j in neg}
        m10 = sum(v10.values()) / np_
        m01 = sum(v01.values()) / nn
        var10 = sum((v - m10) ** 2 for v in v10.values()) / (np_ - 1)
        var01 = sum((v - m01) ** 2 for v in v01.values()) / (nn - 1)
        var_classic = var10 / np_ + var01 / nn
        se_classic = math.sqrt(var_classic)
        # influence functions over all items, for the macro covariance
        ifc = [0.0] * n
        for i in pos:
            ifc[i] = (v10[i] - auc) / np_
        for j in neg:
            ifc[j] = (v01[j] - auc) / nn
        ifs[c] = ifc
        per_class[c] = {
            "auc": auc, "n_pos": np_, "n_neg": nn,
            "delong_se": se_classic,
            "delong_ci95": [max(0.0, auc - Z * se_classic),
                            min(1.0, auc + Z * se_classic)],
            "if_variance": sum(v * v for v in ifc),
        }
    k = len(classes)
    cov = {c: {d: sum(ifs[c][i] * ifs[d][i] for i in range(n))
               for d in classes} for c in classes}
    macro = sum(aucs.values()) / k
    var_macro = sum(cov[c][d] for c in classes for d in classes) / (k * k)
    se_macro = math.sqrt(var_macro)
    return {
        "macro_auc": macro,
        "macro_delong_se": se_macro,
        "macro_delong_ci95": [max(0.0, macro - Z * se_macro),
                              min(1.0, macro + Z * se_macro)],
        "per_class": per_class,
        "covariance": cov,
    }


def jackknife_macro_se(rows):
    """Delete-one jackknife SE of the macro AUC, via pseudovalues."""
    n = len(rows)
    full, _ = macro_ovr_auc(rows)
    pv = []
    for i in range(n):
        m, _ = macro_ovr_auc(rows[:i] + rows[i + 1:])
        pv.append(n * full - (n - 1) * m)
    mean = sum(pv) / n
    var = sum((v - mean) ** 2 for v in pv) / (n - 1) / n
    return math.sqrt(var)


def main():
    rows = load(SRC)
    full_macro, _ = macro_ovr_auc(rows)
    conf = [r for r in rows if r["partition"] == "confirmation"]
    conf_acc = sum(r["predicted_label"] == r["gold"] for r in conf) / len(conf)
    gates = {
        "full_1000_macro_auc": full_macro,
        "full_1000_macro_auc_round4": round(full_macro, 4),
        "gate_full_auc_0.9302": round(full_macro, 4) == 0.9302,
        "confirmation_n": len(conf),
        "confirmation_accuracy": conf_acc,
        "confirmation_accuracy_round4": round(conf_acc, 4),
        "gate_confirmation_accuracy_0.6067": round(conf_acc, 4) == 0.6067,
    }
    if not (gates["gate_full_auc_0.9302"]
            and gates["gate_confirmation_accuracy_0.6067"]
            and len(conf) == 300):
        out = {"reproduction_gates": gates, "status":
               "MISMATCH: reproduction gate failed, no new number claimed"}
        OUT.write_text(json.dumps(out, indent=1))
        print(json.dumps(out, indent=1))
        sys.exit(2)
    res = delong(conf)
    jk_se = jackknife_macro_se(conf)
    res["jackknife_macro_se_crosscheck"] = jk_se
    res["source_file"] = str(SRC)
    res["reproduction_gates"] = gates
    res["status"] = "OK"
    OUT.write_text(json.dumps(res, indent=1))
    print(f"confirmation 300: macro OvR AUC = {res['macro_auc']:.4f} "
          f"(DeLong 95% CI {res['macro_delong_ci95'][0]:.4f} to "
          f"{res['macro_delong_ci95'][1]:.4f}, SE {res['macro_delong_se']:.4f}; "
          f"jackknife SE {jk_se:.4f})")
    for c, d in sorted(res["per_class"].items()):
        print(f"  {c}: AUC {d['auc']:.4f} (DeLong 95% CI "
              f"{d['delong_ci95'][0]:.4f} to {d['delong_ci95'][1]:.4f}, "
              f"n_pos {d['n_pos']})")
    print(f"gates: full AUC {full_macro:.4f} (target 0.9302 PASS), "
          f"confirmation accuracy {conf_acc:.4f} (target 0.6067 PASS)")


if __name__ == "__main__":
    main()
