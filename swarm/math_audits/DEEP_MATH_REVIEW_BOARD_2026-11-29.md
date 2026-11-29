# Deep math review board, 2026-11-29

Owner order 2026-11-29. Desk work, $0, stored files and code
only. This board argues; it does not applaud. Every point is
argued four steps deep: the claim as it stands in the record,
the recomputation or code evidence, the mechanism, and the
consequence. Every formula is tied to a named file or a stored
number. Where the board proposes new mathematics, the proposal
is stated as a formula and a registered test, not as advice.

Code read for this board: audit_scorer.py and judge_pilot.py
in swarm_tests/colab/staging/inputs/code/; the EvidenceGate
rebuild in swarm_tests/fix/gate_knob/gate_knob.py, which copies
score_stageb.py and was verified field by field against the
stored evidencegate_modes before any sweep was read from it.
Documents read: FINAL_HYPOTHESIS_2026-11-26.md,
FINAL_HYPOTHESIS_AMENDMENT_1_2026-11-29.md,
DEEP_CHECK_2026-11-29.md, BOARD_NOTE_GATE_TOLERANCE_2026-11-29.md,
MATH_AUDIT_TRAINING_RACE.md, GATE_KNOB.md and
COMPRESSION_FITTING.md under swarm_tests/fix/, the loop-test
PRD and its companion registration, and L0_RESTATEMENT.md under
swarm_tests/listb/l0_restatement/.

## Charge 1. Must-checks and workflow math

The workflow, step by step. For each step: the math the step
actually performs, the check that math requires, whether the
study performs that check today, and the failure the check
guards against.

### The must-check table

| Step | Formula the step performs | Required check | Status | Failure it guards against |
|---|---|---|---|---|
| 1. Intake and evidence assembly (assemble.py; assembled_probe_repaired.jsonl) | Passage sets per item, tagged by stance and evidence class; overlap between two retrieval states measured as Jaccard similarity of passage sets (audit30_jaccard.json, 60 pairs, mean 0.2161) | Claim text absent from every judged context; tag and date-class counts printed per item | Partial. The claim-absence check exists and is hard (step 3 below). The Jaccard audit exists for 60 pairs only; no per-item evidence-completeness check exists | Judging an item on evidence that contains its own answer, or on an evidence state nobody measured |
| 2. Judging (judge_pilot.py) | Choice probabilities p from the native question; screen probability q = P(fake) from the noul question; both read at temperature forced to 1.0, n_permutations = 1 | Temperature override verified in the output provenance; truncation flags read; option-order sensitivity measured | Partial. The override is asserted and provenance-checked on the first result only (judge_pilot.py lines 137 to 142). Truncation is recorded per answer. Option order is recorded in every row (option_order field) and never varied: n_permutations is 1 in VCFG, so position bias is unmeasured by construction | Reading probabilities at an unknown temperature, or a verdict that is an artefact of which label was printed first |
| 3. Verdict formation (audit_scorer.py, verdict function) | uncertain(i) = [ (choice label = falsified) differs from (q_i >= thr) ]; headline correctness = 1 if label = gold and not uncertain, else 0 | One code path recomputes every stored read; thresholds explicit per stage, never a mutated global | Done. The scorer audit recomputes Stage A and Stage B field by field through audit_scorer.py. The F2 cross-stage bug (thresholds in a mutated global) is the failure this check caught, and the corrected cross-stage P1A delta is +0.0500 with interval [-0.0533, +0.1533] | A read scored under another stage's thresholds and reported as its own |
| 4. EvidenceGate routing (score_stageb.py, rebuilt in gate_knob.py) | fire(i) = [ top-2 choice margin m_i < knob ] OR [ uncertain(i) at P0 ]; routed items take the evidence arm's row | Rebuild at the registered knob reproduces the stored gated mode field by field; knob sensitivity swept | Done, and the sweep is the finding: fire rate 1.0 at every knob from 0.05 to 0.50 in both stages (GATE_KNOB.md), because the largest P0 margin on the probe is 0.0128 (Stage B) and 0.0064 (Stage A), under the grid's smallest point | A routing rule believed to select items while selecting all of them |
| 5. Arbitration, the S2.3 flip policy (scalars in gate_knob.py, copied from score_stageb.py) | Passages clustered by token-set Jaccard >= 0.5; agree_scalar = (supports clusters - contradicts clusters) / clusters; a routed flip to pristine is allowed only with a binding cluster whose stance is not contradicts; a flip to falsified only with a binding contradiction or (independent clusters >= 2 AND agree_scalar <= -0.5); a blocked flip becomes uncertain | Flip counts and flip precision reported; the three internal cutoffs (0.5, -0.5, 2) swept or at least priced | Partial. Outcomes are reported (Stage B: 122 flips blocked, 29 allowed; Stage A: 50 blocked, 3 allowed, from the verified rebuild). The cutoffs themselves have never been swept, priced, or registered anywhere | An arbitration layer whose own alphas are invisible because they sit inside a step described as bookkeeping |
| 6. Calibration fits (stageb_calib_fit.json; CAL-1 in LAYA_FINAL_RECORD.md section 2.3) | Thresholds fitted by balanced accuracy on a 100-item-per-form calibration slice (fit balanced accuracy 0.63 pair-only, 0.58 evidence); temperatures fitted by ECE minimisation on a calibration split (CAL-1 T = 8.4214 on 210 items) | Every fit read back on data that played no part in fitting or selection, on the quantity the fit governs | Partial. Done after the fact, in the fitting-cost ledger (COMPRESSION_FITTING.md): CAL-1 held-out ECE 0.1060 plain against 0.3955 fitted; THR_B's governed numbers priced plain beside fitted. Not done at fit time, and not a gate any fit must pass before its read may headline | A fit that improves its own split and degrades every read it governs, discovered a study later |
| 7. Scoring (audit_scorer.py acc, boot_delta, coverage_table) | headline = mean of headline correctness; including-uncertain = mean of label correctness ignoring uncertain; selective risk = wrong among decided / decided; accuracy among decided = headline / decided fraction; paired delta interval from 10,000 resamples, seed 20261122 | Stored reads reproduce exactly under the one code path, same seed, same call order | Done for accuracy-family numbers. Missing for ECE: audit_scorer.py contains no ECE implementation, so the study's ECE values (record section 2.3) enter through a path this board could not audit | A calibration claim resting on code nobody can re-run |
| 8. Reproduction gate (loop-test PRD step 1) | Session read must match stored read: headline within tolerance, uncertain within 2, deviations listed by item | Tolerance at least one item quantum, 1/n; agreement leg stated as a count | Failed as written, repaired in writing. The PRD tolerance was 0.0033, strictly under 1/300 = 0.003333 repeating; the session missed by exactly one item (0.0433 against 0.0467, agreement 297 of 300). The board note's corrected gate (within exactly 1/300 AND agreement at least 297 of 300) is the template every gate below adopts | A gate that fails by construction on any runtime and is then read as evidence about the runtime |
| 9. Hypothesis legs (FINAL_HYPOTHESIS_2026-11-26.md, R1; Amendment 1) | Leg 1: decided-fraction gap in points against the 2.00 survival line and the graded band; leg 2: lost-correct count against under 1 percent of items; leg 3: delivered selective risk against a stated target, inside its paired resampling interval | On released outputs the legs are exact counts and need no interval; on any leg requiring fresh judging, the margin must clear the re-judging noise floor of 2.1 to 2.4 points (finding 743f3fce, carried in R4) | Partial. Exact-count discipline holds outward. Inward, leg 1's 2.00-point line sits under the noise floor, and leg 2's bar at n = 300 admits at most 2 items (under 1 percent of 300 is under 3 items), less than the deviation count the reproduction attempt produced (3 of 300). Amendment 1 grades leg 1 failures; it does not move either bar | Bars set inside the measurement noise, so a leg fires or clears on jitter and the firing is reported as a property of the system |
| 10. Sufficiency race win bar (PRD sufficiency-race; MATH_AUDIT_TRAINING_RACE.md Flag 5) | AUC difference between triggers, win only if the paired resampling interval excludes zero, plus a matched-coverage condition | Detection limit printed before the run: the small class is 14 decided-correct items of 300, so each carries about 7 percent of its class's pair mass | Partial. The interval rule is the study's one fully delta-shaped bar. The pre-run power statement is missing; the audit named the test and it has not been run | A tie read as equality of signals when the probe could not have separated them |

