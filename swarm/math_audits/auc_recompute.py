#!/usr/bin/env python3
"""Macro one-vs-rest AUC recompute, 2026-11-29.

Saved code path for the study's central quantity (swarm finding
1c7c7d6c). The comparative autopsy (WHY_MMF_WON_2026-11-29.md,
section 6) reports macro one-vs-rest AUC values, but its named
compute script contains no AUC code; this script is the recompute
the 17:30 swarm pass verified by hand, now saved so the values can
be re-derived from the stored prediction files by anyone.

Definition: for each gold class c, the binary AUC of the stored
choice probability for c against the indicator (gold == c),
computed by the rank method with average ranks for tied scores
(the Mann-Whitney form). The macro value is the plain mean of the
per-class AUCs over the classes present in the read. No fitted
values, no thresholds, no resampling: AUC reads the ordering of
the stored probabilities only.

Reads and their stored files:
- Stage A P0: v2_probe/preds_stageA_300.jsonl, arm P0 only
  (300 of the file's 1,500 rows). Autopsy value 0.5160.
- Scale probe P0: v2_probe/uplift/preds_scale_probe_300.jsonl,
  all rows (300, arm P0). Autopsy value 0.5164.
- MMFakeBench winner, validation:
  mainrun_artifacts/data/processed/midterm/
  trained_mmfakebench_val_v1/paired.predictions.jsonl, all rows.
  Autopsy value 0.9303.
- MMFakeBench winner, test: same path with
  trained_mmfakebench_test_v1, rows with status ok only (9,999 of
  10,000), matching the autopsy compute script's filter.
  Autopsy value 0.8372.

A read whose file is absent is named as absent, never skipped
silently.
"""
import json
from pathlib import Path

ROOT = Path.home() / "workspace/misinfo_run"
V2 = ROOT / "v2_probe"
MID = ROOT / "mainrun_artifacts/data/processed/midterm"


def load(p):
    return [json.loads(l) for l in open(p) if l.strip()]


def binary_auc(scores, labels):
    """AUC by average ranks; labels are 0/1, higher score ranks up."""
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
    macro = sum(per_class.values()) / len(per_class)
    return macro, per_class


READS = [
    ("Stage A P0", V2 / "preds_stageA_300.jsonl",
     lambda rows: [r for r in rows if r.get("arm") == "P0"], 0.5160),
    ("scale probe P0", V2 / "uplift/preds_scale_probe_300.jsonl",
     lambda rows: rows, 0.5164),
    ("MMFakeBench winner validation",
     MID / "trained_mmfakebench_val_v1/paired.predictions.jsonl",
     lambda rows: rows, 0.9303),
    ("MMFakeBench winner test",
     MID / "trained_mmfakebench_test_v1/paired.predictions.jsonl",
     lambda rows: [r for r in rows if r.get("status") == "ok"], 0.8372),
]


def main():
    for name, path, select, autopsy in READS:
        if not path.exists():
            print(f"{name}: FILE ABSENT ({path}) - read not computed")
            continue
        rows = select(load(path))
        macro, per_class = macro_ovr_auc(rows)
        detail = ", ".join(f"{c} {v:.4f}" for c, v in sorted(per_class.items()))
        match = "MATCH" if round(macro, 4) == autopsy else "DISAGREES"
        print(f"{name}: n={len(rows)} macro OvR AUC = {macro:.4f} "
              f"(autopsy {autopsy:.4f}, {match})")
        print(f"  per-class: {detail}")


if __name__ == "__main__":
    main()
