# Math Audit 1 of 3: the scoring math

Owner order 2026-11-29. Desk work, $0, stored files only. Every score
below was recomputed from the raw stored prediction files with fresh
code written for this audit (stdlib only, no study code imported). The
study's own audit_scorer.py was also run once, as a cross-check; the
two implementations agree on every field they share. Recompute script:
math_audits/recompute_scoring.py; raw output: math_audits/recompute_out.json.

Definitions used throughout, taken from the study's scorer code
(score_stagea.py, score_stageb.py, audit_scorer.py) and re-implemented:

- Verdict: an item is uncertain when the choice form's label and the
  noul screen disagree, that is (label = falsified) differs from
  (fake_probability >= threshold). The threshold is the pair-only
  threshold for arms P0/P3 and the evidence threshold otherwise.
- Headline accuracy = items with (label = gold AND not uncertain) / ALL
  items. Uncertain items sit in the denominator and score zero.
- Including-uncertain accuracy = items with (label = gold) / ALL items,
  the gate ignored (the forced read).
- Paired resampling interval: per-item correctness differences,
  10,000 resamples with replacement, seed 20261122, percentile
  interval at sorted positions 250 and 9750.
- Macro-F1 (MMFakeBench): per-class F1 from the confusion matrix
  (precision and recall per class, zero-division read as 0), averaged
  over the four classes (metrics.py).
- AUC: Mann-Whitney with tie credit 0.5, positive class = falsified
  (probe) or gold not original (MMFakeBench).
- ECE: 10 equal-width bins over the score. The study carries two
  implementations (int(p*10) binning in score_noul.py; [low, high)
  range binning in metrics.py). On every stored read tested here the
  two agree to 4 decimals; equal-mass binning does not (see Flag 3).

## Variable table

| Variable | Value | Lives in | Produced by |
|---|---|---|---|
| THR_A (Stage A thresholds) | 0.5 / 0.5 | audit_scorer.py, score_stagea.py | registered native scoring |
| THR_B pair_only | 0.5456 | v2_probe/stageb_calib_fit.json | Amendment 6B.2 fit on preds_calib_stageb.jsonl |
| THR_B evidence | 0.52 | v2_probe/stageb_calib_fit.json | same fit |
| THR_B temperatures | 0.0328 / 0.03 | v2_probe/stageb_calib_fit.json | same fit (not used by the verdict math) |
| THR_W pair / evidence | 0.5849 / 0.2981 | v2_probe/wiki_calib_fit.json | Arm W AM6 fit on preds_calib_wiki.jsonl |
| Resampling seed | 20261122 | all scorers | registered |
| Resamples, probe deltas | 10,000 | audit_scorer.py boot_delta | registered |
| Resamples, drill deltas | 2,000 | v2_probe/drill_score2.py paired_delta_ci | see Flag 5 |
| Phase 3 frozen T | 2.4616928358645493 | runs/noul_drilldown/mmf/frozen_phase3.json | fitted on the tune capture, frozen before judging |
| Phase 3 frozen tau | 0.65 | same file | same |
| CAL-1 choice temperature | 8.4214 | runs/full_soft_ce_735_calibrated/calibration.json | fitted on the 210-item calib split |
| Probe items | 300 (152 pristine, 148 falsified) | v2_probe/probe_items.jsonl | frozen probe |
| MMF test read | 9,999 usable of 10,000 (1 error) | trained_mmfakebench_test_v1/paired.metrics.json | test scored once, closed |
| Gate margin knob | 0.20 | score_stageb.py EvidenceGate modes | registered |

## Recompute table (stored vs recomputed)

### Probe arms, native scorings (headline / including-uncertain / n uncertain)

