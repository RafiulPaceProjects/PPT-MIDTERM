# Session 2: Seed Variance Registration (2026-11-29)

Registered BEFORE any run under it. Desk work only, cost $0.
This registration is Route B of the seed variance draft of
2026-11-24 (`swarm/SEED_VARIANCE_ROUTES_DRAFT_2026-11-24.md`):
seed variance read on the validation side only. Route A, which
would read the test set once more, is NOT registered here and is
not authorised by this document. The MMFakeBench test set is
closed. It was scored exactly once. No test read is permitted
under this registration, under any outcome, for any reason.

## 1. What this run is

The v1 grid selected one winner on the MMFakeBench tune split.
The grid ran one seed. One later check at a second seed exists.
Two points cannot bound a variance, and the winner margin is
small next to the one seed gap on record (section 3). This run
adds two further seeds of the exact winner recipe, seeds 1 and
2, so the winner recipe has a three-seed read at seeds 0, 1,
and 2, all read on the same tune split. Nothing is selected,
tuned, or re-ranked by this run. It measures the spread of one
fixed recipe. That is the whole purpose.

## 2. The winner recipe, restated field by field

This is the recipe as it will be re-run. Each field names the
file it was verified from. A field that could not be verified
in a file is marked NOT VERIFIED IN FILES and is named in
section 8. No field is filled by guess.

| Field | Registered value | Verified from |
| --- | --- | --- |
| Dataset | MMFakeBench | `LAYA_FINAL_RECORD.md` section 1 |
| Arm | Full fine-tuning, vision tower frozen | `LAYA_FINAL_RECORD.md` sections 1 and 2.1 |
| Trainable parameters | 114,728,323 | `LAYA_FINAL_RECORD.md` section 1; `swarm/math_audits/KNOB_INVENTORY_MMFB_2026-11-29.md` |
| Objective | soft_ce, soft-label cross-entropy, the cross-entropy term alone | `LAYA_FINAL_RECORD.md` section 1; `swarm/math_audits/MATH_AUDIT_TRAINING_RACE.md` |
| Steps | 735 | `LAYA_FINAL_RECORD.md` section 2.1 grid |
| Batch size | 8 | `swarm/math_audits/KNOB_INVENTORY_MMFB_2026-11-29.md`; ranking registration batch note in `swarm/ranking-fix/RANKING_FIX_REGISTRATION.md` |
| Samples seen | 5,880 draws (735 steps at batch 8) | Ranking registration, amendment of 2026-11-29 (MJ3) |
| Learning rates | lr_encoder 1e-5, lr_head 1e-3 | `swarm/math_audits/KNOB_INVENTORY_MMFB_2026-11-29.md` |
| Learning rate schedule | f = 0.1 + 0.45 * (1 + cos(pi * progress)), hard-coded, one shape only | `swarm/math_audits/KNOB_INVENTORY_MMFB_2026-11-29.md` |
| Training data | 490 items, 980 records, both question forms per item (choice and noul) | `LAYA_FINAL_RECORD.md` sections 1 and 2.1 |
| Tune split | 105 items, 210 records; the selection surface | `LAYA_FINAL_RECORD.md` section 1; `swarm/registrations/E1_TUNE_REJUDGE_REGISTRATION.md` |
| Calibration split | 105 items, 210 records, reserved; not trained on, not read by this run | `LAYA_FINAL_RECORD.md` section 1 |
| Checkpoint base | thaitea/laya-vision, revision f2fe3c12cb6d04c59d8a190250bf3fb40fc828dc | `LAYA_FINAL_RECORD.md` section 1 |
| Temperature | 1.0 everywhere; no fitted temperature, no fitted threshold in this run | `swarm/ranking-fix/RANKING_FIX_REGISTRATION.md` section 3, same study convention |
| Seed of the recorded run | 0 | `swarm/math_audits/KNOB_INVENTORY_MMFB_2026-11-29.md` (seed row: 0 for the whole grid) |
| Source metadata fields | Never fed to the model (text_source, image_source stay banned inputs) | `LAYA_FINAL_RECORD.md` section 1 |

## 3. The numbers this run is read against

All verified in files, with the file named for each.

- Winner tune macro-F1, the winner selection read: 0.7389.
  Source: `LAYA_FINAL_RECORD.md` section 2.1 grid (full,
  soft_ce, 735 steps), restated in
  `swarm/registrations/E1_TUNE_REJUDGE_REGISTRATION.md`.
  Note: this read is receipt grade. No per-item tune file for
  it survives on file, which is one reason E1 was registered.
- Winner margin over the next configuration: 0.0202. The next
  configuration is LoRA, soft_ce, 735 steps, at 0.7187.
  0.7389 minus 0.7187 is 0.0202. Sources:
  `LAYA_FINAL_RECORD.md` section 2.1;
  `swarm/math_audits/KNOB_INVENTORY_MMFB_2026-11-29.md` Part 2;
  `swarm/reviewer_response_2026-11-29/reviewer_m5/WORDING_DIFF.md`.
