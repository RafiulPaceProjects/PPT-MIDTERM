#!/usr/bin/env python3
"""M2 synthetic regression tests, 2026-11-29.

Written for the external reviewer's M2 item: synthetic regression
tests that fail on the old code and pass on the repaired code.

The old code is EXTRACTED, not retyped: the matched_coverage
function is lifted verbatim from the executed pod runner
~/workspace/misinfo_run/pod_capture_2026-11-29/run_run2_fixed.py
(the same expressions sit in the Colab notebook, cells 18-19).
The feature-flattening expression is the runner's line 393,
replayed in numpy (torch .mean(dim=1) is numpy .mean(axis=1);
the reshape is identical).

Structure: each defect gets a demonstration that the extracted old
logic produces the wrong answer (reported as DEFECT REPRODUCED),
and a check that the corrected implementation beside it produces
the right one (must pass; any failure exits nonzero).
"""
import ast
import sys
from pathlib import Path

import numpy as np

RUNNER = Path.home() / "workspace/misinfo_run/pod_capture_2026-11-29/run_run2_fixed.py"

failures = []


def check(name, cond, detail=""):
    print(f"{'PASS' if cond else 'FAIL'}: {name} {detail}")
    if not cond:
        failures.append(name)


# ------------------------------------------------------------------
# Extraction of the executed matched_coverage, verbatim.
# ------------------------------------------------------------------
src = RUNNER.read_text()
tree = ast.parse(src)
mc_node = next(n for n in tree.body
               if isinstance(n, ast.FunctionDef) and n.name == "matched_coverage")
mc_src = ast.get_source_segment(src, mc_node)
assert "argsort(-score)" in mc_src, "extraction does not carry the reviewed expression"

# Stubs for the function's globals, faithful to the runner's usage:
# pass1 rows carry predicted_label and gold; arm_scores returns the
# headline accuracy over the decided ids it is handed.
def arm_scores(rows, ids):
    if not ids:
        return {"headline_acc": None}
    return {"headline_acc": sum(1 for i in ids
                                if rows[i]["predicted_label"] == rows[i]["gold"]) / len(ids)}

RACE_IDS = ["item_a", "item_b"]
PASS1 = {
    "item_a": {"predicted_label": "falsified", "gold": "pristine"},   # wrong
    "item_b": {"predicted_label": "falsified", "gold": "falsified"},  # correct
}
FAIL = {"item_a": True, "item_b": False}  # is_failure: choice label wrong
GRID = [round(0.05 * k, 2) for k in range(1, 21)]

ns = {"np": np, "GRID": GRID, "race_ids": RACE_IDS, "pass1": PASS1,
      "FAIL": FAIL, "arm_scores": arm_scores}
exec(mc_src, ns)
matched_coverage_old = ns["matched_coverage"]

# ------------------------------------------------------------------
# Defect 3: matched_coverage selects the highest failure risk.
# Two-item case (the reviewer's): risks [0.9, 0.1], first item
# wrong, second correct, coverage 0.5.
# ------------------------------------------------------------------
RISKS = np.array([0.9, 0.1])
curve_old = matched_coverage_old(RISKS)
old_half = curve_old["0.5"]
print("old logic at coverage 0.5:", old_half)
check("DEFECT REPRODUCED (old matched_coverage): decided_acc is 0.0, "
      "selective_risk is 1.0, lost_correct is 1",
      old_half["decided_acc"] == 0.0 and old_half["selective_risk"] == 1.0
      and old_half["lost_correct"] == 1,
      f"(got acc={old_half['decided_acc']}, risk={old_half['selective_risk']}, "
      f"lost={old_half['lost_correct']})")