| Read | Stored | Recomputed | Match |
|---|---|---|---|
| Stage A P0 (THR_A) | 0.4300 / 0.5133 / 44 | 0.4300 / 0.5133 / 44 | exact |
| Stage A P1A | 0.4500 / 0.5300 / 56 | 0.4500 / 0.5300 / 56 | exact |
| Stage A P2A | 0.4500 / 0.5300 / 56 | 0.4500 / 0.5300 / 56 | exact |
| Stage A P1B | 0.3800 / 0.5067 / 80 | 0.3800 / 0.5067 / 80 | exact |
| Stage B P0 (THR_B) | 0.2533 / 0.5167 / 155 | 0.2533 / 0.5167 / 155 | exact |
| Stage B P1A | 0.5000 / 0.5133 / 6 | 0.5000 / 0.5133 / 6 | exact |
| Stage B P2A | 0.5000 / 0.5133 / 6 | 0.5000 / 0.5133 / 6 | exact |
| Stage B P1B | 0.5067 / 0.5067 / 0 | 0.5067 / 0.5067 / 0 | exact |
| Stage A P0 under THR_B | 0.0833 / 0.5133 / 256 | 0.0833 / 0.5133 / 256 | exact |
| Stage A P1A under THR_B | 0.0633 / 0.5300 / 273 | 0.0633 / 0.5300 / 273 | exact |

### Probe deltas (paired resampling, 10,000, seed 20261122)

| Delta | Stored | Recomputed | Match |
|---|---|---|---|
| A P1A minus P0 | +0.0200 [-0.0267, +0.0667] | same | exact |
| A P2A minus P0 | +0.0200 [-0.0267, +0.0667] | same | exact |
| A P1B minus P0 | -0.0500 [-0.1000, -0.0033] | same | exact |
| B P1A minus P0 | +0.2467 [+0.2000, +0.2967] | same | exact |
| B P2A minus P0 | +0.2467 [+0.2000, +0.2967] | same | exact |
| B P1B minus P0 | +0.2533 [+0.2067, +0.3033] | same | exact |
| Cross-stage P1A, as stored (F2 path) | +0.4367 [+0.3800, +0.4933] | same | exact |
| Cross-stage P0, as stored (F2 path) | +0.1700 [+0.1267, +0.2167] | same | exact |
| Cross-stage P1A, corrected | +0.0500 [-0.0533, +0.1533] | same | exact |
| Cross-stage P0, corrected | -0.1767 [-0.2667, -0.0833] | same | exact |

### Scale probe (Amendment 15) and Arm W

| Read | Stored | Recomputed | Match |
|---|---|---|---|
| Scale probe headline | 0.0467 (14/300) | 0.0467 | exact |
| Scale probe including-uncertain | 0.5000 (150/300) | 0.5000 | exact |
| Scale probe uncertain | 274 | 274 | exact |
| Scale probe per-class headline | pristine 0.0132, falsified 0.0811 | same | exact |
| Stage A P0 per-class headline | pristine 0.0000, falsified 0.8716 | same | exact |
| Scale minus Stage A delta | -0.3833 [-0.4433, -0.3267] | same | exact |
| Arm W fitted delta P1A minus P0 | -0.0500 [-0.1167, +0.0200] | same | exact |
| Arm W plain delta P1A minus P0 | +0.0267 [-0.0500, +0.1067] | same | exact |
| Arm W fitted P0 / P1A headline | 0.4933 / 0.4433 | same | exact |
| Arm W plain P0 / P1A headline | 0.4867 / 0.5133 | same | exact |

### noul grid (AUC / raw ECE), gated selective risk

| Read | Stored | Recomputed | Match |
|---|---|---|---|
| Stage A pair-only | 0.5911 / 0.0131 | same | exact |
| Stage A evidence | 0.5819 / 0.0542 | same | exact |
| Stage B pair-only | 0.5917 / 0.0182 | same | exact |
| Stage B evidence | 0.5798 / 0.0425 | same | exact |
| Gate fire rate, both stages | 1.0 | 1.0 | exact |
| Gated selective risk, Stage A | 0.4559 (93 wrong of 204 decided) | 0.4559 (93 of 204) | exact |
| Gated selective risk, Stage B | 0.4798 (83 wrong of 173 decided) | 0.4798 (83 of 173) | exact |

### MMFakeBench (paired prediction files, metrics.py formulas)