- One observed seed gap: 0.0069. The winner recipe at seed
  20261123 read tune macro-F1 0.7320 against 0.7389 at seed 0.
  Sources: `LAYA_FINAL_RECORD.md` section 2.1;
  `swarm/math_audits/KNOB_INVENTORY_MMFB_2026-11-29.md`.
  This second-seed point is NOT one of the three seeds of this
  registration. It is a comparator only.
- The recipe-recovery retrain on record: Run 3, W1, reached
  tune macro-F1 0.6213 against its original 0.6533, a gap of
  0.0320, inside its registered 0.05 band. Sources:
  `swarm/pod_capture_2026-11-29/POD_CAPTURE_2026-11-29.md`;
  `swarm/prds/w1-retrain-PRD.md`. Read section 8 before citing
  this: W1 is a different, shorter run, not the winner recipe.

## 4. The only change

Seeds 1 and 2. Every other field in section 2 is held at its
recorded value. Seed 0 is the recorded run and is not re-run;
its tune macro-F1 of 0.7389 enters the spread as recorded. If
any field in section 2 cannot be held identical in the pod,
the run stops and the difference is written in the runlog as a
named deviation before any training starts. A deviation found
after training is reported as a deviation, never absorbed
silently into the result.

## 5. Reads allowed, and the closed set

Allowed reads, validation side only:

1. Tune macro-F1 for seed 1 and for seed 2, on the same 105
   tune items the winner was selected on, scored from written
   per-item prediction files, never from a summary alone.
2. Choice-score AUCs: the macro one-vs-rest AUC of the choice
   probabilities, computed by the autopsy code path
   (`swarm/math_audits/why_mmf_won_compute.py` definitions, as
   named in the ranking registration), on validation-side item
   sets only: the validation set and the probe set named in
   the runlog before judging (see section 8, item 3).

Closed, without exception:

- The MMFakeBench test set. No read, no partial read, no read
  for any seed, under any outcome, including a surprising one.
- No test split of any other dataset is read by this run.
- The calibration split is not read by this run.
- No read from this run may be used to select, tune, re-rank,
  or change any configuration, threshold, or wording.

## 6. Success definition: the spread itself

No pass or fail verdict is registered. The deliverable is the
spread, reported in full whichever way it lands:

- The three tune macro-F1 values, seeds 0, 1, and 2, side by
  side, each with its per-item prediction file named.
- The range: the largest of the three minus the smallest.
- The standard deviation: the sample standard deviation of
  the three values (the sum of squared gaps from their mean,
  divided by 2, square root taken).
- The two comparisons, stated in plain words: whether the
  winner margin of 0.0202 is larger than, comparable to, or
  smaller than the three-seed spread (range and standard
  deviation both stated beside the words), and the same plain
  statement for the one observed seed gap of 0.0069.
- The choice-score AUCs of section 5 beside the tune values,
  as supporting reads, with their item sets named.

A spread larger than the margin does not kill the winner and
a spread smaller than the margin does not confirm it. Either
way the statement printed is the spread and the comparison,
nothing stronger.

## 7. Budget and stop rules

- Cost $0. One pod session on the NRP JupyterHub, run under
  the runbook filed beside this registration
  (`swarm/session2/SEED_VARIANCE_RUNBOOK.md`).
- Keeper rule: each finished seed checkpoint is saved, copied
  off the training folder, and verified where it sits by size
  and by a sha256 computed from the file, with a runlog line at
  every checkpoint. Expected size for each checkpoint is
  804,696,880 bytes and 416 tensors, the size of every sibling
  checkpoint on file. A checkpoint whose size or hash is not
  read back is not reported as kept.
- Capture rule: the capture of every artifact named in the
  runbook starts no later than 30 minutes before the pod
  limit stated at spawn, whether or not the second seed has
  finished. A session cut short still returns the first seed
  complete, or reports plainly that it returns neither.
- Stop rules: stop before training on any failed identity
  check in the runbook (base config, trainable count, roster
  counts, checkpoint hash prerequisite). Stop and report if a
  section 2 field cannot be held identical. Never stop by
  reading the test set to settle a question.
- Receipt rule, binding on both seed runs: each run's receipt
  (result.json) records, beside steps, the batch_size, the
  samples_seen (5,880), the library commit, the torch and
  transformers versions, the seed, and the sha256 of every
  input file the run consumed. A receipt missing any of these
  is incomplete and the run is reported as receipt-incomplete
  wherever it is cited. Source of this rule: ranking
  registration, amendment of 2026-11-29 (receipt spec).

## 8. Corrections and unverified items, stated before any run

The task context handed to this registration carried four
claims that the files do not support as stated. Each is
corrected here, from the files, so the run is not built on
them. Nothing in sections 2 to 7 depends on the uncorrected
versions.

