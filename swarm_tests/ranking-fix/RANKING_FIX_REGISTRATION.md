# Ranking Fix: Registration (2026-11-29)

Registered BEFORE any ranking training runs. Owner challenge, 2026-11-29:
"you know what is needed, why don't you fix it." This document is the fix,
written as a registration so it can run at the next hub session with no
further design. It changes no registered read that already exists. The
MMFakeBench test read stays closed. Nothing in this registration touches
a test split on any dataset.

Ground: `math_audits/WHY_MMF_WON_2026-11-29.md` (the comparative autopsy).
Every number in section 1 is from that file, computed from stored
prediction files.

## 1. What is missing, in one quantity

The missing nature is label-aligned ranking in the choice scores,
measured as the macro one-vs-rest AUC of the stored choice probabilities
on a held-out read. The system has it on MMFakeBench (winner 0.8387
on the clean confirmation 300 of the validation split, DeLong interval
0.8044 to 0.8731; 0.8372 test, weakest test class 0.7400) and lacks it on the
other two datasets in every read on file:

- NewsCLIPpings: 0.5160 to 0.5437 across the baseline, the v1 trained
  arm (0.5243 on 7,024 validation rows), Stage A, Stage B, Arm W, and
  the scale probe (0.5164 after training on 10,040 in-domain items).
  The absence is by collapse: the trained checkpoints' scores barely
  vary by item (median choice margin 0.0004 across all 7,024 validation
  rows), and the Stage B temperature fit landed at its search floor on
  a calibration NLL of 0.6929 against the coin-flip value 0.6931. Two
  instruments, ranking and likelihood, both read chance.
- VERITE: 0.4723 to 0.5114 across all four arms, with the
  out-of-context class ordering under chance in every arm. The absence
  is by misdirection: the scores vary fully and aim at the MMFakeBench
  task instead of the VERITE label.

Refuted as fixes by the same autopsy, and therefore excluded from this
design: more in-domain volume under the classification objective (the
winner used the smallest training set in the study, 490 items, and
NewsCLIPpings ranking stayed at chance across a twenty-fold volume
increase), margin chasing (three failing reads carry MMFakeBench-sized
margins), decided-fraction targets (VERITE decides on everything and
fails), and fitted calibration (the winner's own CAL-1 fit worsened
held-out ECE on MMFakeBench; the win ships at temperature 1.0).

## 2. Hypothesis

One paragraph. The classification objective (soft_ce over the typed
choices) never asks the scores to order items against each other; it
asks each item, alone, to put its mass on the gold choice. On
MMFakeBench the pair itself carries an ordering signal strong enough
that per-item training extracted it as a side effect. On NewsCLIPpings
the falsity is a relation between this caption and this image, the
per-item signal is weak, and the side effect never happened: ten
thousand items of classification training left the ordering at chance.
A ranking objective asks for the ordering directly. This registration
tests whether a pairwise ranking loss over the choice scores creates
the ranking the classification objective did not, at matched items and
matched steps, so the objective is the only variable. Success is
measured first by the autopsy's own quantity: macro one-vs-rest AUC on
held-out reads, against the registered line of 0.70, which sits in the
empty stretch between the two observed clusters (0.5437 to 0.8372 on the test read; the clean validation anchor is 0.8387 on the confirmation 300, per the MJ1 restatement of 2026-11-29) and
changes no existing verdict wherever it is placed inside that stretch.

## 3. The ranked score and the loss, specified exactly

The typed-choice form for NewsCLIPpings asks the pair question with two
choices, pristine and falsified. For item i, let z_f(i) and z_p(i) be
the choice head's pre-softmax logits for the falsified and pristine
choices. The ranked score is the log-odds

    s(i) = z_f(i) - z_p(i),

which is monotone in the stored falsified choice probability, so the
AUC read in section 5 is the same quantity the autopsy measured.

Training pairs are cross-class item pairs. Within each training batch,
for every ordered pair (j, i) with j gold falsified and i gold
pristine, the pair loss is the logistic pairwise form

    L(j, i) = softplus( -( s(j) - s(i) ) ) = log( 1 + exp( -( s(j) - s(i) ) ) ).

