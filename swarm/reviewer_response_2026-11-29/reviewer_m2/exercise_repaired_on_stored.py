#!/usr/bin/env python3
"""Exercise the REPAIRED race stages on the stored Run 2 judging
outputs that survive in the pod capture, 2026-11-29.

Inputs (pod_capture_2026-11-29/run1/work/):
  preds_loop_pass1.jsonl  the race runner's own pass-1 input file
                          (run_run2_fixed.py line 241: WORK /
                          'preds_loop_pass1.jsonl', arm P1, 300 rows)
  suff_probe.jsonl        the race's sufficiency pass on the 300 probe
                          items (300 rows)
  suff_tune.jsonl         sufficiency pass on the 204 tune items
  preds_tune_pass1.jsonl  tune pass-1 rows (204)

What runs here: the id roster joins, the failure labels through the
real audit_scorer, the two stored-data trigger scores (disagreement,
sufficiency), their AUCs (average-rank method, no sklearn on this VM),
and the repaired matched_coverage extracted from the repaired runner,
side by side with the original matched_coverage on the same scores.

Where it stops: the representation-probe trigger needs feature rows.
No X_probe.npy or feature file survives in the capture, and producing
them needs readout_features over the scale_probe checkpoint on a GPU.
So no probe score, no AUC for it, and NO race verdict is computed
here. The venue for that step is a GPU session (NRP JupyterHub)
running the repaired runner.

Run: python3 exercise_repaired_on_stored.py
"""
import ast
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

WORK = Path('/home/hatch/workspace/misinfo_run/pod_capture_2026-11-29/run1/work')
REP_RUNNER = Path('/home/hatch/workspace/misinfo_run/reviewer_m2/run_run2_fixed_repaired.py')
ORIG_RUNNER = Path('/home/hatch/workspace/misinfo_run/pod_capture_2026-11-29/run_run2_fixed.py')

spec = importlib.util.spec_from_file_location(
    'audit_scorer', '/home/hatch/workspace/misinfo_run/v2_probe/audit_scorer.py')
A = importlib.util.module_from_spec(spec)
spec.loader.exec_module(A)


def extract_fn(source_text, fn_name):
    tree = ast.parse(source_text)
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == fn_name:
            return ast.get_source_segment(source_text, node)
    raise KeyError(fn_name)


def read_rows(path, arm=None):
    rows = {}
    for line in open(path):
        r = json.loads(line)
        if r.get('status') == 'ok' and (arm is None or r.get('arm') == arm):
            rows[r['id']] = r
    return rows


def auc_rank(y, score):
    """AUC by the average-rank method (ties get average ranks)."""
    y = np.asarray(y, dtype=float)
    s = np.asarray(score, dtype=float)
    order = np.argsort(s, kind='stable')
    ranks = np.empty(len(s), dtype=float)
    i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and s[order[j + 1]] == s[order[i]]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2.0 + 1.0
        i = j + 1
    pos = y == 1.0
    n_pos, n_neg = int(pos.sum()), int((~pos).sum())
    return (ranks[pos].sum() - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg)


# ---- roster joins by id (the repaired discipline, applied to files) ----
pass1 = read_rows(WORK / 'preds_loop_pass1.jsonl', 'P1')
suff_probe = read_rows(WORK / 'suff_probe.jsonl')
suff_tune = read_rows(WORK / 'suff_tune.jsonl')
tune_pass1 = read_rows(WORK / 'preds_tune_pass1.jsonl', 'P1')

print('roster joins by item id:')
print(f'  probe pass-1 rows: {len(pass1)}; sufficiency probe rows: {len(suff_probe)}; '
      f'id sets identical: {set(pass1) == set(suff_probe)}')
print(f'  tune pass-1 rows: {len(tune_pass1)}; sufficiency tune rows: {len(suff_tune)}; '
      f'id sets identical: {set(tune_pass1) == set(suff_tune)}')
assert len(pass1) == 300 and set(pass1) == set(suff_probe)
assert len(tune_pass1) == 204 and set(tune_pass1) == set(suff_tune)

race_ids = [i for i in pass1 if i in suff_probe]
assert len(race_ids) == 300


def is_failure(row):
    lab, unc = A.verdict(row, A.THR_A)
    return not (not unc and lab == row['gold'])


FAIL = {i: is_failure(pass1[i]) for i in race_ids}
y_fail = np.array([1.0 if FAIL[i] else 0.0 for i in race_ids])
print(f'  pass-1 failures on the probe (audit_scorer verdict at THR_A): '
      f'{int(y_fail.sum())} of 300')

# ---- the two stored-data trigger scores, the runner's own formulas ----
score_disagreement = np.array([abs(pass1[i]['probabilities']['falsified']
                                   - pass1[i]['fake_probability']) for i in race_ids])
score_sufficiency = np.array([1.0 - suff_probe[i]['p_sufficient'] for i in race_ids])
print('trigger AUCs (average-rank method):')
print(f"  disagreement: {round(auc_rank(y_fail, score_disagreement), 4)}")
print(f"  sufficiency:  {round(auc_rank(y_fail, score_sufficiency), 4)}")

# ---- matched coverage: original vs repaired, same scores, same stubs ----
def load_mc(path, label):
    src = path.read_text()
    ns = {'np': np, 'A': A, 'LABELS': ('pristine', 'falsified'),
          'GRID': [round(0.05 * k, 2) for k in range(1, 21)],
          'race_ids': race_ids, 'pass1': pass1, 'FAIL': FAIL}
    exec(extract_fn(src, 'arm_scores'), ns)
    exec(extract_fn(src, 'matched_coverage'), ns)
    return ns['matched_coverage']


orig_mc = load_mc(ORIG_RUNNER, 'original')
rep_mc = load_mc(REP_RUNNER, 'repaired')

print('matched coverage at selected grid points (decided_acc / lost_correct):')
print(f"{'score':<14}{'code':<10}" + ''.join(f"{c:>16}" for c in ('0.25', '0.5', '0.75', '1.0')))
for name, score in (('disagreement', score_disagreement), ('sufficiency', score_sufficiency)):
    for label, mc in (('original', orig_mc), ('repaired', rep_mc)):
        curve = mc(score)
        cells = ''.join(
            f"{curve[c]['decided_acc']} / {curve[c]['lost_correct']:>3}     " for c in ('0.25', '0.5', '0.75', '1.0'))
        print(f'{name:<14}{label:<10}{cells}')

band = [str(round(0.05 * k, 2)) for k in range(5, 16)]
for label, mc in (('original', orig_mc), ('repaired', rep_mc)):
    cs, cd = mc(score_sufficiency), mc(score_disagreement)
    ok = all(cs[c]['decided_acc'] >= cd[c]['decided_acc'] for c in band)
    print(f'  band check 0.25-0.75 (sufficiency decided_acc >= disagreement at every point), '
          f'{label} code: {ok}')

print()
print('STOP POINT: the representation-probe trigger cannot be scored from stored files.')
print('  No X_probe.npy or feature file exists in the pod capture (checked 2026-11-29).')
print('  Producing the features needs readout_features over the scale_probe checkpoint')
print('  on a GPU. The repaired runner is the code for that run; its venue is a GPU')
print('  session (NRP JupyterHub). No race verdict is computed or claimed here.')
