# Knob inventory and sensitivity map, MMFakeBench focus, 2026-11-29

Owner question: which knobs exist, which were never turned, and what
range of results each can produce on MMFakeBench.

Hard boundary, stated once and applied throughout: the MMFakeBench
test split was scored exactly once and is closed. Every range in
this file is a validation or tune range. The test read appears only
as the single recorded point: winner accuracy 0.6130, macro-F1
0.6020, against baseline macro-F1 0.2037, delta +0.3983 with paired
resampling interval [0.3853, 0.4108] (LAYA_FINAL_RECORD.md section
2.2). No sweep in this file proposes touching test.

Selection surface, for reference: the v1 grid selected on a tune
split of 105 items (210 records); the winner also carries a
validation read on the full 1,000-item validation set (accuracy
0.7690; zero-shot baseline macro-F1 there 0.2079). Tune macro-F1 is
the selection number; validation accuracy is the held-out check.

## Part 1. The inventory

### Training knobs

| Knob | Recorded value or values | Range ever swept? | Result range across tried values (file) |
| --- | --- | --- | --- |
| Arm (full FT, LoRA, head-only) | Grid ran full and LoRA. Head-only exists in code (laya_trainer.py train_head_only_finetune, freeze="head") | Partial: two of three arms | Full best 0.7389, LoRA best 0.7187 tune macro-F1 (LAYA_FINAL_RECORD.md section 2.1 grid). Head-only: no run anywhere in the record; its range is unmeasured |
| Loss | rlcd, soft_ce (LOSSES in laya_trainer.py) | Yes, full grid axis | soft_ce beat rlcd in all six matched pairs; full arm 0.5667 to 0.6061 (rlcd) against 0.5954 to 0.7389 (soft_ce) across steps (section 2.1) |
| Steps | 245, 490, 735 in the grid | Yes, three points, winner recipe still rising at the top point | Winner recipe (full, soft_ce): 0.5954, 0.6598, 0.7389. The 490 to 735 interval is worth +0.0791, larger than the 245 to 490 interval (+0.0644). Nothing above 735 was ever run (section 2.1) |
| Seed | 0 for the whole grid; one check at seed 20261123 | Sampled at exactly two points, never swept | Winner recipe: 0.7389 (seed 0) against 0.7320 (seed 20261123), a gap of 0.0069 tune macro-F1 (section 2.1). Two points cannot bound a variance; see Part 2 |
| lr_encoder | 1e-5, module default, every run | Never | No second value exists in any stored run. The W1 retrain record restates the same pair (LAYA_FINAL_RECORD.md line 926) |
| lr_head | 1e-3, module default, every run | Never | Same as above |
| lr_lora | 1e-3 default in train_lora_finetune | Never | No stored variation |
| LR schedule shape | f = 0.1 + 0.45 * (1 + cos(pi * progress)), f = 1.0 at step 0, 0.55 halfway, 0.100 at the end (laya_trainer.py _train_soft_ce; MATH_AUDIT_TRAINING_RACE.md recomputed it exact) | Never | One shape only, hard-coded |
| Batch size | 8 (DEFAULT_BATCH_SIZE in laya_trainer.py) | Never | No stored variation at any value |
| LoRA rank | 16 in the grid; 8 and 32 in the supplementary tier | Yes, three points | Rank 8: 0.7037 at 490 steps. Rank 16: up to 0.7187 (soft_ce, 735). Rank 32: collapses, 0.1168 at 490 and 0.2244 at 735 (section 2.1). Collapse mechanism unverified in the record |
| LoRA alpha, dropout, targets | alpha 32, dropout 0.05, targets filtered to encoder modules (train_lora_finetune defaults) | Never | Defaults only |
| Vision tower frozen or trained | Frozen in both arms. The library has no train_vision passthrough (laya_trainer.py docstring) | Never, and not turnable in the current code | Every stored read has the vision tower frozen. Unfreezing is a code change before it is a knob |
| Training set size | 122, 245, 490 items, supplementary data axis at 490 steps, winner recipe | Yes, three points | 0.1168 (collapse to one class), 0.3670, 0.6598 tune macro-F1 (section 2.1). The largest single-axis range in the study |
| Training set composition | Winner trained on 490 items, 980 records (both question forms per item) | No | One composition only |

