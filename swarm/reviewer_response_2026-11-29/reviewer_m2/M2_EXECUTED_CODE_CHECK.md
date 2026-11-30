# M2 executed-code check, 2026-11-29

Question, from the external reviewer's M2 item: the reviewer
confirmed three defects in the Colab notebook's race cells. Do the
same defects sit in the code that actually executed in the pod on
2026-11-29, and did any of them touch a recorded result?

Method: the pulled pod runner scripts
(`pod_capture_2026-11-29/run_run2_fixed.py`,
`run_run1_attempt2.py`, `run_run1_score.py`), the study scorer
(`v2_probe/audit_scorer.py`), the pulled run logs, and the capture
inventory (which output files exist). The notebook
(`swarm/colab/LAYA_Colab_Runs.ipynb`, cells 18-19) carries the same
expressions as the runner, verified line by line below; the check
grades the executed code, and the notebook comparison is stated
where it matters.

## Verdicts, one per defect class

**1. Feature flattening to a scalar: PRESENT in executed code.**
`run_run2_fixed.py` line 393, inside `readout_features`:
`feats.append(a.reshape(a.shape[0], -1).mean(dim=1).cpu().numpy())`.
The tensor `a` is the model forward's second output, the act
logits (laya/vlm.py `_readout` returns `(logits, act_logits)`;
the runner's own comment calls the second output "the readout
activations the trainer itself uses"). Whatever its shape beyond
the batch axis, the expression collapses all of it to one scalar
per example. The notebook's cell 18 carries the identical line.
Effect on recorded results: none. The expression sits in the
function the run died inside (see blast radius below); the probe
was never fit and no feature matrix was ever written.

**2. Positional alignment of feature rows to item labels:
PRESENT in executed code.** `run_run2_fixed.py` line 424 fits the
probe on `X_tune[:len(tune_ids)]` against `y_tune` built in
`tune_ids` order, and line 457 scores `Xp[:300]` against the 300
race items in `race_ids` order. No id join exists anywhere in the
feature path. The records files are two-form and item-major,
verified on disk: `scale_tune_records.jsonl` holds 408 records
whose ids run `newsclippings:train:35639:native`,
`newsclippings:train:35639:binary`, `newsclippings:train:18361:native`,
and so on, so the first 204 example rows are the first 102 items
in both forms, paired positionally with 204 item labels; the
probe file's first 300 rows are its first 150 items in both
forms, paired with 300 item scores. The only guards are
greater-than-or-equal count asserts (lines 413-414, 421, 456),
which a misaligned superset passes. The runner's own note at
lines 404-407 records that the mapping follows file order. The
notebook's cells 18-19 carry the identical slices. Effect on
recorded results: none; the fit never ran (below).

**3. matched_coverage selecting the highest failure risk:
PRESENT in executed code.** `run_run2_fixed.py` lines 459-472:
`order = np.argsort(-score)` sorts descending, and
`decided_idx = order[:k]` takes the first k, the highest scores,
as the decided set. All three scores it is applied to are
failure-risk oriented (lines 447-453: the disagreement magnitude,
1 minus p_sufficient, and the probe's failure probability), so
the curve decides the riskiest items first and abstains on the
safest, the reverse of the registered intent. The comment on
line 460 says "abstain on highest scores first", the opposite of
what the code does. The notebook's cell 19 carries the identical
function. Effect on recorded results: none; the function never
ran (below).

## Blast radius, verified from the capture

Run 2 (the sufficiency race) is the only executed path carrying
these functions, and it produced no output of any kind. Attempt 4,
the last, was still inside `readout_features` when the pod died:
the pulled log `run2_fixed3.log` is forward-pass warnings to its
end, with no feature-shapes line, and the capture inventory holds
no `X_probe.npy` and no `sufficiency-race-results.json`. Attempts
1 to 3 stopped earlier (a name error, a count assert, and a stop
for the refit-set correction). So all three defects are present
in code that executed, and none of them reached a number: the
flattening expression ran on forward passes whose outputs were
never returned, and the alignment and coverage code downstream
of it never executed at all.

Run 1 (the loop test, the day's only scored pod verdict) carries
none of the three classes. `run_run1_score.py` joins every read
by item id (`ITEM_BY_ID`, dict lookups throughout, the gate
asserts at its lines 295-296), and `audit_scorer.py`, which its
verdicts run through, builds per-arm dicts keyed by id
(`load_preds`, lines 30-36) and takes verdicts per item id. No
readout features, no coverage curve, no positional slice exists
in that path. Run 3 (the W1 retrain) ran `train_mmf.py`
unmodified and contains no race or gate code.

## Regression tests

`test_m2_regressions.py` beside this file extracts
`matched_coverage` verbatim from the executed runner (ast
extraction, with an assert that the reviewed expression is
present) and runs the reviewer's two-item case against it:
risks [0.9, 0.1], first item wrong, second correct, coverage 0.5.
The extracted logic returns decided accuracy 0.0, selective risk
1.0, lost_correct 1: the case fails on the old code, as the
reviewer requires. The corrected implementation beside it
(decide the lowest risks first; coverage reported from the final
decided mask after any later stage's mask) returns accuracy 1.0,
risk 0.0, lost_correct 0, and its reported coverage moves when a
later mask is applied. The file also reproduces the flattening
expression on a synthetic (2, 3, 4) activation (old output shape
(2,), one scalar per example; corrected pooling over the marker
axis only, shape (2, 4)) and the positional slice on a synthetic
two-form roster (2 of 3 rows paired with the wrong items' labels;
the id join on the declared form pairs all 3 correctly). Full
output in `test_output.txt`: every corrected implementation
passes, every defect reproduces.

## What this does and does not settle

Settled: the executed race code is the notebook code in these
three respects; no recorded result from 2026-11-29 depends on
any of the three defects; the race must not be rerun until the
corrected implementations replace the extracted ones in the
runner. Not settled: whether any earlier, unpulled version of
the race code differed (no earlier runner survives on this VM),
and the separate question of the executed Run 2 judging rows
themselves, whose prediction files were pulled and are scored by
the id-keyed path, not by the defective functions.

## Checker

Checker: this agent run (Muse subagent, LAYA reviewer-response
desk pass), 2026-11-29. Type: AI check. Checked: the three
defect expressions in the pulled pod runner against the
notebook's cells 18-19, line by line; the blast-radius claim
against the pulled Run 2 log tail and the capture inventory
(no X_probe.npy, no race results file); the regression test
output in test_output.txt against the reviewer's two-item case
(old logic accuracy 0.0 and risk 1.0; corrected accuracy 1.0,
risk 0.0, final-mask coverage reported). Artifact signed off:
reviewer_m2/M2_EXECUTED_CODE_CHECK.md with its test file and
output.