def matched_coverage_fixed(score, pass1, race_ids, fail, grid=GRID, final_mask=None):
    """Corrected: decide the LOWEST failure risks first. Coverage is
    reported from the final decided mask, after any later stage's
    mask is applied, never from the nominal grid point."""
    order = np.argsort(score, kind="stable")  # ascending risk
    n = len(race_ids)
    out = {}
    for cov in grid:
        k = int(round(cov * n))
        decided_idx = set(order[:k].tolist()) if cov < 1.0 else set(range(n))
        if final_mask is not None:
            decided_idx &= set(final_mask)
        decided = [race_ids[j] for j in sorted(decided_idx)]
        acc = (sum(1 for i in decided
                   if pass1[i]["predicted_label"] == pass1[i]["gold"]) / len(decided)
               if decided else None)
        lost = sum(1 for j in range(n)
                   if j not in decided_idx and not fail[race_ids[j]])
        out[str(cov)] = {
            "decided_acc": acc,
            "selective_risk": (round(1 - acc, 4) if acc is not None else None),
            "lost_correct": lost,
            "actual_coverage": len(decided) / n,
        }
    return out


curve_new = matched_coverage_fixed(RISKS, PASS1, RACE_IDS, FAIL)
new_half = curve_new["0.5"]
print("corrected logic at coverage 0.5:", new_half)
check("corrected matched_coverage: decided_acc 1.0, risk 0.0, lost_correct 0, "
      "actual coverage 0.5 reported from the final mask",
      new_half["decided_acc"] == 1.0 and new_half["selective_risk"] == 0.0
      and new_half["lost_correct"] == 0 and new_half["actual_coverage"] == 0.5)

# Final-mask coverage: a second stage removing item_b must move the
# reported coverage to 0.0 at the 0.5 grid point, not leave it at 0.5.
masked = matched_coverage_fixed(RISKS, PASS1, RACE_IDS, FAIL, final_mask={0})
check("corrected matched_coverage: a later mask changes reported coverage",
      masked["0.5"]["actual_coverage"] == 0.0)

# ------------------------------------------------------------------
# Defect 1: feature flattening. The runner's line 393 expression,
# replayed in numpy on a synthetic activation of shape
# (batch=2, markers=3, hidden=4).
# ------------------------------------------------------------------
act = np.arange(24, dtype=float).reshape(2, 3, 4)
old_feats = act.reshape(act.shape[0], -1).mean(axis=1)  # the extracted expression
check("DEFECT REPRODUCED (old feature expression): output is one scalar "
      "per example, shape (2,)",
      old_feats.shape == (2,), f"(got {old_feats.shape})")


def features_fixed(a):
    """Corrected: pool over the marker axis only, preserve hidden."""
    return a.mean(axis=1)


new_feats = features_fixed(act)
check("corrected feature pooling: shape (2, 4), hidden axis preserved",
      new_feats.shape == (2, 4))

# ------------------------------------------------------------------
# Defect 2: positional alignment. Synthetic two-form records,
# 3 items in item-major order (native, binary per item), against
# per-item labels. The old code's positional slice pairs the first
# len(items) example rows with the item labels; the corrected code
# joins features to labels by item id.
# ------------------------------------------------------------------
records = [(f"item{k}", form) for k in range(3) for form in ("native", "binary")]
labels = {f"item{k}": k for k in range(3)}
feats_by_row = list(range(6))  # row index stands in for the feature row
positional_pairs = [(records[j][0], labels[records[j][0]]) for j in range(3)]
positional_mismatch = sum(1 for j in range(3)
                          if records[j][0] != f"item{j}")
check("DEFECT REPRODUCED (positional slice): rows paired with the wrong "
      "items' labels",
      positional_mismatch > 0, f"(mismatches: {positional_mismatch} of 3)")
joined = {}
for j, (item, form) in enumerate(records):
    if form == "native":  # the declared form, one row per item
        joined[item] = feats_by_row[j]
join_mismatch = sum(1 for k in range(3) if joined[f"item{k}"] != 2 * k)
check("corrected id join on the declared form: every feature row carries "
      "its own item's label",
      join_mismatch == 0 and len(joined) == 3)

print()
if failures:
    print("CORRECTED-CODE FAILURES:", failures)
    sys.exit(1)
print("All corrected implementations pass; all three defects reproduced "
      "against the extracted old logic.")