| Read | Stored | Recomputed | Match |
|---|---|---|---|
| Val winner accuracy | 0.7690 | 0.7690 | exact |
| Val winner macro-F1 | 0.7571 | 0.7571 | exact |
| Val winner noul AUC / acc / ECE | 0.6932 / 0.5930 / 0.3351 | same | exact |
| Val baseline macro-F1 | 0.2079 | 0.2079 | exact |
| Test winner accuracy | 0.6130 | 0.6130 (6130 of 9999 = 0.6130) | exact |
| Test winner macro-F1 | 0.6020 | 0.6020 | exact |
| Test baseline macro-F1 (ablation paired file) | 0.2037 | 0.2037 | exact |
| Test delta | +0.3983 [0.3853, 0.4108] | point +0.3983 from the two files | point exact; interval not recomputed (see Good list note) |
| NewsCLIPpings val trained acc | 0.5104 (n 7024) | 0.5104 | exact |
| NewsCLIPpings val baseline acc | 0.5141 (n 7024) | 0.5141 | exact |
| VERITE val baseline / trained | 0.3467 / 0.3506 (n 1001) | same | exact |
| VERITE held-out 200: BASE / TRANSFER / EVIDENCE / ADAPTED | 0.285 / 0.320 / 0.325 / 0.330 | same | exact |

### CAL-1 (winner choice probabilities, MMFakeBench val, n 1000)

| Read | Stored | Recomputed | Match |
|---|---|---|---|
| Calib in-sample ECE, raw to T 8.4214 | 0.2664 to 0.0865 | calibration.json holds 0.26643 / 0.08651 | exact |
| Held-out raw ECE | 0.1056 (finding) | 0.1060 (both binnings; metrics.py stored value also 0.1060) | BREAK, see Flag 3 |
| Held-out ECE at T 8.4214 | 0.3955 | 0.3955 | exact |
| Split-half fitted T (full-val fit) | 1.65 (1.6) | 1.65 (1.6) | exact |
| Split-half B raw to fitted ECE | 0.0994 to 0.021 | 0.0994 to 0.0210 | exact |

### MMFakeBench Phase 3 (confirmation 300, validation only)

| Read | Stored | Recomputed | Match |
|---|---|---|---|
| Choice accuracy | 0.5667 | 0.5667 | exact |
| Choice macro-F1 | 0.5292 | 0.5292 | exact |
| Per-class recalls | 0.4333 / 0.8667 / 0.4000 / 0.4556 | same | exact |
| Prediction spread | 75 / 105 / 33 / 87 | same | exact |
| noul AUC | 0.8730 | 0.8730 on the capture score with frozen T; 0.8775 on the preds-file score | SETTLED, see Flag 1 |
| noul accuracy at frozen tau 0.65 | 0.7967 | 0.7967 on the same capture score | exact |
| noul alpha at frozen tau | 0.2556 | 0.2556 on the same capture score | exact |
| noul ECE | 0.0713 | 0.0713 on the same capture score | exact |
| noul accuracy at 0.5 | 0.8033 (in the same stored JSON) | 0.8033 | exact |

### G12 confirmation screen (base model, same 300 items, drill_score2 path)

| Variant | Stored AUC / raw acc / delta [CI] | Recomputed | Match |
|---|---|---|---|
| W0 control | 0.4308 / 0.5667 / 0 | same | exact |
| W1 | 0.5744 / 0.4133 / -0.1533 [-0.2433, -0.0633] | same | exact |
| W2 | 0.5650 / 0.3800 / -0.1867 [-0.2833, -0.0900] | same | exact |
| W3 | 0.5685 / 0.3600 / -0.2067 [-0.3067, -0.1100] | same | exact |
| W4 | 0.5594 / 0.4400 / -0.1267 [-0.2267, -0.0300] | same | exact |
| W5 | 0.5657 / 0.3633 / -0.2033 [-0.3033, -0.1067] | same | exact |

## Flags, with four-step arguments

### Flag 1 (medium): the Phase 3 noul dispute is a score-provenance mix-up. Settled.

1. Claim as recorded: phase3_noul_eval.json stores AUC 0.8730 and
   accuracy 0.7967 at the frozen point (T 2.4617, tau 0.65). A later
   recompute reported AUC 0.8775 and accuracy 0.8033, mechanism
   unidentified, and the registry flagged the read DISPUTED.
2. Recomputation: two different stored score variables exist for the
   same 300 items. The capture file (capture_val_S.jsonl) holds the
   wording logits; the frozen eval path (drill_score2) scores
   sigmoid(gap / T). On that score I reproduce every stored number to
   the digit: AUC 0.8730, accuracy at tau 0.7967, accuracy at 0.5
   0.8033, alpha at tau 0.2556, alpha at 0.5 0.4778, ECE 0.0713. On
   the preds file's fake_probability column (preds_val_S.jsonl, the
   judge pipeline's own noul read, a separate pass over the same
   items) I get AUC 0.8775, accuracy at tau 0.8000, alpha at tau
   0.3889, ECE 0.1044. A third candidate score, 1 minus P(original)
   from the choice form, gives AUC 0.7812 and matches nothing.
