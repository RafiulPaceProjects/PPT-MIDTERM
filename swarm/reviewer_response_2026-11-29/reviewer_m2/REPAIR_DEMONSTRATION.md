# M2 repair demonstration: the repairs live in the research code itself

Date: 2026-11-29. Scope: reviewer requirement from the latest pass (through commit 7660654). The M2 desk pass showed the three race defects in the executed code and proved corrected logic beside it. This job puts the repairs into copies of the actual research code, runs the regression cases against the repaired files' own functions, and exercises the repaired stages on the stored judging outputs.

## What was repaired, and where

Originals are untouched. Repaired copies sit beside them.

1. Pod runner. Original: `pod_capture_2026-11-29/run_run2_fixed.py`, sha256 c720db16b4a5ef7e88f173c1df10c5f05797ebee009aa4d394f5395306e207aa. Repaired: `run_run2_fixed_repaired.py`, sha256 37705ec56d6d5dadcdca2d973b63e2adad02a0624209c9e8081f8d8c6309a0ba, placed in `reviewer_m2/`, beside the original in `pod_capture_2026-11-29/`, and in the repo under `swarm/pod_capture_2026-11-29/` and `swarm/reviewer_response_2026-11-29/reviewer_m2/`. The repo held no copy of the runner before this job; it has one now, as a repaired pair with this document.
2. Colab notebook. Original: `swarm_tests/colab/LAYA_Colab_Runs.ipynb`, sha256 b7ea1f9c99e8ca99077a76154903b0d2643bec6868fe11fdd7b61f2c762fe429. Repaired: `LAYA_Colab_Runs_REPAIRED.ipynb`, sha256 72c7e7672afe08ea0cc6fec6a2347a1bed8b1789e01895660f75758586f18303, beside the original and in the repo under `swarm/colab/`. Only cells 18 and 19 differ from the original; the other 25 cells are byte-identical in content.

## The repairs (each marked REPAIRED inline in the code)

1. Readout features, identity and shape. The original `readout_features` looped over `vlm_train.ItemStream`. Reading that class in the study code (laya/vlm_train.py) shows it is an endless sampling stream: it draws examples with replacement, grouped by dataset, with no roster order and no end. The original also declared an ids list it never appended to, and collapsed the forward's act output to one scalar per draw with `.mean(dim=1)`. The repair makes one deterministic pass over the records in file order, builds each example's item directly with `make_item` (fixed-seed option order, one draw per example), keeps the full act vector for the example (the act head's output row, width n_act = 2 on this model), and returns every row keyed by its record id. A `make_item` failure now raises and stops the run instead of being silently skipped.
2. The join. A new `join_features(record_ids, feats, roster_ids, form='native')` selects each roster item's choice-form record (record id `<item>:native`) and asserts the selection is exactly the roster: every item once, no duplicates, no extras. The fit and the scoring use the joined matrices. The positional slices `X_tune[:len(tune_ids)]`, `Xp[:300]`, and the sensitivity refit's two slices are gone; the sensitivity refit works on the same joined matrices.
3. matched_coverage. The score is a failure risk, so the decided set at each coverage is now the k LOWEST-risk items (`np.argsort(score)`, ascending). The original sorted descending and decided the riskiest items first, while its comment claimed the opposite. The repaired function also takes an optional final mask from a later stage and reports `actual_coverage` from the final decision mask, never from the nominal grid point alone.
4. Notebook only, disclosed separately: the results record's split string said the probe was fit on 200 tune items while the notebook's own code fits on all 204 (the owner's all-204 decision). The repaired copy's string says 204. This is a wording repair in the record the code writes, not one of the three defect classes.

Observed and not repaired, as outside the registered repair scope: the runner prints "tune pass-1 rows: N of 200" while its assertion correctly requires 204. The print text is wrong; the assertion is right. Left as found in both copies and named here.

## Demonstration against the repaired code itself

`test_m2_repair_demonstration.py` extracts the functions from the files by AST (nothing retyped) and runs 21 cases. Output: `test_m2_repair_demonstration_output.txt`. Result: PASS.

- The original runner's `matched_coverage`, extracted from the original file, decides the highest-risk item first on the two-item case (decided_acc 1.0, lost_correct 0 at coverage 0.5, having decided the risky correct item). The repaired runner's and the repaired notebook's own functions decide the lowest-risk item first (decided_acc 0.0, lost_correct 1, having decided the low-risk failure). The case separates the two directions, so the pass is not vacuous.
- Final-mask cases: with a later-stage mask keeping only the second item, the repaired functions report coverage 0.0 at nominal 0.5 (the stage's pick was removed) and 0.5 at nominal 1.0.
- `join_features` from both repaired files joins shuffled two-form records by item and form id into roster order, and raises on a duplicate form record, a missing roster item, and a feature row outside the roster.
- Shape: the original pooling expression turns a [2, 2] act tensor into shape (2,), one scalar per example; the repaired expression keeps (2, 2) with values intact (numpy replay in the test).
- The earlier M2 regression suite (`test_m2_regressions.py`, corrected logic beside extracted old logic) was rerun and still passes; output saved as `test_m2_regressions_rerun_output.txt`.

## Exercise on the stored judging outputs

`exercise_repaired_on_stored.py`, output in `exercise_repaired_on_stored_output.txt`. Inputs are the pulled files in `pod_capture_2026-11-29/run1/work/`. The pass-1 file is the race runner's own input (the runner reads `WORK / 'preds_loop_pass1.jsonl'`, arm P1).

What ran:
- Roster joins by item id hold exactly: probe pass-1 ids equal sufficiency probe ids (300 of 300); tune pass-1 ids equal sufficiency tune ids (204 of 204).
- Failure labels through the real `audit_scorer` at THR_A: 287 of the 300 probe items are pass-1 failures. The scale probe checkpoint is near collapse on these items, consistent with the recorded scale-probe null.
- The two stored-data trigger scores by the runner's own formulas, AUC by the average-rank method (this VM has no sklearn in the default python): disagreement 0.8673, sufficiency 0.3925.
- Repaired and original `matched_coverage` on the same real scores. The band component of the race rule (sufficiency decided accuracy at or above disagreement at every point from 0.25 to 0.75) reads True under the original reversed code and False under the repaired code. On real stored data the reversal was outcome-changing for that component, not cosmetic. This is a demonstration on two of the three triggers; it is not a race verdict, and none is claimed.

Where it stops, plainly: the representation-probe trigger cannot be scored from stored files. No X_probe.npy or feature file exists in the pod capture, and producing the features needs `readout_features` over the scale_probe checkpoint on a GPU. The repaired runner is the code for that run; its venue is a GPU session (NRP JupyterHub). The race's AUC-difference interval and verdict wait for that session.

## Checker block

- Checker: this agent run (reviewer-response desk pass 2, Job 6), 2026-11-29. Label: AI check.
- Checked: the repaired runner and repaired notebook against the originals (hashes above; originals verified unchanged after the repair build; only notebook cells 18 and 19 differ); the demonstration tests execute functions extracted from the repaired files themselves and reproduce the defects on the original file; the exercise joins and scores come only from the four named stored files; no race verdict is stated anywhere in this document.
- Artifact signed off: `run_run2_fixed_repaired.py`, `LAYA_Colab_Runs_REPAIRED.ipynb`, `test_m2_repair_demonstration.py` with its output, `exercise_repaired_on_stored.py` with its output, and this document.