### Judging knobs

| Knob | Recorded value or values | Range ever swept? | Result range across tried values (file) |
| --- | --- | --- | --- |
| Option-order permutations | n_permutations = 1 (VCFG in judge_pilot.py). option_order is recorded on every judged row and never used | Never | Position bias is unmeasured by construction (DEEP_MATH_REVIEW_BOARD_2026-11-29.md, must-check row 2). The board's change 3 proposes k = 4 averaging; no stored read prices it |
| Judging temperature | Forced to 1.0 for every question, registered (DESIGN S8, CAL-1 rule); the checkpoint's published temperatures are logged then overridden (judge_pilot.py lines 107 to 112) | Never as a judging knob | One value only. Temperatures were fitted post hoc for calibration instead; see the next row |
| Calibration temperature (post-hoc fit) | MMFakeBench choice T = 8.4214 fitted on the 105-item calibration split; split-half refit T = 1.65; full-validation fit T = 1.6; both packs ship at T = 1.0 | Fitted, and its transfer was measured | Calibration-split ECE 0.2664 to 0.0865 and tune ECE 0.1941 to 0.0778 at T = 8.4214, but held-out validation ECE worsens, 0.1056 raw against 0.3955 fitted (CAL-1, section 2.3). The split-half fit repairs it: 0.0994 to 0.021. A fitted knob whose range is measured and whose headline value does not transfer |
| Thresholds THR_A | (0.5, 0.5), plain, registered (audit_scorer.py) | Single point | Every Stage A and probe read sits at this point. The fitted-versus-plain contrast is priced under THR_B below |
| Thresholds THR_B | (0.5456 pair-only, 0.52 evidence), fitted by balanced accuracy on 100 items per form (stageb_calib_fit.json) | Fitted once, never swept as a range | On the NewsCLIPpings probe (not MMFakeBench; the fitted pair belongs to the v2 probe reads): P1A headline 0.1067 plain against 0.5000 fitted as applied, and the tempered rescoring restates the specified rule at raw equivalents 0.5015 and 0.5006 (MATH_AUDIT_GATES.md flag 3; TEMPERED_RESCORING_2026-11-29.md). On MMFakeBench itself no THR_B read exists |
| Noul threshold (Phase screens) | Fitted per form in the W screens; battery [1, 2, 4] fitted threshold 0.475 against plain 0.5 | Priced at two points on MMFakeBench | Battery accuracy 0.4476 at threshold 0.5 against its fitted-threshold read on the pooled tune and calibration items, below the baseline raw 0.5810 (section 4.5). A two-point range that crosses the baseline: threshold placement alone can erase the deployment's gain |

### Decision knobs

| Knob | Recorded value or values | Range ever swept? | Result range across tried values (file) |
| --- | --- | --- | --- |
| EvidenceGate margin knob | 0.20 registered (score_stageb.py; rebuilt in gate_knob.py) | Swept after the fact, 0.05 to 0.50, on the NewsCLIPpings probe only | Fire rate 1.0 at every swept value in both stages, because the largest P0 margin on the probe is 0.0128 (board file, must-check row 4). On MMFakeBench the gate never ran: the v1 winner predates it, so its MMFakeBench range is not unmeasured, it is undefined |
| Arbitration cutoffs, S2.3 layer | Passage clustering at token-set Jaccard >= 0.5; flip to falsified needs a binding contradiction or (independent clusters >= 2 AND agree_scalar <= -0.5); agree_scalar = (supports minus contradicts clusters) / clusters (scalars in gate_knob.py, copied from score_stageb.py) | Never swept, priced, or registered anywhere | Outcomes at the single point: Stage B 122 flips blocked, 29 allowed; Stage A 50 blocked, 3 allowed (board file, must-check row 5). The gated modes those flips produce carry the study's leg 2 result, so an unswept layer sits under a headline claim of the audit paper, though not under any MMFakeBench v1 read |
| Delta decide rule and its comparator | boot_delta in audit_scorer.py computes the paired delta against a comparator arm (P0 in every stored use), 10,000 resamples, seed 20261122. The board proposes promoting it to the decision rule: decide only when the interval excludes the comparator value | The computation is used everywhere; the decide rule itself is not yet implemented as a rule | Stored deltas under the current comparator: test +0.3983 [0.3853, 0.4108]; cross-stage P1A +0.0500 [-0.0533, +0.1533], which the proposed rule reads as abstain (board file, charge 3). Comparator choice (P0 against baseline against plain read) is itself an unexamined knob |

