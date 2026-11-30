#!/usr/bin/env python3
"""M2 repair demonstration tests, 2026-11-29.

The functions under test are extracted by AST from the files
themselves: the ORIGINAL pod runner, the REPAIRED runner, and the
REPAIRED notebook (cells 18 and 19). Nothing is retyped. The cases
fail on the original code and pass on the repaired code.

Cases:
  1. matched_coverage direction: the score is a failure risk, so at
     coverage 0.5 the decided item must be the LOWEST-risk one.
  2. matched_coverage final mask: coverage is reported from the final
     decision mask after a later stage removes an item.
  3. join_features: rows are joined by item and form id under any
     record order; duplicates, missing items, and extra items raise.
  4. Feature shape: the original pooling expression collapses the act
     vector to a scalar per example; the repaired expression keeps the
     full vector. Source-level check plus a numpy replay of both
     expressions on a synthetic act tensor.
  5. arm_scores extracted from the repaired runner reproduces the
     audit_scorer verdict semantics on the case rows.

Run: python3 test_m2_repair_demonstration.py
Exit 0 only if every case passes.
"""
import ast
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ORIG_RUNNER = Path('/home/hatch/workspace/misinfo_run/pod_capture_2026-11-29/run_run2_fixed.py')
REP_RUNNER = HERE / 'run_run2_fixed_repaired.py'
REP_NB = Path('/home/hatch/workspace/misinfo_run/swarm_tests/colab/LAYA_Colab_Runs_REPAIRED.ipynb')

failures = []


def check(name, cond, detail=''):
    print(('PASS' if cond else 'FAIL'), '-', name, detail)
    if not cond:
        failures.append(name)


def extract_fn(source_text, fn_name):
    tree = ast.parse(source_text)
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == fn_name:
            return ast.get_source_segment(source_text, node)
    raise KeyError(fn_name)


# ---- faithful audit_scorer stub (same verdict and acc rules as
# ~/workspace/misinfo_run/v2_probe/audit_scorer.py, read 2026-11-29) ----
class AuditStub:
    THR_A = (0.5, 0.5)

    @staticmethod
    def verdict(row, thrs):
        lab = row['predicted_label']
        fake = row.get('fake_probability')
        unc = False
        if fake is not None:
            thr = thrs[0] if row.get('arm') in ('P0', 'P3') else thrs[1]
            unc = (lab == 'falsified') != (fake >= thr)
        return lab, unc

    @staticmethod
    def acc(rows, items, thrs):
        ok = ok_incl = unc = 0
        for i in items:
            lab, u = AuditStub.verdict(rows[i], thrs)
            ok += int(lab == rows[i]['gold'] and not u)
            ok_incl += int(lab == rows[i]['gold'])
            unc += int(u)
        n = len(items)
        return {'acc_headline': ok / n, 'acc_incl_uncertain': ok_incl / n,
                'n_uncertain': unc, 'n': n}


def load_matched_coverage(source_text, arm_source_text=None):
    """Exec the file's own arm_scores + matched_coverage with stubs.
    arm_source_text: where arm_scores is defined, if not in source_text
    (the notebook defines it in an earlier shared cell)."""
    ns = {'np': np, 'A': AuditStub, 'LABELS': ('pristine', 'falsified'),
          'GRID': [round(0.05 * k, 2) for k in range(1, 21)],
          'race_ids': ['item_a', 'item_b'],
          'pass1': {
              # item_a: failure (decided label wrong, not uncertain)
              'item_a': {'id': 'item_a', 'arm': 'P1', 'gold': 'pristine',
                         'predicted_label': 'falsified', 'fake_probability': 0.9},
              # item_b: correct, not uncertain
              'item_b': {'id': 'item_b', 'arm': 'P1', 'gold': 'pristine',
                         'predicted_label': 'pristine', 'fake_probability': 0.1}},
          'FAIL': {'item_a': True, 'item_b': False}}
    exec(extract_fn(arm_source_text or source_text, 'arm_scores'), ns)
    exec(extract_fn(source_text, 'matched_coverage'), ns)
    return ns['matched_coverage'], ns['arm_scores']


RISKS = np.array([0.1, 0.9])   # item_a low risk but a failure; item_b high risk, correct

# ---- case 1 + 2: matched_coverage, original vs repaired runner vs repaired notebook ----
orig_src = ORIG_RUNNER.read_text()
rep_src = REP_RUNNER.read_text()
nb = json.loads(REP_NB.read_text())
nb19 = ''.join(nb['cells'][19]['source'])
nb18 = ''.join(nb['cells'][18]['source'])

orig_mc, _ = load_matched_coverage(orig_src)
orig_curve = orig_mc(RISKS)
check('original code decides the HIGHEST-risk item first (defect reproduced)',
      orig_curve['0.5']['decided_acc'] == 1.0 and orig_curve['0.5']['lost_correct'] == 0,
      f"(original at 0.5: decided_acc={orig_curve['0.5']['decided_acc']}, "
      f"lost_correct={orig_curve['0.5']['lost_correct']}; it decided item_b, the risky correct one)")

# the notebook defines arm_scores in an earlier shared cell, not in cell 19;
# find that cell (cells with shell or magic lines are skipped: they do not parse)
nb_all = None
for c in nb['cells']:
    if c['cell_type'] != 'code':
        continue
    cell_src = ''.join(c['source'])
    if 'def arm_scores' in cell_src:
        try:
            ast.parse(cell_src)
            nb_all = cell_src
            break
        except SyntaxError:
            continue