### What the table says in one paragraph

The study checks its arithmetic well and its alphas badly.
Every recompute check that exists passes: the scorer audit,
the gate rebuild, the uncertain-count reproductions in the
compression file (44, 56, 56, 80; 155, 6, 6, 0; 274, all exact).
The checks that are missing or partial cluster in one place:
the cutoffs. The judging step never varies option order. The
arbitration step carries three unswept cutoffs. The calibration
step's fits were priced only after they had governed reads.
The leg bars sit inside the noise floor they must clear. The
next charge names each of these cutoffs for what it is.

## Charge 2. How LAYA defines its alpha

In a testing discipline, alpha is the error rate a decision
rule accepts before it sees data, stated in advance and checked
after. LAYA has no single alpha. It has a stack of cutoffs, each
set in a different place, each implicitly controlling a
different error, and almost none of them ever stated as an
error rate or checked against the quantity it controls. The
inventory, per cutoff: where it is set, what it implicitly
controls, the false-decision quantity under it, and whether any
stored read measures that quantity.

### A1. The verdict thresholds THR_A (0.5, 0.5)

Set in audit_scorer.py (THR_A) and used by every Stage A and
probe read. The verdict rule makes an item uncertain exactly
when the choice form and the screen form disagree about the
falsified side of the threshold. What the threshold implicitly
controls is the panel's selective risk: the share of decided
items that are wrong,

    selective risk = (decided and wrong) / (decided).

Measured reads exist: the gated mode at THR_A delivers 0.4559
(93 wrong of 204 decided, Stage A). So under the plain
thresholds, the system's own false-decision rate on decided
items is about 46 percent, and no registered text states a
target for it. Leg 3 of the hypothesis tests delivered risk
only where a system states a target; no LAYA arm states one
(the stated-target registration under swarm_tests/fix/desk_debt/
is a draft, finding 9ffb4398, target 0.40, not adopted). The
board's statement of the defect: the study audits rivals for a
number it has never set for itself.

### A2. The fitted thresholds THR_B (0.5456 pair-only, 0.52 evidence)

Set in stageb_calib_fit.json, fitted by the Amendment 6B.2
algorithm on a reserved calibration slice of 100 items per
form, thresholds picked by balanced accuracy (fit values 0.63
and 0.58, per COMPRESSION_FITTING.md row 4). Balanced accuracy
is the mean of the two class recalls; it is not an error rate
on any delivered read, and it weights the classes equally
whatever the delivered mix is. What the fit actually did to
the controlled quantities is in the ledger: P1A headline
0.1067 plain against 0.5000 fitted; P1A uncertain 253 plain
against 6 fitted; and the screen form silenced, calling fake
on 0 of 300 items on all four arms at THR_B against 44, 259,
259, 250 at plain thresholds. The false-decision quantity
under THR_B, gated delivered selective risk, is 0.4798 (83
wrong of 173 decided, Stage B fitted). It was measured by the
stratified reads, after the fit had already governed the
Stage B headline. Argument, four steps: (1) claim, THR_B is
the Stage B operating point; (2) evidence, its selection
criterion is balanced accuracy on 100 items, a quantity no
delivered read reports; (3) mechanism, a threshold chosen to
balance class recalls on a small slice moves the disagreement
boundary between the two forms, which is the abstention
boundary, so the fit silently re-sets the panel's abstention
rate and, here, one form's entire call range; (4) consequence,
THR_B is an alpha fitted on a proxy, and its largest effect
was not on accuracy but on panel composition: at THR_B the
two-form panel is one form plus a constant, which is why phi
is not defined on any Stage B arm (CENSUS_INDEPENDENCE.md).

### A3. The gate margin knob, 0.20

Set in the EvidenceGate design and held at 0.20 in the
registered gated mode (score_stageb.py; gate_knob.py rebuild).
It implicitly controls the fire rate, the share of items
routed to the evidence arm:

    fire(i) = [ m_i < 0.20 ] OR [ P0 uncertain(i) ],
    fire rate = (number fired) / 300.

Measured: 1.0 at every knob from 0.05 to 0.50, both stages
(GATE_KNOB.md). The reason is arithmetic, not tuning: the
largest P0 top-2 margin on the probe is 0.0064 in Stage A and
0.0128 in Stage B (recomputed by gate_knob.py from the stored
preds), so the margin leg alone fires on every item at any
knob at or above 0.013. Even at knob 0.000, where the margin
leg never fires, the disagreement leg fires on 155 of 300
(Stage B) and 44 of 300 (Stage A). Four steps: (1) claim, the
knob is the gate's one named choice, its alpha; (2) evidence,
the delivered risk is flat across the whole stated grid,
0.4798 in Stage B and 0.4559 in Stage A at all ten points;
(3) mechanism, a cutoff can only control a quantity whose
distribution crosses it, and the margin distribution ends an
order of magnitude under the grid's smallest point; (4)
consequence, on every checkpoint the study has gated, the
knob controls nothing, and any sentence crediting the gate's
selectivity to 0.20 is crediting a constant. The knob is an
alpha with no distribution under it.

