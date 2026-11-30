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

Modes (added 2026-11-29, revision plan M4, reviewer item R09):
the default inventory mode keeps the behaviour above and exits
0. With --strict, any absent required input prints one
machine-readable JSON line with status "unavailable" and the
process exits 2 before computing anything: a missing input is
a failed verification, not a footnote. --data-root PATH reads
the same relative layout under PATH instead of the default
root, which is how the strict fixture is run.
"""
import json
import sys
from pathlib import Path

ROOT = Path.home() / "workspace/misinfo_run"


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


def build_reads(root):
    v2 = root / "v2_probe"
    mid = root / "mainrun_artifacts/data/processed/midterm"
    return [
        ("Stage A P0", v2 / "preds_stageA_300.jsonl",
         lambda rows: [r for r in rows if r.get("arm") == "P0"], 0.5160),
        ("scale probe P0", v2 / "uplift/preds_scale_probe_300.jsonl",
         lambda rows: rows, 0.5164),
        ("MMFakeBench winner validation",
         mid / "trained_mmfakebench_val_v1/paired.predictions.jsonl",
         lambda rows: rows, 0.9303),
        ("MMFakeBench winner test",
         mid / "trained_mmfakebench_test_v1/paired.predictions.jsonl",
         lambda rows: [r for r in rows if r.get("status") == "ok"], 0.8372),
    ]


def main():
    argv = sys.argv[1:]
    # Strict is the default (second-round response, 2026-11-29,
    # referee minor 2); --inventory selects the permissive mode.
    strict = "--inventory" not in argv
    root = ROOT
    if "--data-root" in argv:
        root = Path(argv[argv.index("--data-root") + 1])
    reads = build_reads(root)
    if strict:
        missing = [str(p) for _, p, _, _ in reads if not p.exists()]
        if missing:
            print(json.dumps({"status": "unavailable",
                              "script": "auc_recompute.py",
                              "missing": missing}))
            return 2
    for name, path, select, autopsy in reads:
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
    return 0


if __name__ == "__main__":
    sys.exit(main())
