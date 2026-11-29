# MMFakeBench re-simulation, 2026-11-29

Owner order 2026-11-29. Desk work, $0, stored files only. Script:
math_audits/mmfb_resim.py; raw output: math_audits/mmfb_resim_out.json.

Boundary, stated once and applied everywhere below: the MMFakeBench
test split was scored exactly once and is closed. Nothing here is a
retest. Every test number in this file is a recomputation or a
re-scoring of the two stored test prediction files from that single
closed read (winner:
mainrun_artifacts/data/processed/midterm/trained_mmfakebench_test_v1/
paired.predictions.jsonl; baseline: mainrun_artifacts/data/reports/
ablation_test_paired.predictions.jsonl; 9,999 paired usable items,
zero gold mismatches between the two files). No test item was judged
again, and no variant read below changes that.

Conventions: paired resampling, 10,000 resamples, seed 20261122,
percentile interval at sorted positions 250 and 9750, the study
convention of audit_scorer.py boot_delta. One named difference: the
resample draws use a numpy PCG64 stream seeded 20261122, because the
stdlib randrange stream cannot be run at n = 9,999 times 10,000
draws in reasonable time. The statistic, the seed, and the interval
positions are the study's; the draw stream is numpy's. Macro-F1 is
the metrics.py formula: per-class F1 over the four fixed classes,
zero-division read as 0, averaged.

## Task 1. The test delta intervals, computed from the stored files

Point reads, recomputed (they match math audit 1 to the digit):
winner accuracy 0.6130, macro-F1 0.6020; baseline accuracy 0.2642,
macro-F1 0.2037.

| Delta (winner minus baseline) | Point | Interval [low, high] |
|---|---|---|
| Accuracy | +0.3487 | [0.3367, 0.3605] |
| Macro-F1 | +0.3983 | [0.3853, 0.4109] |

Verification of the recorded interval: the record carries the
macro-F1 delta as +0.3983 [0.3853, 0.4108]. The recomputation
reproduces the point and the lower endpoint exactly, and the upper
endpoint at 0.4109 against the recorded 0.4108, a difference of
0.0001, one interval position's worth under a different draw stream.
The recorded interval is verified in substance: the winner's test
gain over the baseline is about 39 to 41 macro-F1 points, and the
accuracy gain, which the record did not carry an interval for, is
+0.3487 [0.3367, 0.3605].

Under the board's decision layer (decide only when the paired
interval against the baseline excludes zero, else abstain), both
test deltas read DECIDE: the winner beats the baseline on the closed
test read, on accuracy and on macro-F1. This is a re-scoring
statement about the single closed read, not a new test result.

A labelled variant re-scoring of the closed test read, under the
study verdict rule at the plain 0.5 threshold (uncertain when the
choice form, fake iff predicted label is not original, and the noul
screen, fake iff fake_probability at least 0.5, disagree):

| Read | Decided fraction | Headline acc | Decided-only acc | All-items F1 | Decided-subset F1 |
|---|---|---|---|---|---|
| Winner | 0.6374 (6,373 of 9,999) | 0.4070 | 0.6386 | 0.6020 | 0.6084 |
| Baseline | 0.8388 (8,387 of 9,999) | 0.2205 | 0.2629 | 0.2037 | 0.1876 |

## Task 2. Validation and tune re-simulation

Files: winner mainrun_artifacts/data/processed/midterm/
trained_mmfakebench_val_v1/paired.predictions.jsonl; baseline
baseline_mmfakebench_val_v1/paired.predictions.jsonl; 1,000 paired
items, zero gold mismatches.

### (a) The recorded rule (all items, no abstention; the stored
abstained field is false on every row)

| Read | Accuracy | Macro-F1 |
|---|---|---|
| Val winner | 0.7690 | 0.7571 |
| Val baseline | 0.2930 | 0.2079 |
| Tune partition winner (see the tune note) | 0.6381 | 0.6261 |
| Tune partition baseline | 0.3048 | 0.2591 |

For completeness, the confirmation partition of the same files
(300 items): winner 0.6067 / 0.5684; baseline 0.2933 / 0.2042.

### (b) Decided-only accounting beside all-items

Same verdict rule as the test variant above (choice form against
noul screen at 0.5; disagreement is uncertain). Headline accuracy
counts an item only when it is decided and correct, over all items;
including-uncertain accuracy is the recorded-rule accuracy;
decided-only accuracy and the decided-subset macro-F1 are computed
on the decided items alone.