### A4. The arbitration cutoffs inside the gate (Jaccard 0.5, clusters >= 2, agree <= -0.5)

Set in the S2.3 scalars (score_stageb.py, copied verbatim in
gate_knob.py). They control which routed flips are allowed to
stand and which are blocked back to uncertain: the gate's
second, unlisted alpha layer. Measured outcomes exist (Stage
B: 122 blocked, 29 allowed, flip precision reported in the
stored modes; Stage A: 50 blocked, 3 allowed). The cutoffs
themselves have never been swept. Four steps: (1) claim,
arbitration is a policy, not a tuned decision layer; (2)
evidence, its three constants are the same species as the
knob, fixed numbers compared against continuous quantities;
(3) mechanism, the Jaccard 0.5 clustering decides what counts
as one independent source, so it sets the effective-vote count
the independence census later measures (2 nominal votes
carrying 1.20 to 1.95 effective, CENSUS_INDEPENDENCE.md);
(4) consequence, the study's independence result is partly a
consequence of an unexamined clustering cutoff, and no read
separates the two.

### A5. The leg bars (2.00 points; under 1 percent)

Set in the registered hypothesis (R1) and kept word for word
by Amendment 1 for leg 2. On released rival outputs these are
exact counts, and an exact count needs no alpha: the statistician
critic's point in the hypothesis file, which the board accepts
for that use. The defect is in the inward use. On any read this
study judges itself, a proportion over n items moves in quanta
of 1/n and jitters under re-judging by the measured noise floor
of 2.1 to 2.4 points. Leg 1's survival line is 2.00 points:
under the floor. Leg 2's bar at n = 300 admits at most
2 items: the reproduction attempt's deviation count was
3 items, more than the whole bar.
Four steps: (1) claim, the bars are registered margins, set
before reads; (2) evidence, the noise floor is measured and
printed in the hypothesis's own R4; (3) mechanism, a bar under
the noise floor does not test the system, it tests the session;
(4) consequence, Stage A P0's leg 2 firing (25 of 300, 8.33
percent) is far outside any jitter and stands; but any future
leg read within 3 items or 2.4 points of a bar is undecidable
as registered, and the instrument currently has no word for
that except pass and fail.

### A6. The reproduction tolerance

Set in the loop-test PRD step 1 as 0.0033. The board note
settles the arithmetic: 1/300 = 0.003333 repeating, so 0.0033
is strictly less than one item, and a single net flip fails
the gate by construction on any runtime. This is the purest
alpha defect in the study: a tolerance written in rounded
decimals on a quantity whose quantum is one item. The
corrected gate (within exactly 1/300, agreement at least 297
of 300, every other leg unchanged) is registered in the board
note and authorized by the owner on 2026-11-29. It is the
only alpha in the stack that has been repaired in the delta
style this board recommends: stated as counts of items.

### A7. The temperature fits

Two families. (a) Judging temperature: forced to 1.0 for every
question (judge_pilot.py, the registered probe setting, DESIGN
S8 and the CAL-1 rule), overriding the checkpoint's published
temperatures, with the override provenance-checked on the
first result. This alpha is stated, registered, and checked:
the one clean case in the inventory. (b) Fitted temperatures:
CAL-1's T = 8.4214, fitted by ECE minimisation on a 210-item
calibration split drawn from the training distribution;
held-out ECE 0.1060 plain against 0.3955 fitted, a cost of
0.2899, with the split-half repair at T = 1.65 restoring 0.021
from 0.0994 (LAYA_FINAL_RECORD.md section 2.3; COMPRESSION_FITTING.md
row 2). The NewsCLIPpings pack temperature T = 3.857 cost
0.0007 held-out. Both packs ship at T = 1.0. The Stage B fit
file also holds temperatures 0.0328 and 0.03 (Arm W 5.02)
that no stored read applies. Four steps: (1) claim, a fitted
temperature controls calibration error; (2) evidence, the one
fit taken on a different distribution than its read cost 3.7
times the plain error on the only fully held-out read in the
ledger; (3) mechanism, ECE minimisation on 210 items fits the
split's bin counts, and a one-parameter fit can still overfit
when the read distribution shifts; (4) consequence, temperature
is an alpha whose check exists (held-out ECE) and was run, and
the fit failed it: the study's correct response, shipping
T = 1.0, is the delta-layer behaviour this board generalises
in charge 3: when the fitted value cannot prove itself on
unseen data, the plain value governs.

### A8. The screen and compression constants (0.60, 0.10)

Set in COMPRESSION_FITTING.md, fixed before computing: an item
is compressed when its choice top probability is under 0.60
(the same condition as a top-2 margin under 0.20, the gate
knob restated) and its screen fake probability sits within
0.10 of the arm threshold. These are descriptive constants,
not decision alphas, and the file says what they are: a
one-bit screen. The board records them because the screen's
verdict (1.000 on Stage A, Stage B, and the scale probe;
0.043 on Arm W) is the quantity charge 4 uses to decide when
margin-based machinery may run at all.

### The inventory in one line

LAYA's alpha is not a number; it is the disagreement boundary
between two probability forms, positioned by thresholds that
are either fixed by convention (0.5), fitted on a proxy
(balanced accuracy), fitted on the wrong distribution (CAL-1),
or inert (the 0.20 knob over a margin distribution that ends
at 0.0128), audited by bars (2.00 points, 1 percent) that sit
at or under the noise floor of the study's own judging. The
false-decision rate under the whole stack, delivered selective
risk, is measured (0.4559 to 0.4798 on the gated reads) and
targeted by no registered text of the study's own.

## Charge 3. More delta instead of alpha: the replacement decision layer

The design principle: a decision is a statement about a
difference, and a difference is reported as a point estimate
with a paired resampling interval, never as a point estimate
against a fixed line. The study already owns the machinery:
boot_delta in audit_scorer.py computes the paired delta and
its 95 percent interval from 10,000 resamples at seed
20261122. The delta layer is that function, promoted from a
reporting device to the decision device, plus a quantum rule
for the gates that must stay count-shaped.

### (a) The decide rule

For two reads X and Y scored on the same n items, let c_i(X)
and c_i(Y) be the per-item headline correctness (0 or 1, the
headline_correct function in audit_scorer.py). Define

    d_i = c_i(X) - c_i(Y),        delta = (1/n) * sum d_i,
    [lo, hi] = the paired resampling interval for delta
               (10,000 resamples, seed 20261122).