assert nb_all is not None, 'no parseable notebook cell defines arm_scores'

for label, src_text, arm_src in (('repaired runner', rep_src, None),
                                 ('repaired notebook cell 19', nb19, nb_all)):
    mc, arm_scores = load_matched_coverage(src_text, arm_src)
    curve = mc(RISKS)
    check(f'{label}: matched_coverage decides the LOWEST-risk item first',
          curve['0.5']['decided_acc'] == 0.0 and curve['0.5']['lost_correct'] == 1,
          f"(at 0.5: decided_acc={curve['0.5']['decided_acc']}, "
          f"lost_correct={curve['0.5']['lost_correct']}; it decided item_a, the low-risk failure)")
    check(f'{label}: full coverage decides both items',
          curve['1.0']['decided_acc'] == 0.5 and curve['1.0']['lost_correct'] == 0
          and curve['1.0']['actual_coverage'] == 1.0)
    masked = mc(RISKS, final_mask={1})
    check(f'{label}: coverage reported from the final decision mask',
          masked['0.5']['actual_coverage'] == 0.0 and masked['0.5']['decided_acc'] is None
          and masked['1.0']['actual_coverage'] == 0.5 and masked['1.0']['decided_acc'] == 1.0,
          f"(final mask keeps only item_b: the coverage stage's pick at nominal 0.5 is "
          f"removed, so reported coverage is {masked['0.5']['actual_coverage']}; at nominal "
          f"1.0 the reported coverage is {masked['1.0']['actual_coverage']}, not 1.0)")
    s = arm_scores({'item_a': {'id': 'item_a', 'arm': 'P1', 'gold': 'pristine',
                               'predicted_label': 'falsified', 'fake_probability': 0.9},
                    'item_b': {'id': 'item_b', 'arm': 'P1', 'gold': 'pristine',
                               'predicted_label': 'pristine', 'fake_probability': 0.1}},
                   ['item_a', 'item_b'])
    check(f'{label}: extracted arm_scores matches audit_scorer semantics',
          s['headline_acc'] == 0.5 and s['n_uncertain'] == 0, f'({s})')

# ---- case 3: join_features from the repaired files ----
def load_join(source_text):
    ns = {'np': np}
    exec(extract_fn(source_text, 'join_features'), ns)
    return ns['join_features']


for label, src_text in (('repaired runner', rep_src), ('repaired notebook cell 18', nb18)):
    join = load_join(src_text)
    # two forms per item, records deliberately out of roster order;
    # each feature row is tagged with a marker in column 0
    record_ids = ['it2:binary', 'it1:native', 'it3:native', 'it2:native', 'it1:binary', 'it3:binary']
    feats = np.array([[20.0, 0.0], [10.0, 1.0], [30.0, 1.0],
                      [21.0, 1.0], [11.0, 0.0], [31.0, 0.0]])
    joined = join(record_ids, feats, ['it3', 'it1', 'it2'])
    check(f'{label}: join_features joins by item and form id in roster order',
          joined.shape == (3, 2) and list(joined[:, 0]) == [30.0, 10.0, 21.0],
          f'(joined markers {list(joined[:, 0])})')
    keep = [j for j, r in enumerate(record_ids) if r != 'it3:native']
    for bad_ids, bad_feats, why in (
            (record_ids + ['it1:native'], np.vstack([feats, [[99.0, 1.0]]]), 'a duplicate form record'),
            ([record_ids[j] for j in keep], feats[keep], 'a missing roster item'),
            (record_ids + ['it9:native'], np.vstack([feats, [[90.0, 1.0]]]), 'a feature row outside the roster')):
        try:
            join(bad_ids, bad_feats, ['it3', 'it1', 'it2'])
            raised = False
        except AssertionError:
            raised = True
        check(f'{label}: join_features raises on {why}', raised)

# ---- case 4: feature shape, source level plus numpy replay ----
orig_readout = extract_fn(orig_src, 'readout_features')
rep_readout = extract_fn(rep_src, 'readout_features')
check('original readout_features contains the scalar collapse (.mean(dim=1))',
      '.mean(dim=1)' in orig_readout)
check('repaired readout_features keeps the full vector in code and returns record ids',
      'feats.append(a.reshape(a.shape[0], -1).cpu().numpy())' in rep_readout
      and 'feats.append(a.reshape(a.shape[0], -1).mean' not in rep_readout
      and 'return record_ids' in rep_readout,
      '(the old expression is named only in the repair docstring, as history)')
act = np.array([[0.2, 0.9], [0.7, 0.1]], dtype=np.float64)   # [batch=2, n_act=2]
old_rows = act.reshape(act.shape[0], -1).mean(axis=1)
new_rows = act.reshape(act.shape[0], -1)
check('numpy replay: old expression gives one scalar per example, repaired keeps the full vector',
      old_rows.shape == (2,) and new_rows.shape == (2, 2) and np.array_equal(new_rows, act),
      f'(old shape {old_rows.shape}, repaired shape {new_rows.shape})')
check('repaired runner has no positional feature slice left in code',
      'predict_proba(Xp[:300])' not in rep_src and 'fit(X_tune[:len(tune_ids)]' not in rep_src
      and 'order = np.argsort(-score)' not in rep_src)

print()
if failures:
    print('DEMONSTRATION RESULT: FAIL -', len(failures), 'case(s):', failures)
    raise SystemExit(1)
print('DEMONSTRATION RESULT: PASS - defects reproduce on the original code and every '
      'repaired function (runner and notebook) passes.')
