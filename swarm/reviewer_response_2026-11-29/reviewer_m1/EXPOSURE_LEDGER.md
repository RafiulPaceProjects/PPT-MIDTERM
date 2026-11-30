# Exposure ledger, 2026-11-29

Built for the external reviewer's M1 item, from stored files
only. Every count below was computed from the rosters named
beside it. Where a roster does not survive on this VM, the
ledger says so instead of estimating.

## MMFakeBench validation: the role map

The official validation population is 1,000 items. The grouped
split (`data/processed/protocol/mmfakebench_val_grouped_split_v1/rows.csv`,
seed 20261018, 998 source groups, no group spanning a partition,
verified by computation) divides it into a development partition
of 700 items and a confirmation partition of 300. The
development partition was carved into three rosters, which
survive at
`data/processed/protocol/mmfakebench_finetune_dev_choice_v2/`
(two records per item, class4 and binary forms):

| Role | Items | Records | Roster file |
|---|---|---|---|
| train | 490 | 980 | train.jsonl |
| tune (selection) | 105 | 210 | tune.jsonl |
| calib (temperature fit) | 105 | 210 | calib.jsonl |
| confirmation | 300 | none in dev files | rows.csv partition column |

Pairwise overlaps, computed from the item ids: train and tune 0,
train and calib 0, tune and calib 0. Union 700. The confirmation
300 appear in no development roster.

## MMFakeBench: which read used which population

| Read | Population | Note |
|---|---|---|
| Grid search and winner selection | tune 105 | the only selection surface |
| CAL-1 temperature fit | calib 105 (210 records) | calibration.json: n_calib 210, T = 8.4214 |
| CAL-1 fit-split reads | calib 105; tune 105 | ECE 0.2664 to 0.0865 on calib; 0.1941 to 0.0778 on tune |
| CAL-1 "held-out" evaluation | all 1,000 validation items | identity verified in this pass, below |
| Full-validation diagnostics | all 1,000 | winner accuracy 0.7690, macro-F1 0.7571 as recorded |
| Drill-down screen (Phase 3, MMF side) | tune and calib reused; confirmation 300 as the stricter read | disclosed in the paper's limitations |
| Winner test scoring | test, 9,999 comparable of 10,000 | scored once; see the exposure timeline |

The CAL-1 held-out identity, verified by recomputation in this
pass: applying the study's ECE implementation to the winner's
stored validation predictions
(`mainrun_artifacts/data/processed/midterm/trained_mmfakebench_val_v1/paired.predictions.jsonl`,
1,000 rows) gives raw ECE 0.1060 and, at the fitted temperature
8.4214, ECE 0.3955, the CAL-1 pair to the digit. That
population's composition is 490 train items, 105 tune, 105
calib, 300 confirmation. The winner's accuracy by partition,
computed in this pass from the same file: train 0.9306 (490),
tune 0.6381 (105), calib 0.6095 (105), confirmation 0.6067
(300), all 0.7690 (1,000). The only slice of the 1,000 that the
winner neither trained on, nor was selected on, nor had its
temperature fitted on is the confirmation 300, and on that slice
alone the CAL-1 read is raw ECE 0.2143 moving to 0.2506 at the
fitted temperature: the harm direction survives on the clean
slice, at about an eighth of the recorded size (0.0363 against
0.2895).

October baseline work also read the full validation population
(the study's own saved-results audit calls those reads
"full-validation post-hoc predictions, not pristine confirmation
estimates", and its October documents call a 300-row validation
population "exposed"). The confirmation 300 are therefore
disjoint from the November winner's training, selection, and
fitting, verified by roster, but they are not unread before
November.

## MMFakeBench test: the exposure timeline

Stated separately from the winner's scoring, as the reviewer's
M1 requires.

1. Before 2026-10-25, on a date the surviving record does not
   fix: the official test split was inspected in earlier
   workspace work, and a legacy text-only test artifact exists
   without a pinned revision. Both facts are stated in the
   October report's own text
   (`reports/baseline/MMFAKEBENCH_TEST_ABLATION_2026-10-25.md`).
2. 2026-10-25: a modality ablation was declared before any
   test-split inference in that protocol, then run: the base
   checkpoint (thaitea/laya-vision at f2fe3c1, pretrained, no
   fine-tuning) was read over all 10,000 test rows in two routes
   (image plus text; text only), as a declared post-hoc
   diagnostic whose numbers were barred from selection of
   prompts, thresholds, checkpoints, or wording. Its paired
   predictions survive
   (`mainrun_artifacts/data/reports/ablation_test_paired.predictions.jsonl`)
   and serve as the baseline file in the paired test reads. The
   preflight found 9,999 decodable rows of 10,000 (test:3824
   fails to decode), the same row the winner's read later
   dropped.
3. November, the main run: the fine-tuned winner was scored on
   the test split exactly once (9,999 comparable rows, macro-F1
   0.6020 against the baseline's 0.2037 on the same rows).

So the winner's single scoring stands exactly as recorded, and
the population claim does not: the test split was read in full,
on the base checkpoint, a month before the winner existed, under
a diagnostic registration with a selection ban. Any wording of
the form "the test set was read once" is true only of the
winner's scoring run.

## NewsCLIPpings: roles at the level the files support

- Part I trained arm: 2,001 train items; its reads and the
  baseline's sit on the validation population (7,024 rows in the
  October closeout; the November comparison reads accuracy
  0.5104 trained against 0.5141 baseline). The 2,001-item roster
  does not survive as a standalone file on this VM.