3. Mechanism: the two noul reads are different measurements, not two
   arithmetics of one measurement. Item val:0 carries capture p_T1
   0.8789 and preds fake_probability 0.8623. The earlier recompute
   took its AUC from the preds column (0.8775) and its accuracy from
   the 0.5 threshold (0.8033, a number the stored JSON itself carries
   as acc_at_0.5), then compared the pair against the frozen-point
   registered pair (0.8730 at tau 0.65). No arithmetic error exists on
   either side; the comparison mixed score variable and threshold.
4. Consequence: the DISPUTED flag can close. The registered Phase 3
   numbers are exactly reproducible from capture_val_S.jsonl plus
   frozen_phase3.json. The verdict resting on them (the fine-tune
   carries the discrimination, AUC 0.8730 against the base W0 0.4308)
   holds under either score (0.8775 on the other). What must change is
   citation practice: any Phase 3 noul number quoted in paper two
   must name its score variable and threshold, because alpha at tau
   moves 0.2556 to 0.3889 across the two stored scores.

### Flag 2 (medium): the leakage ceiling 0.9150 is mislabelled in the final record and cannot be recomputed from stored files.

1. Claim as recorded: LAYA_FINAL_RECORD.md states a rule using only
   the source metadata fields (text_source, image_source) scores
   0.9150 macro-F1 on the MMFakeBench tune split, recorded as the
   leakage ceiling. The reconciliation file
   (paperorchestra_input/RECONCILIATION_2026-11-22.md) records a
   different claim for the same number: source-metadata rule accuracy
   0.9150, macro-F1 0.8510, on the official test split, ceiling
   0.9500, marked repo-claimed.
2. Recomputation: I rebuilt the rule (majority label per
   (text_source, image_source) pair) from the stored raw val
   annotations and the grouped split. The pairs are near-pure (13 of
   14 label-pure over 1,000 val items). In-sample rule scores:
   all-val accuracy 0.9500, macro-F1 0.8974; development 700: 0.9600 /
   0.9405; confirmation 300: 0.9533 / 0.9059; tune partition (105):
   0.9810 / 0.9692; cross-fitted development to confirmation: 0.9267 /
   0.8981. No variant produces 0.9150 as a macro-F1. The all-val rule
   accuracy 0.9500 does reproduce the repo's stated ceiling exactly.
3. Mechanism: the probable chain is that the repo computed accuracy
   0.9150 for the rule on the test annotations (whose per-item source
   fields are not in the stored files on this VM) and a val ceiling of
   0.9500, and the final record then attached the 0.9150 figure to the
   wrong metric and the wrong split. This mechanism is consistent
   with every stored artifact but is not provable from them.
4. Consequence: the sentence in the final record should not be cited
   as written. The conclusion it supports (source fields are banned
   from model inputs because a metadata-only rule nearly saturates
   the labels) stands on the verified pair purity and on the val
   recompute above, so no verdict falls. The exact correction test is
   in the Should Be Tested list.

### Flag 3 (low): CAL-1 held-out raw ECE reads 0.1056 in the finding, 0.1060 everywhere the stored files can speak.

1. Claim as recorded: CALIBRATION_FINDING_2026-11-22.md and the final
   record give the winner's held-out raw ECE as 0.1056, worsening to
   0.3955 at the calib-fitted temperature.
2. Recomputation: from the stored val prediction file I get raw ECE
   0.1060 under both of the study's binnings, and the study's own
   metrics file for the same predictions stores 0.1060
   (ece_10 0.1060238). Renormalising the stored probabilities changes
   nothing. Equal-mass binning gives 0.1048, also not 0.1056. The
   temperature side reproduces exactly (0.3955), and the split-half
   repair reproduces exactly (T 1.65; half B 0.0994 to 0.0210).