| Read | Decided fraction | Headline acc | Including-uncertain acc | Decided-only acc | All-items F1 | Decided-subset F1 |
|---|---|---|---|---|---|---|
| Val winner | 0.650 (650 of 1,000) | 0.5080 | 0.7690 | 0.7815 | 0.7571 | 0.7675 |
| Val baseline | 0.855 (855 of 1,000) | 0.2630 | 0.2930 | 0.3076 | 0.2079 | 0.2034 |
| Tune partition winner | 0.667 (70 of 105) | 0.4286 | 0.6381 | 0.6429 | 0.6261 | 0.6040 |
| Tune partition baseline | 0.867 (91 of 105) | 0.2762 | 0.3048 | 0.3187 | 0.2591 | 0.2919 |

Reading: on validation the winner's decided items are slightly
better than its full set (decided-only accuracy 0.7815 against
0.7690; decided-subset macro-F1 0.7675 against 0.7571), at the cost
of deciding only 65 percent of items. On the tune partition the
winner's decided-subset macro-F1 (0.6040) is worse than its
all-items value (0.6261); the accounting gain is not uniform and
this file does not smooth that over.

### (c) The board's delta decision layer, applied to the paired reads

| Comparison | Delta accuracy | Delta macro-F1 | Layer verdict |
|---|---|---|---|
| Val: winner minus baseline | +0.4760 [0.4370, 0.5150] | +0.5491 [0.5131, 0.5844] | DECIDE, winner wins |
| Tune partition: winner minus baseline | +0.3333 [0.2000, 0.4667] | +0.3670 [0.2662, 0.4678] | DECIDE, winner wins |
| Test (closed read, re-scoring): winner minus baseline | +0.3487 [0.3367, 0.3605] | +0.3983 [0.3853, 0.4109] | DECIDE, winner wins |

Decided fraction and decided accuracy under the layer are the
winner's verdict-rule accounting in section (b): validation 0.650
decided at 0.7815 decided-only accuracy; tune partition 0.667
decided at 0.6429. The layer decides comparisons, not items; the
item-level decided figures are reported beside it so a reader can
see both at once.

### The tune note: two different tune reads, only one is a receipt

The registered winner tune read, macro-F1 0.7389 with accuracy
0.7429 (78 of 105), lives only in the training run's result.json
(mainrun_artifacts/runs/full_soft_ce_735/result.json). It is
internally consistent (its per-class recalls sum to exactly 78
correct), but no per-item prediction file that produces it exists
on this VM. It stays RECEIPT-ONLY: named, not re-simulated, not
estimated.

The tune rows in the tables above are a different read: the
105 tune-partition items inside the paired validation files, a
separate paired-branch pass with its own run id. That pass reads
0.6381 / 0.6261 for the winner. It does not reproduce the receipt,
it does not replace it, and the gap between the two (0.6261 against
0.7389) is recorded here as an open provenance fact, the same one
math audit 1 flagged: the winner-selection claim rests on a receipt
until the training run's per-item tune predictions are pulled.

## Task 3. In what sense the accuracy can be better, and in what sense it cannot

Can be better, without any new judging:

1. The uncertainty around the win is now stated, and it is tight.
   The test macro-F1 gain is +0.3983 with interval [0.3853, 0.4109]
   and the accuracy gain is +0.3487 [0.3367, 0.3605]. Before this
   re-simulation the accuracy delta carried no interval at all.
   A claim with a verified interval is a better claim than the
   same point value without one.
2. The accounting can be restated honestly, and on validation the
   restatement helps: decided-only accuracy 0.7815 and
   decided-subset macro-F1 0.7675, against the all-items 0.7690
   and 0.7571, with the price printed beside it (decided fraction
   0.650). On the closed test read the same restatement gives
   decided-only accuracy 0.6386 against 0.6130, at a decided
   fraction of 0.6374. These are re-scorings of stored predictions,
   and on the tune partition the restatement goes the other way
   (0.6040 against 0.6261), which is also printed.
3. The decision layer turns the paired reads into verdicts with a
   rule: DECIDE on validation, on the tune partition, and on the
   closed test read, because every interval excludes zero. The
   gain is in what can be claimed, not in the scores.

Cannot be better, without a new registered run:

1. The closed test point values do not move. Accuracy 0.6130 and
   macro-F1 0.6020 are properties of the single stored read.
   Re-scoring can re-account them; it cannot raise them. Any
   higher test number requires judging test items again, which
   the closure forbids outside a new registered run (the seed
   variance routes drafted 2026-11-24, unregistered, unrun).
2. The receipt-only tune read cannot be promoted. Until the
   training run's per-item tune predictions exist on this VM,
   0.7389 is a consistent receipt, not a verified read, and no
   re-simulation of other files closes that gap.
3. Interval width is set by the stored items. Resampling the same
   9,999 paired items again cannot narrow the interval further in
   any honest sense; a narrower interval needs more judged items,
   which on the test split means a new run, and on other splits
   means the validation and tune reads already reported here.