The arm's loss is the mean of L over all cross-class pairs in the
batch. There is no classification term in the ranking arms. A mixed
objective would blur the variable this registration exists to isolate;
if a mixed objective is wanted later, it is a follow-up registration,
not an amendment to this one. The screen (noul fake probability) is
not trained by this loss and plays no part in the primary read. The
primary read is computed from the choice probabilities exactly as the
autopsy computed it, by the same code path
(`math_audits/why_mmf_won_compute.py` definitions).

Recipe constants, held identical across all arms so the objective is
the only moving part: full fine-tuning, vision tower frozen, batch 4
(the arms' registered batch, chosen so the class-balanced batch of 4
the ranking loss is defined over is the training batch itself; it is
not the study's standing batch, which is 8: see the batch errata,
swarm/reviewer_response_2026-11-30/mj3/BATCH_ERRATA.md), learning
rates lr_encoder 1e-5 and lr_head 1e-3, seed 0, temperature 1.0
everywhere, no fitted thresholds anywhere in this registration. The
probe legs in section 5 use THR_A (0.5 / 0.5) only, as the registered
reporting convention.

## 4. Arms

Item set, common to all arms: 2,001 NewsCLIPpings training items, the
size of the v1 arm's training set, drawn from the on-file scale
training annotations (`v2_probe/uplift/ncp_train_annotations.json`,
the source of the scale probe's 10,040 items) by a seed 20261122
shuffle, first 2,001 taken. Membership is written to
`ranking_fix_items.json` in this folder BEFORE training and frozen.
Records: 2 per item by the existing record builder, 4,002 records.
Step budget: 1,000 steps at batch 4 (4,000 draws, one epoch, the
rounding stated here so nobody has to reverse it later). The winner
whose reads anchor section 1 ran 735 steps at the study's standing
batch 8, which is 5,880 draws; the arms see fewer draws at matched
steps, and R1 against C1 stays the decisive comparison because the
two arms are matched to each other in steps, batch and draws.

- **Arm R1, ranking from base.** Init: thaitea/laya-vision at f2fe3c1
  (the recorded base, owner-accepted 2026-11-29). Loss: section 3.
  This is the arm the hypothesis is about.
- **Arm C1, classification control.** Init: the same base. Loss:
  soft_ce, the study's standing classification objective, same items,
  same records, same steps, same seed, same everything except the
  loss. R1 against C1 is the decisive comparison: matched volume,
  matched init, objective the only variable.
- **Arm R2, ranking from the scale probe checkpoint.** Init: the
  scale probe checkpoint (staged as ckpts/scale_probe; source
  `v2_probe/uplift/pulled_uplift/runs/scale10k_4900/model.safetensors`,
  sha256 7f2566dc... as verified in the pod). Loss: section 3, same
  items and steps. R2 tests whether ranking training can rescue the
  most classification-trained checkpoint in the study (10,040 items,
  probe AUC 0.5164). R2 cannot isolate the objective the way R1
  against C1 does, and this registration does not pretend otherwise:
  R2 is read against its own starting checkpoint and secondarily
  against C1.

**VERITE waits.** The VERITE arm is not registered here, on three
grounds from the autopsy. First, VERITE's absence is by misdirection,
a different failure shape from NewsCLIPpings' collapse; whether a
ranking loss repairs an imported ordering is a second question, and
running both at once would leave each read explaining the other.
Second, VERITE's clean held-out read is 200 items with class counts
of 65, 65, and 70; an AUC verdict at the 0.70 line on 200 items
carries intervals too wide to settle the question this registration
asks. Third, VERITE's adapted full-set read is contaminated by
construction (801 of 1,001 rows are its own training side), so the
dataset needs a fresh split decision before any new arm reads it,
and that decision deserves its own registration. The trigger is
stated now: when the NewsCLIPpings read in section 5 lands, pass or
kill, the VERITE ranking arm is registered in this same shape
(per-class one-vs-rest pairwise loss over the three choice
probabilities, from base, its 701 in-domain items, matched
classification control, fresh group-aware split), with the NCP
result cited as its prior either way.

## 5. Gates and reads, fixed in advance

All intervals are paired resampling intervals, 10,000 resamples, seed
20261122, the study convention (boot_delta in audit_scorer.py). The
decide rule is the math review board's: a comparison is decided only
when its interval excludes the comparator value; otherwise the read
is an abstention and is reported as one.

**Diagnostic read D0, before training.** The autopsy's cheapest test:
re-judge the frozen 300 probe at k = 4 option-order permutations
with the Stage A checkpoint, average the probabilities, recompute
macro OvR AUC from the averaged scores (single-pass baseline fixed
by the autopsy at 0.5160). D0 is a diagnostic, not a gate: if
averaging alone lifts the AUC to the 0.70 line with its interval
excluding the single-pass read, the ranking was masked by order
noise, the training arms still run as registered, and the paper's
claim changes shape (section 7). Either way D0 is reported.

**Gate 1, ranking (primary).** Reads: macro OvR AUC from the choice
probabilities, on the frozen 300 probe for all arms, and on the
7,024-row NewsCLIPpings validation set for R1 and C1 (R2's validation
judging runs only if its probe AUC reaches 0.60, a budget rule
registered here in advance; if the rule triggers, R2's verdict rests
on the probe and says so). PASS for the fix requires all three, on
the validation read for R1 against C1:
  1. AUC(R1) at or above 0.70.
  2. The paired interval for AUC(R1) minus AUC(C1) excludes 0.
  3. The paired interval for AUC(R1) minus 0.5 excludes 0.5
     (chance excluded, not merely the control beaten).
R2 passes its own read if its probe AUC reaches 0.70 with the paired
interval against its starting checkpoint's probe read excluding 0.

**Gate 2, decision value.** Only for an arm that passes Gate 1: the
registered probe legs on the frozen 300, read under the delta decide
rule, against that arm's classification comparator (C1 for R1, the
scale probe's own stored read for R2). Counts, not decimals: the
headline delta in items decided by its interval; leg 2 lost-correct
counted in items, and a worsening of more than 3 of 300 items
against the comparator fails Gate 2 (3 items is the board's quantum
for a bar at n = 300). Gate 2 exists to answer the only question
Gate 1 leaves open: a ranking that exists but moves no decided read
is reported as ranking present, decision value unproven, and the
paper says exactly that.

**Kill condition.** If R1's validation AUC falls under 0.70 with its
interval against C1 covering 0, and R2's probe read likewise fails
to clear its own start by an interval excluding 0, the fix is
falsified: ranking training at matched volume does not create the
ranking, and the absence is in the representation the frozen vision
tower and encoder hand to the head. The registered consequence is
not more volume (volume is refuted in advance by the autopsy) and
not a threshold, temperature, or gate repair (the decision layer
cannot create a ranking; that is the autopsy's central verdict). The
consequence routes to the one question this registration cannot run:
the vision tower, which the knob inventory found frozen in every run
and not turnable in the current code at all (no unfreeze path exists
in the library). Unfreezing is a code change plus its own
registration, and it becomes the next registered question only on
this kill.

## 6. Cost and runtime plan

$0. One hub session on the A100, run in the JupyterHub pod, inside
the 6-hour pod limit with margin. Timing priced from the W1
retrain's observed rate in the same pod (245 steps in about 8
minutes, about 1.96 seconds per step at batch 4):

- Setup and staging, including pulling the W1 checkpoint off the
  volume first (the standing first task of any new session): about
  20 minutes.
- D0 diagnostic (4 judging passes over 300 stored items): about 15
  minutes.
- Training: 1,000 steps per arm at about 33 minutes per arm, three
  arms about 100 minutes. Checkpoints every 30 minutes of wall clock
  per arm, by the Keeper pattern already in the Colab notebook
  (save, copy, verify by size and sha256 read-back), and a runlog
  line at every checkpoint, so a pod death costs at most one
  checkpoint interval and the resume skips finished arms.
- Probe judging: 300 items per arm, about 3 minutes per arm.
- Validation judging: 7,024 rows for R1 and C1, priced at 50 to 70
  minutes per arm from the probe judging rate, about 2 hours. This
  is the long pole and it is scheduled last among the judging steps,
  after the probe reads are captured, so a session cut short still
  returns the probe verdicts.
- Scoring and write-up inside the session: about 15 minutes.

Total: about 4 to 4.5 hours. Every artifact (item membership file,
three checkpoints, all prediction files, the AUC table, the runlog)
is pulled off the volume before the session ends, by name, in the
runlog. Nothing this registration produces may exist only on the pod.

## 7. What this changes for the SARD paper

**If it passes.** The paper gains the constructive half it currently
lacks. Today the audit says: the field's claims cannot be restated
from what the field releases, and our own system's failure on two of
three datasets is a missing ranking that no decision-layer repair
can manufacture. A pass adds: the missing property is creatable, by
a named objective, at matched volume, against a matched control,
with the gain stated as an interval. The claim upgrades from an
accounting standard with a null behind it to an accounting standard
with a repair behind it, and the 0.70 AUC line stops being a
description of two clusters and becomes a line a system was carried
across on purpose. NewsCLIPpings moves from not solved to solved in
the ranking sense, with Gate 2 deciding how much of that the paper
may claim as decisions rather than ordering.

**If it fails.** The failure is a result, and the paper is sharper
for it. A registered kill at matched volume, against a matched
control, with the permutation diagnostic read beside it, closes the
last cheap explanation: the ranking is not hidden by the objective,
the order noise, the thresholds, or the volume. What remains is the
representation itself, which turns the paper's thesis from "the
decision layer cannot create a ranking" into "nothing above the
frozen representation can," and names the vision tower, currently
not even turnable in the code, as the binding constraint and the
next registered question. Either way, the quantity at the center of
the paper is settled by experiment instead of asserted from a table,
which is the difference between the paper Rafiul asked for and a
poster of numbers nobody can check.

## Errata, 2026-11-29 (swarm finding d0c1ea51)

Correction made before any run under this registration. Section 5,
Gate 2, as originally written fails an arm only on a leg 2 worsening
of more than 3 of 300 items, and cites the math review board's
3-item figure as its authority. That citation is struck: the board
supplement (commit d2a00db, filed the same afternoon) withdrew the
3-item figure, and the study's registered leg 2 bar, under 1 percent
of items lost, admits at most 2 items of 300. Gate 2's fail line is
therefore tightened: a leg 2 worsening of more than 2 of 300 items
against the comparator fails Gate 2. A worsening of exactly 2 items
does not fail Gate 2 under this line, and a worsening of exactly 3
items now does. The original gate text in section 5 is left as
written; this errata section carries the change, so the record shows
both what was first registered and what was corrected, and when.
Gates are otherwise unchanged: Gate 1, the kill condition, the arms,
the loss, and every other registered term stand as written.

## Errata 2, 2026-11-29 (internal review, swarm/consult/REVIEW_FINDINGS_2026-11-29.md)

Appended before any run; the text above is not edited, and no
registered term changes in this errata.

1. Citation correction. Section 1 cites the winner validation
   macro OvR AUC as 0.9303. Under the autopsy's own errata
   (WHY_MMF_WON_2026-11-29.md) the stored files give 0.9302
   (16279/17500), the value CLAUDE.md says governs. No gate depends
   on the fourth decimal.
2. Defects named for an owner amendment, NOT adopted here: (a)
   Gate 1 clause 3 as written ("the paired interval for AUC(R1)
   minus 0.5 excludes 0.5") tests AUC against 1.0; the stated intent
   is that the AUC(R1) interval excludes 0.5. (b) The pass and kill
   conditions leave two outcomes unassigned (R1 above C1 by an
   interval excluding 0 but under 0.70; R1 at or above 0.70 with
   its interval against C1 covering 0). (c) At batch 4 records the
   ranking arms see about 0.5 cross-class choice pairs per step
   while C1 receives a gradient on every record. (d) Gate 2 reads a
   shift-invariant ranking score at a fixed 0.5 cut. Proposed
   repairs are in swarm/consult/RESEARCH_COMPLETION_ROUTE_2026-11-29.md;
   adopting them is an owner decision, and none of them lowers a bar.

## Amendment F5, 2026-11-29 (owner order, 18:44 ET)

Adopted under the owner's order of 2026-11-29 18:44 ET ("start
experimenting and researching with the gpu and all the resources you
have, use effectively, and find solutions"). Source of the repairs:
`swarm/consult/RESEARCH_COMPLETION_ROUTE_2026-11-29.md` section 4,
itself acting on `swarm/consult/REVIEW_FINDINGS_2026-11-29.md`
section 4 and on Errata 2 above, which named these defects for an
owner amendment. The original text above is not edited; this
amendment carries the changes, and the record shows both what was
first registered and what the owner amended, and when. None of
these repairs lowers a bar.

1. Gate 1 clause 3, as intended: the interval for AUC(R1) excludes
   0.5. (This replaces the defective wording, under which the
   interval for AUC(R1) minus 0.5 was said to exclude 0.5, a test of
   AUC against 1.0; an interval against a constant is not paired,
   and the clause now says what was meant.)
2. The two unassigned outcomes get names before the run: OBJECTIVE
   EFFECT BELOW LINE (R1 beats C1 with the interval excluding 0, R1
   under 0.70): reported as an objective effect, not a fix.
   RANKING WITHOUT ATTRIBUTION (R1 at or above 0.70, interval
   against C1 covering 0): reported as ranking present, objective
   not isolated.
3. Matched signal: both R1 and C1 train on choice-form records only,
   in class-balanced batches of 4 (2 falsified, 2 pristine, so 4
   cross-class pairs per step for R1); pairs per step are logged.
   C1 sees the identical batch stream.
4. Gate 2 becomes threshold-free: fixed-coverage accuracy at the
   comparator's decided fraction, read under the delta decide rule,
   because a ranking-only score has no anchored 0.5 cut. The leg 2
   worsening line of more than 2 of 300 items stands.
5. The October frozen-feature probe (AUC 0.598) is cited as the
   prior in section 1. Its grade, verified 2026-11-29 in
   `swarm/consult_verification_2026-11-29/VERIFICATION.md`: a
   verified recorded value from a pre-declared protocol with a
   stored machine-readable summary (`data_summaries/full_probe.json`
   stores the test AUC as 0.5983474566506239 on 7,264 test rows);
   no per-item file survives, so it cannot be recomputed from raw
   rows without re-featurizing. It stands as a prior, not as a
   recomputation, and it pre-contradicts any reading of the kill
   condition under which ranking signal is absent from the frozen
   representation itself.

Everything not named here stands as registered: the arms, the loss,
Gate 1's other clauses, the kill condition, and every other term.

## Amendment, 2026-11-29 (second-round referee response, MJ1 and MJ3)

Three corrections, applied in the text above and recorded here so
the original wording stays traceable:

1. MJ1: the winner's validation anchor is restated on clean reads
   only. The 0.9302 (recorded 0.9303) full validation read includes
   the 490 training items and is retired as a held-out anchor. The
   clean anchors are 0.8387 on the confirmation 300 (DeLong
   interval 0.8044 to 0.8731) and 0.8372 on test. The referee's
   condition for withdrawing the 0.70 line (a confirmation read
   between 0.5437 and 0.70) is not triggered; the line stands, in
   the stretch between the NewsCLIPpings cluster's top (0.5437)
   and the clean reads. Evidence:
   swarm/reviewer_response_2026-11-30/mj1/RESULTS.md.
2. MJ3: batch 4 is this registration's own batch for its arms,
   never the study's standing batch (which is 8). Draws are now
   stated wherever steps are: the arms' 1,000 steps at batch 4 are
   4,000 draws; the winner's 735 steps at batch 8 are 5,880 draws.
   Evidence: swarm/reviewer_response_2026-11-30/mj3/BATCH_ERRATA.md.
3. Receipt spec, binding on every run under this registration from
   this date: each run's receipt (result.json) records, beside
   steps, the batch_size, samples_seen (steps times batch_size),
   the library commit, the torch and transformers versions, and
   the sha256 of every input file the run consumed. A receipt
   missing any of these is incomplete and the run is reported as
   receipt-incomplete wherever it is cited.