1. The winner selection read is 0.7389, not 0.6533. The
   0.6533 figure is real but belongs to a different run: the
   W1 single-wording training (train_S), full arm, soft_ce,
   245 steps, seed 0, whose original fingerprints record tune
   macro-F1 (class4) 0.6533 and tune accuracy 0.6571. Sources:
   `swarm/prds/w1-retrain-PRD.md`;
   `swarm/math_audits/MATH_AUDIT_TRAINING_RACE.md`.
2. The Run 3 recovery at 0.6213 recovered the W1 recipe of
   item 1 (245 steps, from thaitea/laya-vision at f2fe3c1,
   accepted by owner decision of 2026-11-29), not the
   735-step winner recipe. It shows a recipe of this family
   can be re-run close to its original on new hardware. It
   is not evidence about the winner recipe's own recovery,
   and it is not a seed point for the winner.
3. The probe roster for the choice-score AUC read is not
   named for this run in any file checked. The ranking
   registration fixes a frozen 300-item probe for its own
   NewsCLIPpings reads; no file ties that roster to a
   MMFakeBench winner seed read. Rule for the run: the
   runlog names the exact probe item file and its sha256
   before any judging, or that read is skipped and reported
   as skipped. It is never improvised in the pod.
4. The checkpoint hash in section 2 of the runbook (the
   stagea_winner hash) belongs, on file, to the v1
   NewsCLIPpings winner checkpoint, not to a MMFakeBench
   winner checkpoint. Sources:
   `swarm/loss-masking-audit/STEP0_GATE_REPORT.md`;
   `swarm/colab/INPUTS_MANIFEST.md`. The study's own E1
   addendum uses that hash as the expected hash for a pulled
   winner file (`swarm/REVISION_RESOLUTION_PLAN_2026-11-29.md`,
   reviewer requirement 2), so the runbook keeps it as an
   identity prerequisite in exactly that sense: a pulled
   winner file that does not match it is reported as a
   candidate reconstruction, not as the winner. It is not
   the training base of this run, and it is not a seed
   checkpoint produced by this run.

One further field stays ambiguous and is named exactly: the
file name and hash of the v1 winner's own training roster.
The files checked record its size exactly (490 items, 980
records, both question forms) and record a 980-record train
file name for the W1 run (mmf_train_base.jsonl), but no file
checked states that the W1 train file is the winner's own
roster, or names the winner's roster file directly. The
runbook therefore gates on the recorded counts and on a
roster sha256 written in the runlog before training, and the
roster identity is reported as counts-verified, name not
verified in files.

## 9. What happens to each outcome in the paper

The seed spread is reported in the short paper's selection
section whichever way it lands. No outcome changes whether
it is reported.

- If the spread is smaller than the margin: the selection
  section reports the three seed values, the range, and the
  standard deviation beside the margin, and states that the
  winner margin is larger than the measured seed spread at
  three seeds. The single-seed limitation sentence is
  replaced by the three-seed statement. Nothing else in the
  paper changes; the test read stays the single recorded
  read of the seed 0 checkpoint.
- If the spread is comparable to the margin: the selection
  section reports the same numbers and states plainly that
  the winner margin and the seed spread are of the same
  size, so the winner's first place is seed-sensitive at
  this scale. The winner is still the recorded winner; the
  claim is restated as a range, not a point.
- If the spread is larger than the margin: the selection
  section reports the same numbers and states that seed
  movement alone can move the winner recipe by more than
  its selection margin, so first and second place in the
  grid can change order across seeds. The grid table stays
  as recorded; the claim built on it is narrowed to the
  recorded seed.
- If only one of the two seeds completes: the paper reports
  the completed seeds as a partial read, names the missing
  seed, and keeps the limitation sentence in place with the
  partial spread beside it. A partial read is never rounded
  up to a three-seed statement.
- If neither seed completes: the registration and the
  failure are reported in the selection section's place, in
  one sentence, and the single-seed limitation stands as
  written today.

## 10. Files this registration rests on

- `LAYA_FINAL_RECORD.md` (repo copy at `swarm/LAYA_FINAL_RECORD.md`)
- `swarm/SEED_VARIANCE_ROUTES_DRAFT_2026-11-24.md`
- `swarm/math_audits/KNOB_INVENTORY_MMFB_2026-11-29.md`
- `swarm/math_audits/MATH_AUDIT_TRAINING_RACE.md`
- `swarm/registrations/E1_TUNE_REJUDGE_REGISTRATION.md`
- `swarm/ranking-fix/RANKING_FIX_REGISTRATION.md`
- `swarm/prds/w1-retrain-PRD.md`
- `swarm/pod_capture_2026-11-29/POD_CAPTURE_2026-11-29.md`
- `swarm/loss-masking-audit/STEP0_GATE_REPORT.md`
- `swarm/colab/INPUTS_MANIFEST.md`
- `swarm/REVISION_RESOLUTION_PLAN_2026-11-29.md`
- `AGGREGATED_RESULTS_2026-11-29.md`