### Data knobs

| Knob | Recorded value or values | Range ever swept? | Result range across tried values (file) |
| --- | --- | --- | --- |
| Question pack / form | v1 pack (P0), attuned pack variants A and B, posture control P3, hindsight arm P4 (judge_pilot.py arm map); W0 to W5 wording and evidence forms plus batteries in the Phase screens | Yes, the widest judging-side sweep in the study | MMFakeBench pooled tune and calibration (n = 210): W0 AUC 0.4266 (below chance), W1 0.6735, battery [1, 2, 4] 0.6580; fitted accuracy gain +0.1048 for W1 (section 4.2). Phase 2 on the 105 tune items: single W1 choice accuracy 0.6571, macro-F1 0.6562 against battery 0.6000 and 0.6103 (section 4.3) |
| Evidence on or off | P0 pair-only against P1A evidence, P2A fact-check included, P4 hindsight included (NewsCLIPpings probe); W forms carry the evidence axis on MMFakeBench | Yes, on the probe; partially on MMFakeBench | Probe, Stage A at THR_A: P0 headline 0.4300, P1A 0.4500, paired delta +0.0200 [-0.0267, +0.0667], an interval that includes zero (section 3, Stage A table). On MMFakeBench the evidence axis runs through the W forms above, not through a clean on/off pair |

## Part 2. The missing-knob verdicts, ranked for MMFakeBench

Ranking rule: how much MMFakeBench validation or tune movement the
unmeasured range could plausibly carry, argued from stored numbers,
not from general practice.

**1. Seed.** The grid ran seed 0 only, with one check at seed
20261123: 0.7320 against 0.7389, a 0.0069 gap from a sample of two.
The winner's selection margin over the runner-up (LoRA soft_ce at
735 steps, 0.7187) is 0.0202, under three times the one observed
seed gap. If seed movement is even twice the observed pair gap, the
grid's first and second places can change order, and the study
currently cannot rule that out. The test point itself is safe (it is
a single recorded read of the selected checkpoint), but the claim
"this recipe is the winner" rests on a two-point seed sample.

**2. Steps above 735.** The winner recipe's tune curve is still
rising at the grid's top point, and rising faster in the last
interval (+0.0791) than the one before (+0.0644). No read exists at
980 steps or beyond. The steps axis moved the winner recipe 0.1435
across its measured range, the second-largest training-axis range
after data size; its unmeasured continuation is the largest single
unpriced training range left.

**3. Learning rates.** lr_encoder 1e-5 and lr_head 1e-3 are notebook
defaults carried into every run in the study, grid, supplementary
tier, and retrains alike. Not one stored run varies either. The
record therefore contains no evidence about where the defaults sit:
plateau, slope, or edge. Because the loss and step axes both moved
tune macro-F1 by more than 0.10 across their ranges, a two-point
learning-rate probe is cheap insurance against the possibility that
the whole grid was run at an off point on its most basic axis.

**4. Option-order permutations.** Recorded on every row, never
varied: n_permutations = 1 in every judging run. This knob costs no
training, only re-judging, and it prices whether verdicts are partly
an artefact of label order. Its plausible MMFakeBench movement is
bounded by the winner's margin structure, which is not compressed
the way the probe checkpoints are (validation accuracy 0.7690), so
it ranks below the training knobs for MMFakeBench specifically. The
board already registered the test (change 3, k = 4 averaging).