- Scale probe (Amendment 15): 10,040 train items drawn from the
  train split, with 204 tune items held out from that pool. The
  tune roster survives (`scale_tune_items.jsonl`, 204 items, ids
  `newsclippings:train:*`). The probe population is 300 items
  from the validation split (roster survives: `probe_items.jsonl`,
  ids `newsclippings:val:*`). Train-split and validation-split
  ids are disjoint by the source splits' construction, so the
  probe is disjoint from both training pools at split level.
- NewsCLIPpings pack calibration gate: temperatures fitted on
  the pack's own calibration split, held-out ECE read 0.0127
  against 0.0120 raw. That pack's calib roster does not survive
  on this VM, so the fit/eval disjointness of this pair is
  recorded, not item-verified (flagged wording 8 below).

## VERITE: roles at the level the files support

- Local extraction: 1,001 rows of the official 1,000-item
  dataset. A group-aware split (seed 20261122) froze a held-out
  200 (65 true, 65 miscaptioned, 70 out-of-context). The roster
  survives as the item ids in the four arms' held-out prediction
  files (`v2_probe/verite_out/preds_*.jsonl`, 200 ids each).
- The remaining 801 rows are the train and tune side. The
  adapted arm trained on that side, its step budget (245 over
  490) selected on a train-side tune carve. The tune carve's own
  roster does not survive separately.
- Amendment 14 full-set reads cover all 1,001 rows, of which
  801 are the adapted arm's train and tune side; the paper
  itself discloses that inflation, and the clean read stays the
  held-out 200 at 0.330.
- The Phase 3 drill's VERITE read uses the same frozen held-out
  200, as recorded.

## Held-out wordings the ledger contradicts or qualifies

Flagged: 8. Paper citations are to `finals/paper/draft/paper.tex`
(the v0.5.0 text is identical at these lines).

CONTRADICTED (1):

1. `LAYA_FINAL_RECORD.md` section 2.3: the CAL-1 temperature was
   applied to "the winner's held-out validation predictions,
   which were never used for fitting or selection". Of the 1,000
   items in that read, 490 were used for training the winner,
   105 for selecting it, and 105 for fitting the temperature
   itself. Only the 300 confirmation items were used for none
   of the three.

QUALIFIED (6): the CAL-1 harm claim's direction survives on the
disjoint slice and its recorded size does not; every wording
that calls the full-validation read "held-out" without naming
its composition carries that qualification.

2. Paper line 308: "when the fitted temperature T = 8.4214 is
   applied to the held-out MMFakeBench validation split, raw
   ECE 0.1056 worsens to 0.3955". (The 0.1056 is also superseded:
   math audit 1 settled the stored value at 0.1060.)
3. Paper line 330 (Figure caption): "then severely harms
   held-out validation calibration (0.1056 to 0.3955)".
4. Paper line 631 (warnings list): the fitted temperature "moves
   held-out ECE from 0.1056 to 0.3955".
5. Paper line 58: "a calibration temperature fitted on one
   distribution can harm held-out calibration, while a
   distribution-matched fit repairs it", the summary sentence
   resting on the same read.
6. Paper line 76: "a temperature fitted on one split raises
   held-out ECE, while a split-half fit repairs it". The
   split-half repair was fitted and evaluated on halves of the
   same mixed 1,000, so the repair is a same-population result,
   which the surrounding text partly says and the word held-out
   contradicts.
7. `LAYA_FINAL_RECORD.md` claims list: "held-out ECE from
   0.1056 to 0.3955", the same read in the record's summary of
   H5.

NOT ITEM-CHECKABLE (1):

8. Paper line 282: the NewsCLIPpings pack's fitted temperatures
   "give held-out ECE 0.0127 versus raw ECE 0.0120". The pack's
   calibration and evaluation rosters do not survive on this
   VM; the wording is neither confirmed nor contradicted at
   item level.

VERIFIED AS STATED, for balance: the VERITE held-out 200
wordings (paper lines 485, 490, 504, 511, 569 and the record's
four-arm section) describe a true frozen carve disjoint from
the adapted arm's training side, with the full-set inflation
disclosed in the paper itself; the scale probe's "204 tune
items held out" (paper line 531) matches its surviving roster;
and the paper's limitations disclosure (line 624) of the
drill's tune and calibration reuse, answered by the confirmation
partition, is accurate against this ledger.

## Rosters that do not survive

The Part I NewsCLIPpings 2,001-item training roster; the
NewsCLIPpings pack's calibration roster; the VERITE tune
carve's roster; the winner's per-item tune predictions (the
0.7389 tune read is receipt-only, and its reconciliation is the
registered E1 experiment, not this ledger); and any dated
record of the pre-October test inspection beyond the October
report's two sentences about it.

## Checker

Checker: this agent run (Muse subagent, LAYA reviewer-response
desk pass), 2026-11-29. Type: AI check. Checked: the three
development rosters' item ids for the pairwise overlap counts
(all zero) and the 700-item union; the grouped split's partition
counts (700 development, 300 confirmation, no group spanning a
partition); the CAL-1 held-out identity by recomputing ECE from
the winner's stored validation predictions (raw 0.1060, at the
fitted temperature 0.3955) and the confirmation-only slice
(0.2143 to 0.2506); each flagged wording against the paper draft
and final record text at the cited lines. Artifact signed off:
reviewer_m1/EXPOSURE_LEDGER.md.