3. Mechanism: none identifiable from stored files. The stored
   probabilities are rounded to 4 decimals; the finding was computed
   on the pod, plausibly from full-precision outputs. The size of the
   break (0.0004) is consistent with rounding at bin edges, but the
   split-half read reproducing exactly from the same rounded file
   means rounding is a candidate, not a proof.
4. Consequence: no verdict moves (0.1056 and 0.1060 sit on the same
   side of the 0.15 bar by a wide margin, and the damage figure 0.3955
   is exact). The finding's fourth decimal should be corrected to
   0.1060 or footnoted as computed pre-rounding. Exact test in the
   Should Be Tested list.

### Flag 4 (low): the word headline hides its denominator; a decided-only reading changes every probe number.

1. Claim as recorded: probe results are reported as headline accuracy
   (0.4300 Stage A P0; 0.0467 scale probe) beside including-uncertain
   accuracy. Nothing in the name says which items sit in the
   denominator.
2. Recomputation: the headline denominator is all 300 items with
   uncertain scored wrong. The decided-only accuracy (the G8 coverage
   table's acc_among_decided) is a different number: Stage A P0
   0.5039 (129 of 256 decided), Stage B P1A 0.5102 (150 of 294),
   Stage B P0 0.5241 (76 of 145), scale probe 0.5385 (14 of 26). The
   leg-2 tie-out also verifies in counts: Stage A P0 forced-correct
   154, headline-correct 129, so arbitration destroyed exactly 25
   correct labels, as the L0 read states.
3. Mechanism: the naming is inherited from v1 abstention accounting,
   where headline deliberately punishes abstention. The math is
   consistent in every scorer; only the label is ambiguous.
4. Consequence: any reader (or reviewer, or future swarm pass) who
   assumes the common decided-only meaning will misread the probe by
   up to 49 points on the scale probe. Paper two should print the
   denominator beside the word headline at first use, and the
   decided-only column should travel with it.

### Flag 5 (low): two resampling conventions coexist, and the drill intervals use a quarter of the resamples.

1. Claim as recorded: registered deltas carry 95 percent intervals
   from paired resampling. The probe deltas use 10,000 resamples, one
   continuing seeded stream per stage, percentile positions 250 and
   9750 (audit_scorer.boot_delta).
2. Recomputation: the drill path (drill_score2.paired_delta_ci, used
   for G12 and the Phase 3 family) uses 2,000 resamples, a fresh
   Random(20261122) inside every call (so every variant's interval is
   built from the identical index sequences), and percentile
   positions int(0.025 x 2000) = 50 and int(0.975 x 2000) = 1950.
   Under its own convention the G12 intervals reproduce to the digit
   (table above).
3. Mechanism: the drill scorer was written for the wording screens,
   where 2,000 resamples were the local habit; the probe scorer was
   written later to the registered 10,000. Neither is wrong; they are
   different instruments sharing one name in the record.
4. Consequence: interval widths are not comparable across the two
   families at face value (2,000-resample percentile tails are
   noisier). Any table in paper two that places a probe delta beside
   a drill delta should footnote the resample counts, or the drill
   intervals should be rerun at 10,000 from the stored captures, which
   costs minutes and no judging.

### Flag 6 (low): three registered numbers are receipt-only on this VM; their per-item files are not stored here.

1. Claim as recorded: winner tune macro-F1 0.7389 (selection claim);
   the Run 1 session pass-1 headline 0.0433 (the gate failure);
   noul_report.json's Stage B calibrated-ECE column.
2. Recomputation: the winner's result.json carries tune_macro_f1
   0.7389308060360692, tune accuracy 0.7429 (78 of 105), and per-class
   recalls (21/32, 31/32, 7/10, 19/31) whose correct counts sum to
   exactly 78, on the same 105-item tune partition the paired metrics
   file uses. Internally consistent, but no per-item tune prediction
   file for the winner run exists on this VM, so the macro-F1 cannot
   be recomputed from predictions here. The session headline 0.0433
   exists only in the pod capture reported to chat; hub_transfer/run1
   holds the session's inputs, not its output predictions. The stored
   noul_report.json has ece_calib_temp null for both Stage B cells,
   meaning the report was generated without the calib fit argument;
   no record claim rests on that column, but the file invites a
   reader to believe a calibrated ECE was computed for Stage B.
3. Mechanism: per-item outputs lived on pods; receipts and summaries
   were pulled, full prediction files were not, for these three.
4. Consequence: the winner-selection claim and the gate-failure claim
   each rest on a single receipt. Both are plausible and internally
   consistent; neither is independently recomputable until the files
   named in the Should Be Tested list are pulled.

## Parts whose math is GOOD (verified to the digit)

- Every probe arm read, both stages, both threshold sets, including
  Stage A arms rescored under Stage B thresholds.
- Every within-stage probe delta with its interval (six of six).
- The corrected cross-stage P1A delta +0.0500 [-0.0533, +0.1533], and
  the as-stored F2 value +0.4367 it replaced; the F2 mechanism (Stage A
  rows forced through the Stage B verdict via a mutated global) is
  confirmed by reproducing both numbers from their own code paths.
- The Amendment 15 scale probe: headline 0.0467, including-uncertain
  0.5000, 274 uncertain, per-class reads, and the delta -0.3833
  [-0.4433, -0.3267]. The NCP null rests on exact math.
- Arm W, fitted and plain, deltas and per-arm reads.
- The noul grid AUC and raw ECE, all four cells.
- The gated selective risks (0.4559, 0.4798) and the gate fire rate
  of 1.0 in both stages, rebuilt item by item from the passages.
- MMFakeBench val and test reads for the winner, the val baseline,
  and the test baseline: accuracy, macro-F1, noul AUC, noul accuracy,
  ECE, all exact, including the test n of 9,999 with 1 error row.
- CAL-1 except its raw-ECE fourth decimal: the in-sample fit numbers,
  the 0.3955 damage figure, and the whole split-half repair.
- Phase 3 choice reads and, after Flag 1, its noul reads.
- G12 in full: AUCs, raw accuracies, alphas, deltas, and intervals
  for all five variants and the control.
- VERITE val reads and all four held-out 200 reads.
- NewsCLIPpings val reads (trained 0.5104, baseline 0.5141, n 7024):
  H2's not-met verdict rests on exact math.

## Parts that SHOULD BE TESTED (exact tests)

1. Phase 3 citation test (closes Flag 1 in the paper): quote the
   Phase 3 noul line twice, once per stored score variable, in the
   supplementary table: capture score at the frozen point (AUC
   0.8730, acc 0.7967, alpha 0.2556, ECE 0.0713) and preds-column
   score at the same thresholds (AUC 0.8775, acc 0.8000, alpha
   0.3889, ECE 0.1044). No new judging; the numbers are computed in
   this audit and sit in recompute_out.json.
2. Leakage ceiling correction (Flag 2): run the majority-per-source-
   pair rule on the official MMFakeBench test annotations (which
   carry text_source and image_source) and on the 105-item tune
   partition as the record defines it; publish whichever of (test
   accuracy 0.9150, macro-F1 0.8510) and the val ceiling (accuracy
   0.9500, macro-F1 0.8974, recomputed here) the run supports, and
   correct the final record's sentence to match.
3. CAL-1 raw ECE (Flag 3): recompute the winner's val ECE from the
   full-precision probabilities in the winner run's own output
   (runs/full_soft_ce_735 on the pod image or its HF copy), before
   4-decimal rounding. If it returns 0.1056, footnote the stored-file
   value 0.1060 as the rounded-file read; if it returns 0.1060,
   correct the finding.
4. Drill intervals at registered strength (Flag 5): rerun
   drill_score2's paired_delta_ci at 10,000 resamples on the stored
   G12 and Phase 3 captures and confirm no registered verdict changes
   side; publish the rerun beside the 2,000-resample originals.
5. Winner tune predictions (Flag 6): pull the winner run's per-item
   tune predictions (or rerun the frozen winner checkpoint over the
   105 tune-partition items) and recompute macro-F1 against the
   receipt 0.7389.
6. Run 1 session predictions (Flag 6): pull the session's pass-1
   output predictions from the pod volume into v2_probe storage and
   recompute the session headline against the stored 0.0467 under the
   corrected gate, so the gate-failure record rests on a file, not a
   capture.
7. Test delta interval: the +0.3983 test delta's interval
   [0.3853, 0.4108] lives in the bundle's test_once resampling block;
   recompute it from the two stored test prediction files (winner and
   ablation paired) under the probe convention (10,000 resamples,
   seed 20261122) and confirm the endpoints.