**5. The arbitration cutoffs and the gate margin.** For MMFakeBench
v1 reads their plausible movement is zero: neither layer touches
the winner. They rank here because they are the largest unmeasured
ranges in the wider system, and the audit paper's gated-mode claims
(leg 2, the flip counts) rest on three cutoffs that have never been
swept, priced, or registered. Any SARD claim about the gated mode
inherits that gap.

Also unmeasured, lower rank: batch size (8 everywhere, no stored
variation, no stored signal about its slope), the head-only arm
(implemented, never run), LoRA alpha and dropout (defaults only),
the LR schedule shape (one hard-coded curve), and vision unfreezing
(not turnable in the current library code at all).

## Part 3. Sweep designs for the top three

All three sweeps are validation and tune only. Test is not touched,
not re-read, and not a selection surface for any of them.

### Sweep 1. Seed, the winner recipe

- Fixed: full arm, soft_ce, 735 steps, 490 training items, batch 8,
  lr_encoder 1e-5, lr_head 1e-3.
- Values: seeds 1, 2, 3, 20261124, added to the two existing points
  (0 and 20261123), for six seeds total.
- Reads: tune macro-F1 per seed (the selection surface), then
  validation accuracy and macro-F1 on the 1,000-item validation set
  per seed (the surface the baseline's 0.2079 and the winner's
  0.7690 already live on).
- Deciding read: the range and the paired resampling interval of
  the seed-to-seed differences on tune macro-F1, and whether the
  winner recipe's seed range overlaps the runner-up recipe's seed 0
  point (0.7187).
- What SARD can then claim: the winner result as a range across
  seeds with an interval, instead of the point 0.7389; and a
  selection claim that either survives seed movement or is honestly
  restated as seed-conditional.

### Sweep 2. Steps beyond the grid

- Fixed: winner recipe, seed 0 (plus seed 20261123 at the best
  point if the first pass moves).
- Values: 980 and 1,470 steps, extending the existing 245, 490, 735
  curve.
- Reads: tune macro-F1 at each point; validation accuracy at any
  point that beats 0.7389 on tune.
- Deciding read: whether the 735 to 980 interval still gains, and
  whether any gain clears the re-judging and seed noise scales
  already measured (seed pair gap 0.0069).
- What SARD can then claim: a steps curve with a stated plateau, or
  a better registered operating point with its validation read; in
  either case the sentence "735 steps was the grid's edge, not a
  measured optimum" is replaced by a measurement.

### Sweep 3. Learning rates, one axis at a time

- Fixed: winner recipe, 735 steps, seed 0.
- Values: lr_head at 3e-4 and 3e-3 with lr_encoder at 1e-5; then
  lr_encoder at 3e-6 and 3e-5 with lr_head at 1e-3. Four runs.
- Reads: tune macro-F1 per run; validation accuracy for any run
  within 0.01 of, or above, 0.7389.
- Deciding read: the slope around the default point on each axis,
  stated as tune macro-F1 differences against the seed noise scale
  from Sweep 1.
- What SARD can then claim: the defaults sit on a measured plateau
  (a sentence the paper currently cannot print), or a corrected
  operating point with its range; either way the grid's foundation
  axis stops being an inheritance from a notebook config.

## Closing note on ranges

Across everything stored, the knobs that were actually turned on
MMFakeBench already span wide ranges: data size 0.1168 to 0.6598,
loss 0.5667 to 0.7389 at matched settings, LoRA rank from collapse
to 0.7187, question form AUC 0.4266 to 0.6735, and one threshold
step (0.475 to 0.5) that moves the battery across its own baseline.
The point readings the paper carries are points inside ranges of
that width. The three sweeps above are the cheapest way to turn the
winner's point into a range with an interval before SARD prints it.