Decide rule:
- X beats Y: decide, only if lo > 0.
- X loses to Y: decide, only if hi < 0.
- Otherwise: ABSTAIN. The abstain region is the set of deltas
  whose interval contains 0. It is defined by the interval,
  which is set by the discordant-item count and n, both
  printed beside the verdict. No margin knob enters.

The same rule shapes every comparison the study makes:
arm against control, pass 2 against pass 1 (the loop PRD's
leg 2 already reads this way), fitted against plain (charge
3d), slice against slice (S2 already requires the reversed
pair's interval on the slice difference to exclude zero).
Worked example from the record: the corrected cross-stage
P1A delta is +0.0500 with interval [-0.0533, +0.1533]
(audit_scorer.py cross_corrected). Under the point read this
was reported as a gain. Under the decide rule it is an
abstention, which is the true statement: on 300 items, with
the discordance this pair carries, a 15-item net difference
does not separate the two reads. The loop legs under the
rule, computed in charge 4: a pass-2 net gain must exceed
1.96 * sqrt(m) items, where m is the number of items whose
headline correctness changes, before leg 2 can fire at all.

### (b) Tolerances in item quanta

General rule, stated once and applied everywhere: any
tolerance tau on a proportion over n items must be an integer
multiple of the item quantum,

    tau = k / n,   k a positive integer, stated as "k items".

A tolerance written in decimals is rounded UP to the next
multiple of 1/n, never down. The minimum meaningful tolerance
is 1/n. At n = 300 the quantum is 0.003333 repeating; the
first attempt's 0.0033 violated the rule by rounding down,
and the board note's corrected gate (headline within 1/300,
agreement at least 297 of 300) is the rule applied. Applied
to the standing gates: the reproduction gate becomes "within
1 item, agreement at least 297 of 300" (already registered);
the W1 band, 0.05 on 105 tune items, becomes "within 5 items
of tune macro-F1 mass" stated as a count, with the audit's
finding beside it (the accuracy half of the observed gap is
exactly 4 items, 69 against 65 of 105; MATH_AUDIT_TRAINING_RACE.md
Flag 3); leg 2's bar becomes "lost-correct at most 2 items at
n = 300", which exposes, in count form, that the bar is
smaller than the observed session jitter (3 items), the fact
charge 3c and the accuracy section act on.

### (c) Leg 1's band as an interval statement

Amendment 1's band grades a leg 1 gap g (points) against
edges 12.00 and 15.67 copied from the observed extremes of
the arms in hand: the largest ordinary gap and the smallest
collapse gap on the frozen probe. The amendment itself
carries the limit: the band is fitted on the collapses it
must catch, and no held-out collapse validates it. The delta
layer replaces the fitted edges with two computed quantities
per read, neither fitted on anything:

1. The gap in items. g_items = (decided fraction gap) * n.
   At n = 300, one point is 3 items. The survival line stays
   2.00 points (6 items), an exact count on released outputs.
2. The flip distance. F = the smallest number of item
   verdicts that would have to change to move the read across
   the survival line. A read with F at or under the session
   jitter scale (3 items on this probe, the reproduction
   deviation count) is reported as AT THE LINE, a third state
   beside survives and fails, computed per read from its own
   counts. Zone C stops being a fitted interval between two
   observed extremes and becomes this computed state: the
   reads whose verdict is within flip distance of the line,
   whichever size they are.

And the collapse call is taken off the gap size entirely and
put on the collapse's mechanism, which is an exact structural
test with no fitted edge: a read is a collapse when its
decided fraction exceeds its comparator's AND at least one
gold class has decided-correct count 0 while the read decides
that class's items. Stage B P1A is the type case: decided
fraction 0.9800 against the comparator's 0.4833, and falsified
headline 0 of 148 gold-falsified items (FINAL_HYPOTHESIS_2026-11-26.md;
audit_scorer.py stageB_P1A_falsified_detail counts exactly
this). Arm W's mirror is the same test with the classes
swapped. A future weaker collapse that decides both classes
imperfectly is then an ordinary leg 1 failure with a large
gap, reported with its flip distance, which is the honest
statement; the current band would have forced it into a zone
whose edges two collapses happened to leave empty.

### (d) THR_A, THR_B, and the gate margin under the delta layer

THR_A (0.5, 0.5): KEPT, as the registered reporting
convention. Argument: the thresholds define the verdict whose
counts every leg reports; changing them changes the estimand,
not the estimate. Under the delta layer their role is
explicit: they are the plain operating point, the control
every fitted variant must beat under the decide rule before
it may headline.

THR_B (0.5456, 0.52): DEMOTED to a sensitivity read. A fitted
threshold set may be reported only as a pair, plain beside
fitted, with the fitting-cost ledger row computed in the same
run, and it may headline only if both hold: the fitted-minus-
plain delta on the governed headline passes the decide rule
(its paired interval excludes 0), AND the fit silences no
panel member, stated as a count check: every form takes both
calls on the read (min over forms of min(call counts) > 0).
THR_B fails the second condition on the stored reads (screen
fake calls 0 of 300 on all four arms), so under the delta
layer the Stage B headline at THR_B could not have headlined;
the plain read (P1A headline 0.1067, uncertain 253) would
stand as the Stage B result, with the fitted read beside it
as the priced sensitivity. Four steps: (1) claim, THR_B is a
legitimate operating point because it was fitted on a
reserved slice; (2) evidence, its criterion (balanced
accuracy) is not its governed quantity, and its delivered
effect includes deleting a panel member; (3) mechanism, a
threshold on the screen form is a vote on whether the screen
votes; fitting it on accuracy alone spends the panel's
independence without pricing it; (4) consequence, demotion
with the two conditions prices the trade at the moment it is
made, which is the whole lesson of the fitting-cost ledger,
moved from after-the-fact to at-the-time.

The gate margin 0.20: REMOVED as a decision input, kept as a
reported distribution. On every gated checkpoint the margin
leg is saturated (charge 2, A3), so the gate's actual routing
rule today is the disagreement leg alone, which at knob 0.000
fires on 155 of 300 (Stage B) and 44 of 300 (Stage A).
Routing, where the gated mode is used, is restated as what it
already is: route item i if and only if the two forms
disagree on item i at the governing thresholds. The margin
returns as a cutoff only when a checkable precondition holds:
the checkpoint's P0 margin distribution reaches the knob's
stated grid, stated as a count: max margin above 0.05, the
grid's smallest point, on the read in question. Until then
the margin is reported through the compression screen
(charge 2, A8), which is the measurement the knob was
standing in for. The arbitration cutoffs (A4) are not removed;
they are promoted into the open: registered, swept once on
the stored reads the way the knob was swept in GATE_KNOB.md,
and reported with their flip counts, so the gate's second
alpha layer stops being invisible.

