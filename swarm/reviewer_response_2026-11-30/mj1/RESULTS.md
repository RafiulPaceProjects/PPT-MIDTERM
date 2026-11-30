# MJ1: the winner's ranking read on the clean confirmation 300

Second-round referee item MJ1. The recorded validation read of
0.9302 was computed on all 1,000 MMFakeBench validation items,
including the 490 the winner trained on, and the registration
calls it a held-out read. This pass recomputes the same quantity
on the confirmation 300 only: the validation items in no
development roster (train 490, tune 105, calib 105), taken from
the stored file's partition column, whose counts match the M1
exposure ledger's roster computation exactly.

## Result

Confirmation 300, macro one-vs-rest AUC of the stored choice
probabilities: **0.8387**, DeLong 95 percent interval
**0.8044 to 0.8731** (SE 0.0175). Per class:

| Class | AUC | DeLong 95% interval | Positives |
|---|---|---|---|
| mismatch | 0.7525 | 0.6961 to 0.8088 | 90 |
| original | 0.7864 | 0.7333 to 0.8396 | 90 |
| textual_veracity_distortion | 0.9284 | 0.8920 to 0.9649 | 90 |
| visual_veracity_distortion | 0.8876 | 0.8140 to 0.9611 | 30 |

## Reproduction gates (checked first, both pass)

- Full 1,000 items, same script, same definition: macro AUC
  0.9302, the corrected recorded value. (Averaging the rounded
  per-class values gives 0.9303, the original rounding-order
  error.)
- Confirmation accuracy from the same slice: 0.6067, the M1
  ledger's value.

## What it does to the two-cluster argument

The registration places the 0.70 line "in the empty stretch
between the two observed clusters (0.5437 to 0.8372)". Restated
on clean reads only, the winner's validation anchor is no longer
0.9302, which is retired as a held-out read because it includes
the 490 training items; the clean anchors are 0.8387 on the
confirmation 300 (this pass, interval 0.8044 to 0.8731, entirely
above the line) and the already-clean 0.8372 on the test set.
The confirmation read therefore does not fall between 0.5437
and 0.70, the referee's condition for withdrawing the stretch is
not triggered, and the stretch between the NewsCLIPpings
cluster's top (0.5437) and the winner's clean reads still
contains the 0.70 line with room on both sides. The two-cluster
argument survives the restatement, at the honest cost of its
upper anchor dropping from 0.9302 to about 0.84.

## Method notes

Definition identical to the autopsy's saved recompute
(`math_audits/auc_recompute.py`): rank method with average ranks
for ties, macro mean over the four classes. Per-class intervals
are classic DeLong structural-component intervals. The macro
interval uses the DeLong-consistent influence-function
covariance of the four per-class estimators on the shared items.
Two cross-checks: a delete-one jackknife on the same slice gives
SE 0.0178 against DeLong's 0.0175, and on synthetic data matched
to this design (same class counts, similar per-class AUCs) the
estimator's mean SE was 0.0112 against a Monte Carlo empirical
SD of 0.0110 over 400 draws. An earlier draft of this script had
a sign error in the negative-item influence terms, which left
each per-class variance unchanged but corrupted the cross-class
covariances and understated the macro SE (0.0100); the simulation
caught it, and the values above are from the corrected script.

Files: `mj1_confirmation_auc.py` (script),
`mj1_confirmation_auc_out.json` (full output, including the
covariance matrix and both gates). Source:
`mainrun_artifacts/data/processed/midterm/trained_mmfakebench_val_v1/paired.predictions.jsonl`.

Checker: Muse (AI check), 2026-11-29. No human check yet.