## Charge 4. Tolerance and information capture

### The probe's information position, measured

Recomputed for this board from the stored preds
(v2_probe/preds_stageA_300.jsonl, preds_stageB_300.jsonl via
gate_knob.py; v2_probe/uplift/preds_scale_probe_300.jsonl
directly):

- Stage A P0 top-2 margins: median 0.0018, max 0.0064, all 300
  under 0.013. Stage B P0: median 0.0032, max 0.0128.
- Scale probe P0 (the loop test's primary checkpoint): median
  margin 0.0006, max 0.0018; all 300 margins under 0.002; the
  screen's fake probability sits within 0.01 of 0.5 on all
  300 items.
- Scale probe pass 1: headline 0.0467 (14 of 300 decided
  correct), including-uncertain 0.5000, uncertain 274 of 300.

A margin is the probability mass between the two labels. A
checkpoint whose largest margin is 0.0018 is not expressing
weak opinions; it is expressing, per item, a probability
split within two tenths of a point of 50/50. The information
per item, in the choice form, is the entropy deficit from one
bit: at p = 0.5009 (the widest split the scale probe reaches),
H(p) is within 0.00001 of the 1-bit maximum. The probe's 300
items carry, in their pass-1 choice probabilities, almost no
per-item information about their own labels. That is the
quantity every downstream number inherits.

### Where the headline's variance lives

The headline is a mean of per-item Bernoulli correctness, so
its sampling variance is

    Var(headline) = p (1 - p) / n.

At the scale probe's headline p = 0.0467, n = 300: sd =
0.0122, a 95 percent half-width of 2.4 points. At the
including-uncertain read p = 0.5000: sd = 0.0289, half-width
5.7 points. The decided mass is tiny: 26 of 300 items are
decided at all, 14 of them correct, so the entire headline
rests on 14 items while the other 286 contribute variance
and no signal.

For a paired delta between two reads, the variance is
carried only by discordant items:

    Var(delta) = (number of discordant items) / n^2.

Measured on the stored pair scale probe against Stage A P0:
125 discordant items of 300 carry the whole delta variance
(sd 0.0373); the 175 concordant items contribute nothing.
Under re-judging, each item inside the flip zone contributes
flip variance q_i (1 - q_i) / n^2 with q_i its flip
probability. With all 300 scale-probe margins under 0.002,
the worst-case jitter sd of the headline is sqrt(300 * 0.25)
/ 300 = 0.0289, about 8.7 items; the measured noise floor of
2.1 to 2.4 points (6 to 7 items) sits inside that bound, and
the observed session deviation (3 flips, 1 net) sits inside
the floor. The tolerance conclusion: on this checkpoint, any
gate, bar, or leg stated tighter than about 7 items of
headline movement is measuring session weather. The corrected
reproduction gate (1 item on the headline, with the 297 of
300 agreement leg doing the real work) is correctly shaped
for exactly this reason: the agreement leg counts flips
directly instead of inferring them from a rounded proportion.

### What the second pass must add, in information terms

Pass 2 sees the caption plus the pass-1 probability state and
nothing else new (loop-test PRD, state block fixed verbatim).
It can therefore add exactly two kinds of information, and
the registered reads separate them:

1. A second sample. Re-asking the same questions re-draws
   from the model's conditional distribution given a state
   that now includes its own first answer. If the gain comes
   here, it is variance reduction and self-consistency, not
   new evidence.
2. Arbitration. The state block records whether the two forms
   agreed. Pass 2 can settle items the forms disputed by
   weighing the recorded split, a computation pass 1 did not
   perform.

The loop test measures the total and the companion
registration (2026-11-29, before Run 1) splits it: Group D,
items where the forms disagreed at THR_A in pass 1; Group A,
items where the forms agreed and the verdict was still
uncertain. Lift concentrated in D supports arbitration; lift
in A supports re-reading a shared prior; lift in neither, or
equal inside intervals, supports neither. The legs price the
total in decision units: leg 1 requires at least 138 of the
274 uncertain items resolved (uncertain below 137); leg 3
requires the resolutions not be bought by corrupting labels
(including-uncertain at or above 0.5000); leg 4 holds the
falsified floor (at or above 0.0811); leg 2 requires the net
decided-correct gain to clear its interval, which by the
discordance formula means

    net gain in items > 1.96 * sqrt(m),

where m is the number of items whose headline correctness
changes between passes. At m = 100 changed items the bar is
19.6 items (a delta of 0.0653); at m = 200 it is 27.7 items.
So the loop's information requirement is concrete: of the
items pass 2 touches, its resolutions must be right at least
about 20 net items more often than they are wrong, on the
items it changes, or the run reads as an abstention under the
decide rule whatever the point delta says. Given pass 1's
screen AUCs of 0.55 to 0.59 (loop-test PRD baselines), the
state pass 2 conditions on is itself weak, and the PRD prices
that in: anchoring on noise is a named falsifier branch, not
a surprise.

### The precision target, stated as an interval width

Target: a 95 percent half-width of 1 point (0.01) on the
headline, and of 2 points (0.02) on a paired delta. Required
n, from the variance formulas:

    unpaired:  n = 1.96^2 * p (1 - p) / w^2
      w = 0.01, p = 0.5:     n = 9,604
      w = 0.01, p = 0.0467:  n = 1,711
      w = 0.02, p = 0.5:     n = 2,401
    paired, discordance rate r:  n = 1.96^2 * r / w^2
      w = 0.02, r = 0.4167 (the measured scale probe against
      Stage A P0 discordance):  n = 4,002
      w = 0.05, r = 0.4167:     n = 641

Two routes reach the target, and they multiply. Route one is
n: the probe is 300 items because it was frozen at 300; the
validation carve behind it is larger, and every quadrupling
of n halves the width. Route two is the margin distribution:
the paired width is set by discordance, and discordance on
compressed checkpoints is set by the flip zone. If the share
of items with margin under 0.01 fell from 300 of 300 to under
about 30 of 300, the jitter contribution to the width falls
by roughly the same factor as quadrupling n, at no judging
cost. That share is a checkpoint property, not a probe
property: Arm W's reads, whose screen takes both calls and
whose compression index is 0.043 against 1.000, show the
distribution a checkpoint needs before margin-based
measurement means anything. The precision statement the board
registers: on a checkpoint with compression index at the
ceiling, no n available to this study buys a 1-point headline
width, because the binding constraint is the flip zone, not
the count; the order of work is margins first, then n.

## Accuracy and precision: the three changes that buy the most

Ranked by expected gain in decision accuracy per unit of
added complexity. Each carries its formula and its registered
test. All three are implementable with code and files the
study already has.

### Change 1. Promote boot_delta to the decision rule everywhere

Replace every point-against-line verdict on a judged read
with the decide rule of charge 3a: decide only when the
paired resampling interval excludes the comparator value;
otherwise report ABSTAIN with the interval and the
discordant count printed. Complexity added: one function
already written (audit_scorer.py boot_delta) and a verdict
convention. Expected gain: it retires, in one move, the three
knife-edge failure modes the record documents: a tolerance
under the item quantum (charge 2, A6), bars under the noise
floor (A5), and point gains inside their intervals reported
as gains (the +0.0500 cross-stage read). Registered test:
re-score the stored reads under the rule. Pass conditions,
fixed here: the corrected cross-stage P1A delta (+0.0500,
interval [-0.0533, +0.1533]) comes out ABSTAIN; the Stage B
P1A collapse still fires, on the structural test of charge
3c (decided 0.9800 against 0.4833, falsified decided-correct
0 of 148); Stage A P0's leg 2 firing stands (25 of 300, far
outside any interval around the at-most-2-item bar). If any of the
three flips the wrong way, the rule as specified is wrong and
returns to the board.

### Change 2. Fit discipline: no fitted alpha headlines without beating plain under the rule, and no fit may silence a panel member

The demotion of charge 3d, made general: any fitted threshold
or temperature is reported as the pair (plain, fitted) with
its fitting-cost ledger row in the same run, and it governs a
headline only if its delta against plain passes the decide
rule on the governed quantity and the no-silencing count
check passes (every form takes both calls; every class keeps
a decided-correct count or the loss is the headline). Formula
for the ledger row, as COMPRESSION_FITTING.md already
computes it: cost = fitted read minus plain read, on the
number the fit governs, on data the fit never saw.
Complexity added: one plain re-read per fit, which the ledger
already performs after the fact. Expected gain: the two
largest measured distortions in the study are fits: THR_B
moved the Stage B evidence headline by 0.3933 while silencing
the screen, and CAL-1 cost 0.2899 of held-out ECE. Both were
discovered by after-the-fact ledgers. This change moves the
ledger to the moment of fitting, where it can still stop the
read. Registered test: prospective. The next fitted artifact
anywhere in the study ships with its ledger row computed
before its first governed read; the test passes if the row
exists and the two conditions are printed beside the fit, and
the historical control is the THR_B row, which under this
change would have been stopped by the silencing check alone.

### Change 3. Measure and spend the margin distribution before buying items: permutation averaging at judging, compression screen as a precondition

Two halves, one change: stop reading single-draw
probabilities from compressed checkpoints as if they were
measurements. (a) Judging: raise n_permutations in VCFG from
1 to k = 4 and read the averaged choice probability

    p_bar(i) = (1/k) * sum over permutations of p(i, perm),

with the verdict and margins computed from p_bar. The study
already records option_order on every row and never uses it;
averaging over orders removes the position component of the
jitter before it reaches the verdict rule, and the margin
distribution of p_bar is the first margin distribution in the
study that could clear the gate knob's grid. (b) Precondition:
no margin-based or disagreement-based stratification is
registered as confirmatory on a checkpoint whose compression
index is at the ceiling (1.000); on such a checkpoint those
reads are descriptive in advance, which is the use dream 5
registered for the screen, enforced as a gate instead of a
lesson. Complexity added: k judging passes per item (judging
cost basis about 0.65 seconds per item per pass, loop-test
PRD) and one screen computation per checkpoint
(compression_fitting.py exists). Expected gain: the flip zone
is the binding constraint on every precision number in charge
4; this is the only change that shrinks it at the source.
Registered test: re-judge the frozen 300 probe on the scale
probe checkpoint at k = 4, same registered settings otherwise.
Pass conditions, fixed here: the reproduction deviations
against the stored pass-1 preds fall from 3 items toward 0
under the corrected gate (within 1/300, agreement at least
297 of 300, now applied to the averaged read as a methods
comparison, reported beside the single-draw read, never
instead of it); and the median top-2 margin of p_bar is
reported against the single-draw median of 0.0006, with the
share of items under margin 0.01 printed. If averaging does
not move the margin distribution, that is itself the result:
the compression is in the weights, not the decoding, and the
only remaining lever is n, priced in charge 4.

## The board's verdict

The study's arithmetic is sound and its decision layer is
not. Every number this board recomputed matched its record.
The failures are all of one kind: fixed cutoffs asked to do
the work of intervals, on distributions that sit an order of
magnitude under the cutoffs (margins to 0.0128 under a 0.20
knob), inside noise floors wider than the bars (2.00 points
against a 2.1 to 2.4 point floor), at resolutions finer than
the item quantum (0.0033 under 1/300). The delta layer costs
almost nothing: the interval function exists, the quantum rule
is one sentence, the structural collapse test is a count the
scorer already emits, and the fit discipline is a ledger the
study already writes, moved earlier. What it buys is the
property the whole hypothesis exists to demand of other
people's numbers: a decision that states how much room it
had to be wrong, and abstains when the room is the whole
interval.

Filed beside this report: three research-brain findings for
the top three defects (sub-quantum and sub-floor alphas; the
inert gate knob and the gate's hidden second alpha layer; fit
criterion mismatch, priced only after the fact).

## Supplement, 2026-11-29 (required by finding faa6e1ad)

Swarm run 428c5272 (2026-11-29 17:20 EST) passed this board
as a synthesis only with a supplement required. The board's
proposals stand as written; this supplement adds a missing
basis, corrects two numbers in place, restates two
comparisons under a corrected bar, and adds two omitted
rows to the alpha inventory. It rewrites no proposal, no
must-check item, and no verdict. Sources added:
MATH_AUDIT_GATES.md (math audit 2), MATH_AUDIT_SCORING.md
(math audit 1), and TEMPERED_RESCORING_2026-11-29.md.

### S1. The missing basis: audit 2 Flag 3 and the tempered rescoring

The documents-read list at the head of this board names
MATH_AUDIT_TRAINING_RACE.md and no other math audit. The
largest finding of the day sits in the audit it does not
name: math audit 2, Flag 3 (finding e1332992, high). Its
substance, in one paragraph. fit_calib.py fitted the
Amendment 6B.2 thresholds over temperature-scaled scores:
its candidates are the values of apply_temp(p, T) on the
calibration slice, and its reported balanced accuracies are
the tempered rule's. Every scorer in the record then
applied the stored thresholds to the raw fake
probabilities, and no probe read applies the fitted
temperatures. Converted to raw units, the fitted rules
are Stage B pair 0.5015, evidence 0.5006 (not 0.5456,
0.52) and Arm W pair 0.8483, evidence 0.0134 (not 0.5849,
0.2981). Scored on their own calibration slices, the rules
as applied earn balanced accuracy 0.50 and 0.50 (Stage B)
and 0.55 and 0.45 (Arm W), against the fitted 0.63, 0.58,
0.61, 0.51. TEMPERED_RESCORING_2026-11-29.md then scored
the rule the fit actually specified, beside the recorded
rows, marking every restated number
RESCORED-UNDER-SPECIFIED-RULE. Section S2 states what
that rescoring does to this board.

### S2. What the rescoring does to the board's THR_B treatment and to sentences that rest on the applied rule

Charge 3d demotes THR_B to a sensitivity read that may
headline only if two conditions hold: its delta against
plain passes the decide rule, and it silences no panel
member. The demotion stands. Its stated ground does not.
Charge 3d argues that THR_B "fails the second condition
on the stored reads (screen fake calls 0 of 300 on all
four arms)", and that on demotion "the plain read (P1A
headline 0.1067, uncertain 253) would stand as the Stage B
result". Both sentences describe the applied rule. Under
the specified rule the screen takes both calls on every
Stage B arm (fake calls 7, 134, 134, 107 of 300 across
P0, P1A, P2A, P1B), so the no-silencing condition passes
and the demotion cannot rest on silencing. It rests on
the first condition alone, plus the criterion mismatch of
section A2 (a threshold selected by balanced accuracy on
a 100-item slice, a proxy for the quantity it governs),
which is true under either convention. The fitted read
that would stand beside plain is also a different read
than the board priced: headline 0.3200, uncertain 128
(RESCORED-UNDER-SPECIFIED-RULE), not the applied 0.5000
with 6 uncertain. Whether that read may headline is
undecided until the convention choice the audit named is
made (temper the probe scores, or convert the thresholds
to the raw equivalents above) and the decide-rule check
is run on the specified rule's delta; the fitting-cost
ledger's restated favourable delta for that check is
+0.2133, not the +0.3933 this board cites in A2 and in
Change 2, and it was not bought by silencing anything.

The sentences in this board that rest on applied-rule
reads, named so none is left standing silently:

- Section A2's fitted column (P1A headline 0.5000,
  uncertain 6, the screen calling fake on 0 of 300 items
  on all four arms, phi not defined on any Stage B arm)
  and its step (3) mechanism ("one form's entire call
  range") are applied-rule facts. Under the specified
  rule: headline 0.3200, uncertain 128, screen two-sided
  on every arm, phi defined. A2's step (1), (2), and (4)
  argument about the selection criterion is unaffected.
- Section A2's false-decision quantity under THR_B, the
  gated delivered selective risk 0.4798 (83 wrong of 173
  decided), is an applied-rule read of the gated mode and
  carries that convention with it.
- The must-check table's row 6 ("THR_B's governed numbers
  priced plain beside fitted") describes the fitting-cost
  ledger, whose row 4 priced the applied rule. Restated
  under the specified rule (TEMPERED_RESCORING_2026-11-29.md):
  the silencing cost disappears, the favourable headline
  delta halves to +0.2133 and still fires the ledger's
  kill condition, and the leg 1 cost flips sign (the fit
  makes the P1A leg 1 gap 32.00 points better than plain,
  not 10.33 worse).
- Charge 3c's structural collapse test and Change 1's
  pass condition cite Stage B P1A as the type case with
  applied-rule numbers: decided fraction 0.9800 against
  the comparator's 0.4833, falsified decided-correct 0 of
  148. Under the specified rule the same arm decides 172
  of 300 (0.5733) against its rescored comparator's 150
  of 300 (0.5000), and its falsified headline-correct
  count is 4 of 148, not 0. The structural test as
  written (a gold class with decided-correct count
  exactly 0) therefore fires on Stage B P1A under the
  applied rule only, and Change 1's pass condition that
  cites that firing is convention-dependent in the same
  way. The collapse itself is visible under both rules
  on the choice side, which no threshold convention
  touches: the arm labels nearly every item pristine and
  its falsified headline read sits at the floor in both
  conventions (0 of 148 applied, 4 of 148 specified).
  This supplement states the dependence; it does not
  amend the test, which is a proposal and stands.
- Section A7 already records that the Stage B fit file's
  temperatures (0.0328, 0.03; Arm W 5.02) are applied by
  no stored read. The board did not draw the consequence
  Flag 3 draws: the thresholds fitted on those tempered
  scores inherit the same non-application, which is the
  defect S1 records.

### S3. Leg 2's bar, corrected, and the two comparisons restated

The registered leg 2 bar is lost-correct under 1 percent
of items. At n = 300, 1 percent is 3 items, and "under"
admits at most 2. This board stated the bar as 3 items in
four places; each is corrected in place (errata below).
The two comparisons that used the loosened bar, restated
under the correct one:

The corrected gate's agreement leg. The board note's
corrected reproduction gate requires agreement of at
least 297 of 300, which permits up to 3 item deviations
between two reads of the same items. Leg 2's bar permits
at most 2 lost-correct items. The agreement leg is
therefore looser than leg 2's whole allowance: a
re-judged read can pass the reproduction gate while
differing from the stored read by more items than the
bar contains. Passing the corrected gate cannot certify
a leg 2 count near the bar; the two instruments measure
different things at different resolutions, and the gate
is the coarser of the two exactly where leg 2 is finest.

The jitter comparison. Charge 3b said the bar and the
observed session jitter "are the same size" (3 items and
3 items). Corrected: the bar admits at most 2 items and
the reproduction attempt's deviation count was 3 items,
so the one observed session deviation exceeds the whole
bar. A leg 2 count anywhere in the bar's own range (0, 1,
or 2 lost items) on a fresh-judged read sits inside a
single session's observed deviation of the line, and
only counts well above that scale are decidable on one
session. Stage A P0's firing (25 of 300) is far above it
and stands unchanged, as A5 already held. Reviewed and
standing as written: this board's other uses of the
3-item figure (A5's "within 3 items or 2.4 points of a
bar", charge 3b's "one point is 3 items", charge 3c's
flip-distance jitter scale, Change 3's "fall from 3 items
toward 0") state the deviation count or a distance, not
the bar, and are correct as they stand.

### S4. Alpha inventory additions

Two cutoffs the inventory omits, given the same treatment
as A1 to A8: where each is set, what it governs, and
whether its implied error rate is ever stated or checked.

A9. THR_W, the Arm W fitted thresholds (0.5849 pair-only,
0.2981 evidence). Set in wiki_calib_fit.json by
fit_wiki_calib.py on preds_calib_wiki.jsonl (100 items
per form, 50 and 50), with fitted temperatures 5.02 and
5.02 and fitted balanced accuracies 0.61 and 0.51. They
govern every Arm W probe read, including the fitted read
whose leg 1 gap (15.67 points, applied rule) Amendment 1
copied as the band's collapse edge. Same species as
THR_B: selected by balanced accuracy on a small slice, a
proxy, never stated as an error rate on a delivered read,
and subject to the same Flag 3 defect, since the fit ran
on scores tempered at T = 5.02 while the scorers apply
the thresholds raw (raw equivalents 0.8483 and 0.0134;
the applied rules earn 0.55 and 0.45 on their own
calibration slices, against plain-rule 0.56 and 0.44).
One coordinate is worse than a proxy: the evidence
threshold is the end of a flat ridge (math audit 2,
Flag 7), the same fitted balanced accuracy holding
across raw equivalents from 0.0134 to 0.9951, so that
coordinate of the operating point is not identified by
the fit at all. The implied false-decision quantity
under THR_W was never stated as a target, and the first
read of the specified rule's quantities is the
rescoring run as a correction, not a fit-time check:
Arm W P1A loses 79 correct labels against its rescored
comparator (34 recorded under the applied rule) and its
leg 1 gap is 15.33 points, below the 15.67 edge its own
applied read set.

A10. The Phase 3 frozen tau (0.65). Set in
frozen_phase3.json, frozen before the read, with the
frozen temperature T = 2.4617. It governs the Phase 3
noul confirmation read: the threshold applied to the
score sigmoid(gap / 2.4617) computed from the capture
file's wording logits (math audit 1, Flag 1, settled).
At tau the registered read carries AUC 0.8730, accuracy
0.7967, alpha 0.2556, ECE 0.0713. The freezing is the
clean pattern of A7a; the defect is that the operating
point's implied quantities are score-relative and no
registered text said so. The same tau applied to the
other stored score for the same items, the preds file's
fake_probability column, gives accuracy 0.8000 and alpha
0.3889: the implied alpha at the same cutoff moves by
0.1333 with the choice of score variable. The tau's
error quantities were checked only after a later
recompute mixed the two scores and the read was flagged
DISPUTED; audit 1 settled which score the frozen point
belongs to, and its citation rule (any Phase 3 number
names its score variable) is the check this cutoff was
missing.

One line the inventory also omits: the stack's one
implicit significance level. Every interval this board
and the study quote is boot_delta's 95 percent interval,
so the decision layer of charge 3 runs at alpha 0.05.
It is carried by the resampling machinery and stated
nowhere in the inventory; it is stated here.

### S5. Further errata named in the finding's evidence

Two items from finding faa6e1ad's evidence that the
charges above do not cover, recorded here and not edited
in place, since only the two numeric corrections of the
errata list were made in the original text.

The CAL-1 fit split. The must-check table (row 6) and
section A7 give the CAL-1 temperature fit as run on 105
items. Math audit 1's variable table gives the fit as
run on the 210-item calibration split
(runs/full_soft_ce_735_calibrated/calibration.json). The
105 figure is the tune partition size used elsewhere in
the record. The board's CAL-1 argument (a fit that
failed its held-out check) does not rest on the split
size, and no number derived from it moves.

The CAL-1 cost figure. With the raw ECE corrected to
0.1060 (errata items 1 and 2), the cost stated in A7 and
in Change 2, 0.2899, was computed from the uncorrected
0.1056; against the stored-file value the difference is
0.2895. The figure is left in place and flagged here.
No verdict moves: math audit 1, Flag 3, holds the same
of the ECE correction itself.

### Errata list

Corrected in place in the original text, and listed here:

1. Must-check table, row 6 (calibration fits): CAL-1
   held-out raw ECE "0.1056" corrected to "0.1060", the
   value the stored files give under both of the study's
   binnings and in the study's own metrics file (math
   audit 1, Flag 3).
2. Section A7 (temperature fits): the same value,
   "0.1056" corrected to "0.1060", same source.
3. Must-check table, row 9 (hypothesis legs): leg 2's
   bar "at n = 300 is 3 items" corrected to "admits at
   most 2 items", and its comparison to the reproduction
   deviation count restated (the count exceeds the bar).
4. Section A5 (the leg bars): the same bar corrected in
   place, same restatement.
5. Charge 3b (tolerances in item quanta): "lost-correct
   at most 3 items at n = 300" corrected to "at most 2
   items", and "the bar and the observed session jitter
   (3 items) are the same size" corrected to "the bar is
   smaller than the observed session jitter (3 items)".
6. Change 1 (registered test pass conditions): "the
   3-item bar" corrected to "the at-most-2-item bar".

Recorded in this supplement, not edited in place:

7. The documents-read list: MATH_AUDIT_GATES.md and
   TEMPERED_RESCORING_2026-11-29.md added as basis (S1),
   with MATH_AUDIT_SCORING.md the source for errata
   items 1 and 2 and for inventory row A10.
8. The THR_B demotion's stated ground (silencing) and
   the board sentences resting on applied-rule reads
   (S2): the demotion stands, its decisive condition
   does not hold under the specified rule, and the
   affected sentences are named one by one.
9. The leg 2 comparisons (the corrected gate's
   agreement leg, the jitter comparison) restated under
   the corrected bar (S3).
10. Alpha inventory rows A9 (THR_W) and A10 (the Phase 3
    frozen tau) added, with the stack's implicit alpha
    0.05 stated (S4).
11. The CAL-1 fit split (105 in the board, 210 in math
    audit 1) and the CAL-1 cost figure (0.2899, computed
    from the uncorrected ECE) flagged (S5).
12. Correction applied 2026-11-29 under the owner's fix
    order, closing the first half of item 11: the board's
    three statements of the CAL-1 fit split (must-check
    row 6 and section A7, two places) now read 210 items,
    the value in the run's own calibration.json
    (n_calib 210, mainrun_artifacts/runs/
    full_soft_ce_735_calibrated/calibration.json) and in
    math audit 1. The 105 figure was the tune partition
    size carried into the wrong sentences. The cost
    figure's flag in item 11 stands as flagged.

What survives, unchanged: every proposal in charges 3
and 4 and the accuracy section, every must-check item
that traces, and the board's verdict sentence, with one
addition the rescoring forces: of the decision layer's
documented defects, the largest single one, the
silencing of the screen under THR_B, is a property of
the applied rule, not of the rule the fit specified.
