# First-principles test sweep, 2026-11-29

Owner order, 2026-11-29 17:58 ET: do as many practical tests as
possible matched with the theory, and test the truth of every
first-principles hypothesis made. Desk work, $0, this VM, stored
files only. This pass runs tests and returns verdicts. It does not
redo the fix ledger's fixes; where the fix pass ran the same named
test independently, the two computations are cross-checked at the
end of this file.

Sources of claims: the deep math review board and its supplement
(DEEP_MATH_REVIEW_BOARD_2026-11-29.md), the three math audits
(MATH_AUDIT_SCORING.md, MATH_AUDIT_GATES.md,
MATH_AUDIT_TRAINING_RACE.md), the deep idea pass
(DEEP_IDEA_MATH_PHYSICS_2026-11-29.md), and the dream and
registration desk legs in swarm_tests/ (G2 independence, X2
context-scoped reads).

Conventions. Every fitted threshold in this sweep is the value
recorded in the original fit files (the .orig copies): Stage B
(0.5456, 0.52) at temperatures 0.0328 and 0.03; Arm W (0.5849,
0.2981) at temperature 5.02. The working fit files now carry the
adopted raw equivalents (sibling fix, owner order 17:52 ET), so
nothing in this sweep reads thresholds from them. The applied
rule means the stored thresholds on the raw fake probabilities,
which is how every stored read was produced. The specified rule
means the fake probabilities tempered at the fitted temperatures
first, then the stored thresholds, which is the tempered
rescoring's procedure. Paired resampling uses 10,000 resamples
and seed 20261122 throughout, one fresh stream per delta, the
scorer's own delta function where the record's code provides one.
Recorded values are never edited; every disagreement is named.

Verdict tally: 26 tests carried to a verdict. 17 HOLDS, 9 FAILS.
13 further claims are UNTESTABLE AT DESK, each with its one-line
reason in section 6. The next-session test queue in section 7 has
16 items.

## 1. The board's registered re-scoring test and the demotion

Source: DEEP_MATH_REVIEW_BOARD_2026-11-29.md, charge 3 and its
supplement (sections S1 to S5). Script: sweep_board.py. Output:
sweep_board_out.json.

### T1. Cross-stage P1A reads ABSTAIN under the delta decide rule

Registered pass condition (a): the corrected cross-stage P1A
delta, Stage B P1A against Stage A P1A at plain thresholds,
recomputed under the decide rule, reads ABSTAIN with the recorded
interval. Computation: per-item headline correctness for both
arms from the stored prediction files, paired resampling on the
difference. Result: delta +0.0500, interval [-0.0533, +0.1533],
exactly the registered expectation. The interval covers zero.
Verdict: HOLDS.

### T2. The Stage B collapse fires on the structural test

Registered pass condition (b), as corrected by the supplement:
the type case (Stage B P1A against its own stage's P0) satisfies
the structural test under the applied rule; the supplement states
the test as written does not fire under the specified rule, and
this sweep measures both. Computation: decided fractions and
per-class decided-correct counts under each rule. Applied rule:
the arm decides 0.9800 of items against the comparator's 0.4833,
and its falsified decided-correct count is 0 of 144 decided. The
test fires. Specified rule: the arm decides 172 of 300 (0.5733)
against the comparator's 150 of 300 (0.5000), and its falsified
headline-correct count is 4 of 148. The test does not fire.
Verdict: HOLDS, under the applied rule only, exactly as the
supplement corrects it. The collapse itself stays visible on the
choice side under both rules (falsified headline-correct 4 of 148
specified, 0 of 148 applied); what changes with the rule is
whether the structural signature, decided fraction above the
comparator's plus a zero decided-correct class, is present.

### T2b. The board's Arm W mirror sentence

The board's text says Arm W's mirror is the same test with the
classes swapped. Conditions: the registered test's own form,
applied to Arm W P1A against Arm W P0. Computation: applied rule,
the arm decides 0.7900 against the comparator's 0.9467, so the
decided-fraction leg points the other way, and per-class
decided-correct counts are pristine 51 of 116 decided and
falsified 82 of 121 decided: no zero class. Specified rule:
decided 0.5467 against 0.7000, pristine decided-correct 6 of 73,
falsified 82 of 91: again no zero class. Arm W's damage sits in
leg 2 (34 labels lost applied, 79 specified), not in the
structural signature. Verdict: FAILS, under both rules. The
mirror sentence should not be cited; Arm W is a leg 2 case, not
a structural-collapse case.

### T3. Stage A P0's leg 2 firing stands

Registered pass condition (c): the control's lost-correct count
against its own forced read exceeds the registered bar of at
most 2 items of 300. Computation: forced-correct 154,
headline-correct 129, lost-correct 25. Verdict: HOLDS. The
firing stands, and with it the owner's control decision of
2026-11-29 (leg 2 stands as registered; the fire is a true
read).

### T4 and T5. The THR_B demotion's two conditions

Charge 3d demotes THR_B to a sensitivity pair that may headline
only if two conditions both pass: (1) its delta against the
plain read passes the decide rule on the quantity it governs,
and (2) a no-silencing count check passes. Scored here on the
Stage B P1A headline delta, fitted minus plain, and on the
screen's fake-call counts across all four Stage B arms, under
each rule in turn.

Condition 1 passes under both rules. Applied delta +0.3933,
interval [0.3367, 0.4533]. Specified delta +0.2133, interval
[0.1667, 0.2600]. Plain headline 0.1067. Both intervals exclude
zero.

Condition 2 splits by rule. Applied: the screen calls fake on 0
of 300 items on every Stage B arm; the minimum call count is 0;
the condition fails. Specified: fake calls are 7, 134, 134, 107
of 300 across P0, P1A, P2A, P1B; the minimum is 7; the condition
passes.

Verdicts. Under the applied rule, the demotion HOLDS: condition
2 fails, so THR_B may not headline. Under the specified rule,
the demotion FAILS: both of the board's own conditions pass, so
a specified-rule fitted read could headline under charge 3d's
terms. The demotion is convention-dependent, which is the open
choice math audit 2 named. One consequence is now live: the
convention adopted on 2026-11-29 (raw-equivalent thresholds in
the working fit files) makes the specified rule's reads the
operative ones, so under the adopted convention the demotion's
second condition no longer bites and its first condition passes.
Whether the demotion stands as a rule is an owner or board
decision; this sweep's finding is that it cannot be stated
without naming the convention.

### Board charges not scored here

Change 2 (fit discipline) registers a prospective test: it
attaches to the next fitted artifact anywhere in the study. No
new fitted artifact exists since the registration, so there is
nothing to score. It is carried in the queue (item 15), not
counted as untestable at desk, because its blocker is an event,
not a machine. Change 3 (permutation averaging at judging,
k = 4) needs re-judging and is queue item 1.

## 2. Math audit 1 (scoring): the desk items

Script: sweep_audit1.py. Output: sweep_audit1_out.json. Items 2,
3, 5 and 6 of the audit's should-be-tested list are untestable
at desk; see section 6.

### T6. The Phase 3 citation test

Claim (audit 1, should-be-tested item 1): the settled Phase 3
record reproduces on its own capture score, and the rival line
reproduces on the prediction file's fake probability column, so
a citation that names its score variable is exact on either.
Conditions: both lines reproduce to 4 decimals from their own
files. Computation: from capture_val_S.jsonl, the score
sigmoid(gap / 2.4617) gives AUC 0.8730, accuracy at tau 0.7967,
alpha at tau 0.2556, ECE 0.0713, matching the stored line in
full. From preds_val_S.jsonl, the fake probability column gives
AUC 0.8775, accuracy at tau 0.8000, alpha 0.3889, ECE 0.1044,
also matching in full. Verdict: HOLDS. The citation rule the
board proposed (name the score variable) is sufficient; both
lines are internally exact.

### T9. The drill deltas at 10,000 resamples

Claim (audit 1, item 4): the G12 screen's registered deltas were
computed at 2,000 resamples under a second convention; at the
study's 10,000-resample convention no registered verdict changes
side. Conditions set by the audit's framing: every variant's
point is unchanged and every interval keeps its side. The
intervals are recomputed with the drill code's own procedure at
10,000 resamples (fresh stream inside each call, percentile
positions at 2.5 and 97.5 percent of the resample count).
Results: W1 -0.1533 [-0.2467, -0.0600]; W2 -0.1867 [-0.2867,
-0.0867]; W3 -0.2067 [-0.3100, -0.1033]; W4 -0.1267 [-0.2300,
-0.0233]; W5 -0.2033 [-0.3067, -0.1000]. Every point matches
the stored point exactly; every interval still excludes zero on
the negative side. Verdict: HOLDS. G12's verdict (every variant
fails the raw-gain leg) is not an artifact of the resample
count. The two-convention footnote the audits asked for is still
owed in the papers; the numbers no longer depend on it.

### T12. The test delta interval

Claim (audit 1, item 7): the MMFakeBench test macro-F1 delta's
recorded interval [0.3853, 0.4108] reproduces from the two
stored test prediction files. Conditions set in this pass,
before computing: the point matches +0.3983 exactly, the
interval excludes zero, and both endpoints land within 0.0002
of the stored endpoints (two units in the fourth decimal, set
because the re-simulation already recorded a one-unit stream
deviation on the upper endpoint under a different draw stream).
Computation: 9,999 paired items, macro-F1 recomputed per
resample, numpy stream seed 20261122. Result: winner macro-F1
0.6020, baseline 0.2037, point +0.3983 exact, interval [0.3853,
0.4109]. Endpoint deviations 0.0000 and 0.0001. Verdict: HOLDS.
The study's headline delta carries a verified interval that
reads DECIDE under the board's delta layer.

## 3. Math audit 2 (gates and thresholds): the desk items

Scripts: sweep_audit2.py. Output: sweep_audit2_out.json. Item 1
(tempered rescoring) was already run before this sweep; item 6
is T18 below; items 4 and 5 need the GPU (section 6).

### T13. The tempered rescoring's advance predictions

Audit 2 predicted, before the rescoring ran, where the specified
rule would land: Stage B P1A leg 1 gap 7.33 points (zone B) and
Arm W P1A gap 15.33 points (zone C). Verification against the
rescoring's stored results file: both values are present exactly
as predicted, and the swarm pass of 17:30 ET verified the same
independently. Verdict: HOLDS (already run; confirmed here
against the stored output, not rerun).

### T14. The extended-range temperature refit

Claim (audit 2, Flag 4 and should-be-tested item 2): three of
the four fitted temperatures are search walls, not optima.
Conditions: refit each form on a log-spaced grid from 0.005 to
50; a stored temperature is a wall if the extended argmin sits
at or beyond the original bracket's edge, or the loss is still
falling at the grid's top. Scored per form.

Stage B pair only: extended argmin 0.0333, loss 0.6897, equal to
the loss at the stored 0.0328. The stored value is the interior
optimum. The wall claim FAILS for this form, which is the one
form audit 2 itself exempted; the sweep confirms the exemption
numerically.

Stage B evidence: extended argmin 0.0159, loss 0.6877 against
0.6889 at the stored 0.03. The optimum sits below the original
search's reachable bracket, so the stored value is the bracket
wall in substance. The gain is 0.0012 nats, tiny, consistent
with Flag 5's flat surface. Verdict: HOLDS.

Arm W pair only: extended argmin 11.3698, loss 0.6861 against
0.6962 at the stored 5.02. Verdict: HOLDS (wall).

Arm W evidence: the loss is still falling at the grid's top
edge; argmin at 50, loss 0.6984 against 0.7729 at the stored
5.02. No interior optimum exists in range. Verdict: HOLDS
(wall), in the stronger form: the fitted point is not merely at
a wall, the surface has no optimum to report on this slice.

### T15. Split-half threshold transfer

Claim under test (audit 2, Flags 5 and 7, should-be-tested item
3): the fitted thresholds, fit on one half of a calib slice,
beat the plain 0.5 rule on the held half, in both directions.
The audit's suspicion was that they cannot; the deep idea's E-E
pass found the fitted temperature does not transfer across
halves while the delivered rule mostly does. Conditions set in
this pass, before computing: a form's operating point HOLDS if
the fitted rule's held-half balanced accuracy beats the plain
rule's in both directions; a tie is not beating. Halves of 50
from a seeded shuffle of each form's 100 calib rows; the fitted
rule is scored as specified (temper, then threshold).

Stage B pair only: direction 1 fits temperature 0.03, threshold
0.5498 (in-sample 0.68), held 0.58 against plain 0.48. Direction
2 fits 0.4357, 0.5034 (in-sample 0.58), held 0.68 against plain
0.52. Beats plain in both directions. Verdict: HOLDS.

Stage B evidence: direction 1 fits 5.02, 0.5127 (in-sample
0.62), held 0.58 against 0.52. Direction 2 fits 0.03, 0.5498
(in-sample 0.56), held 0.54 against 0.50. Beats plain in both
directions. Verdict: HOLDS.

Arm W pair only: direction 1 fits 5.02, 0.5691 (in-sample 0.54),
held 0.56 against 0.54. Direction 2 fits 5.02, 0.6472
(in-sample 0.60), held 0.58 against plain 0.58: a tie. Verdict:
FAILS. The operating point does not beat plain in both
directions on this form.

Arm W evidence: direction 1 fits 5.02, 0.5247 (in-sample 0.52),
held 0.50 against 0.48. Direction 2 fits 5.02, 0.4981
(in-sample 0.54), held 0.50 against 0.40. Beats plain in both
directions. Verdict: HOLDS, with the unsmoothed note that both
held values sit at 0.50, the chance level for balanced
accuracy: the rule transfers, and what transfers is a rule at
chance on this form.

Overall: the blanket suspicion that fitted thresholds cannot
beat plain on held data fails for three of four forms. The wins
are 0.02 to 0.06 of balanced accuracy on 50-item halves, inside
the noise audit 2 itself flags (a standard error of about 0.07
near chance). The honest summary is the E-E rider at threshold
scope: the parameter does not travel (split halves fit
temperatures of 0.03 and 5.02 on the same slice), the delivered
rule's small edge over plain mostly does, and on Arm W pair only
it does not.

### T18. The fit artifacts' self-consistency

Claim (audit 2, item 6): the stored fit artifacts reproduce
their own reported balanced accuracies from their stored
(rounded) values. Conditions: recompute each form's balanced
accuracy from the original fit file's stored temperature and
threshold on its own calib slice; the claim holds for a form if
the recomputed value equals the reported value at 2 decimals.
Results: Stage B pair only 0.63 against 0.63 reported, matches.
Stage B evidence 0.55 against 0.58. Arm W pair only 0.60
against 0.61. Arm W evidence 0.50 against 0.51. Verdict: FAILS
on three of four forms, with exactly the deltas audit 2's Flag 6
recorded. The fix pass has since coded the standing assertion
into the fit scripts; the stored originals still fail it, which
is the record this test was asked to settle.

### T19. The EvidenceGate knob sweep on Arm W

Claim (audit 2, item 7; board alpha inventory row A3): the gate
knob is inert on the compressed stages because every margin
sits under the grid; on the one uncompressed checkpoint (Arm W,
stored predictions) the knob has a working range. Conditions
set in this pass, before computing: the claim HOLDS if the
fitted-rule fire count at knob 0.50 exceeds the count at knob
0.05 by at least 30 items, with the margin distribution printed.
Computation: Arm W P0 margins have median 0.6566, maximum 0.948,
and only 4 of 300 under 0.013. Fire counts (margin under the
knob, or the P0 verdict uncertain at the fitted thresholds as
applied) rise at every grid point: knob 0.00 fires 16, 0.05
fires 20, 0.10 fires 22, 0.15 fires 26, 0.20 fires 33, 0.25
fires 42, 0.30 fires 47, 0.35 fires 58, 0.40 fires 68, 0.45
fires 75, 0.50 fires 88. The margin leg alone rises from 0 to
87. The spread is 68 items, above the 30-item condition.
Verdict: HOLDS. At the registered knob 0.20 the gate fires on
33 of 300 on Arm W, against 300 of 300 on both compressed
stages: the knob works where margins exist. The delivered-risk
half of the item is untestable at desk for Arm W, because no
gated mode is stored for Arm W (its results file carries
per-arm accounting only) and rebuilding one needs the wiki
arbitration assembly; that half is recorded as a partial, not
scored against the claim. Under the adopted raw-equivalent
thresholds the fix pass measured the same sweep's fire rates at
0.31 to 0.42; the direction agrees.

## 4. Math audit 3 (training and race): the desk items

Script: sweep_audit3_dreams.py. Output:
sweep_audit3_dreams_out.json. The base-identity, first-batch,
band-width and compression-prospective items are untestable at
desk (section 6). The refit under both last-4 readings rides
Run 2 (queue item 11); its ambiguity is already closed by
naming.

### T24. The race detection limit

Claim (audit 3, race power flag; board must-check row 10;
pipeline failure 7.8): the sufficiency race's win bar rests on
14 items, so the probe cannot separate typed signals across a
wide range of true quality; a tie is the likely outcome.
Conditions set in this pass, before computing: the claim HOLDS
if the paired resampling half-width of an AUC difference on
these items is at least 0.04 (the full spread of the record's
screen AUC family, 0.55 to 0.59); FAILS below that. The 14 must
print beside the verdict: the stored scale probe pass-1 read
has 286 failures and 14 decided-correct non-failures at THR_A.

Computation: the disagreement trigger's score (the race PRD's
trigger 1: the absolute difference between the choice form's
falsified probability and the screen's fake probability)
against failure labels gives AUC 0.8445, interval [0.7262,
0.9453]. A second stored signal, the negative top-2 choice
margin, gives 0.5360. Their paired difference is +0.3086,
interval [0.0863, 0.5216], half-width 0.2176. Each non-failure
carries 1/14, about 0.0714, of its class's pair mass.

Verdict: HOLDS, by a wide margin. The smallest AUC difference
this probe can certify between two signals is about 0.22. Any
race verdict whose margin is smaller than that is inside the
probe's resolution, whatever the point values say. One honest
note: the disagreement AUC is high partly by construction,
because the failure label contains the abstentions and
disagreement is close to the abstention rule itself. The
detection-limit number, which is this test's product, does not
depend on that: it is a property of 14 items in the small
class.

### T26. Effective votes beside a marginal-matched control

Claim (audit 3, Flag 7): the formula 2/(1 + phi) reads marginal
imbalance as independence; the scale probe's 1.953 effective
votes are partly an artifact of its firing rates (298 of 300
against 24 of 300). Desk leg: permute one form's calls within
its own marginal (10,000 permutations, seed 20261122), which
keeps both firing rates and destroys the pairing, and print the
effective count under that null beside the observed. Conditions
set in this pass, before computing: the artifact claim HOLDS
for an arm if the null reproduces the observed count (null
median within 10 percent of observed, or observed inside the
null's central 95 percent); it FAILS where the observed count
sits far under the null, because there the pairing itself
carries the discount. The recomputed cells first reproduce the
census exactly on every spot-checked arm.

Scale probe P0: cells 24, 274, 0, 2; observed 1.9528; null
median 1.9528; null central 95 percent [1.9528, 2.2905]. The
null lands on the observed value: with the pairing destroyed
and only the marginals kept, the count is the same. Verdict:
HOLDS. On this arm the pairing contributes nothing measurable
beyond the marginals, which is Flag 7's suspicion confirmed in
its strong form. (The fix pass's 2,000-shuffle null, mean
2.0088, agrees in substance.)

Stage A P1A: cells 224, 49, 7, 20; observed 1.4475; null median
2.0117; null central 95 percent [1.7659, 2.2638]. The observed
count sits far under the null. Verdict: FAILS. The discount on
this arm is real pairing, not marginals.

Arm W P0: cells 266, 9, 7, 18; observed 1.2021; null median
2.0213. Verdict: FAILS, same reason.

Arm W P1A: cells 147, 2, 61, 90; observed 1.2257; null median
2.0089. Verdict: FAILS, same reason.

Stage A P0's phi is undefined in the census because the
screen's marginal is constant (it calls fake on all 300 items
at THR_A); the recomputation reproduces the undefined value
exactly. Net: the artifact claim is true of exactly the arm
Flag 7 named, and false as a general statement about the
formula's reads in this study. The direct count (cross-
checkpoint agreement 0.110) remains the cleaner evidence for
the shared-weights point, as audit 3 said.

## 5. Dream desk legs

### T27. X2's remaining slice: the Stage B gated read, scoped

X2 (context-scoped guarantee read) was done at Stage A scope:
the pooled gated selective risk 0.4559 hid a spread, binding
evidence best at 0.3750, no evidence worst at 0.4886. The
remaining slice is the same scoped read on the Stage B gated
mode. Conditions set in this pass, before computing: the
context-scoping claim HOLDS on Stage B if the binding stratum's
delivered risk is under the no-evidence stratum's and the
spread across strata is at least 0.05; FAILS if the ordering
reverses or the spread is under 0.02. Cells with a decided base
under 30 are descriptive only (the desk debt rule). The rebuild
first reproduces the stored Stage B gated pooled read exactly:
0.4798, 83 wrong of 173 decided.

Scoped results, Stage B gated mode, applied rule. Binding
evidence: 0.5692 (37 wrong of 65 decided). Corroboration only:
0.3818 (21 of 55). No evidence: 0.4717 (25 of 53). The ordering
reverses against Stage A: on Stage B the binding stratum is the
worst, not the best, and the spread (no-evidence minus binding)
is -0.0975. By outlet: Guardian 0.5823 (46 of 79), USA Today
0.4250 (17 of 40), Washington Post 0.3750 (12 of 32), BBC
0.3636 (8 of 22, descriptive only).

Verdict: FAILS. The Stage A pattern (binding best) does not
reproduce on Stage B; it inverts. Two cautions ride with the
verdict. The strata decide at very different rates on Stage B
(binding decides 65 of its 73 items, corroboration only 55 of
120), so the scoped risks are read on differently filtered
sets. And this is an applied-rule read: under the specified
rule the Stage B gated numbers move, as the rescoring showed
for the pooled read. What survives both cautions is X2's core
claim, that the pooled number is context-scoped and hides a
spread: the spread on Stage B is 0.19 of risk between strata.
What fails is the direction Stage A suggested.

### Desk legs already run before this sweep (not recounted)

The G1 per-class restatement, G3 firing-conditional delivery,
G5 reason census first step, E3 evidence hygiene census, D4
temporal census and the X3 coherence grade were run by the
List B and fix passes on 2026-11-29 and stand on their own
files. The G2 cross-checkpoint form was computed by the census
pass (agreement 0.110) and is used inside T26. S1's desk legs
were run by the S1 test. The deep idea's six hypotheses each
ran their desk legs in that pass (E-A to E-E); E-F is the
two-runtime experiment, queue item 2.

## 6. Untestable at desk

Each entry: the claim, and the one-line reason no stored file
on this VM can decide it.

1. Board Change 3's registered test (permutation averaging,
   k = 4). Needs re-judging; no stored file holds averaged
   probabilities.
2. Audit 1 item 2, the leakage-ceiling correction on the test
   split. The per-item test annotations carrying text and image
   source fields are not stored on this VM.
3. Audit 1 item 3, CAL-1 raw ECE at full precision. Every
   stored copy of the winner's probabilities is rounded to 4
   decimals (the fix pass verified all 5,000 validation
   values).
4. Audit 1 item 5, the winner tune read recompute. The winner
   run's folder stores only its summary; no per-item tune
   prediction file exists here.
5. Audit 1 item 6, the Run 1 session read recompute. The
   session's output predictions are not on this VM; the pull
   ordered 2026-11-29 17:52 ET had not landed when checked.
6. Audit 2 item 4, the two-runtime jitter measurement. Needs
   two fresh runtimes judging the same items; identical to the
   deep idea's experiment E-F.
7. Audit 2 item 5, gap-noise re-judging. Needs fresh judging of
   Stage A P0 and P1B on a new runtime.
8. Audit 3, base identity by tensor hash. Only one candidate
   base file is stored on this VM; the other side of the
   comparison is not here.
9. Audit 3, first-batch identity. The retrain stack and both
   runs' first-batch records are pod-side; nothing stored here
   prints the original run's first batch.
10. Audit 3, the band's real width (a paired interval for the
    tune macro-F1 difference). Per-item tune predictions for
    both W1 runs are not stored (the original is summary-only;
    the recovered run is a pod capture).
11. Audit 3, the compression screen's prospective leg. No fifth
    checkpoint with spread probabilities has stored
    predictions; the four stored checkpoints are already
    scored.
12. X4, independence under drift. Needs the same items
    re-judged on re-retrieved evidence; all frozen retrieval
    rows carry a single date (2026-11-23), as the S1 test
    established.
13. The sufficiency race and the loop test's pass 2 themselves.
    Both are registered GPU runs (the pod chain's programme),
    not desk claims; their desk-side detection limit is T24.

## 7. Next-session test queue

Tests, not design. Each item names its deciding conditions.
Items 1 to 14 need the hub session; items 15 and 16 attach to
future events and are listed so they are not lost.

1. Permutation averaging, k = 4 (board Change 3's registered
   test). Re-judge the frozen 300 probe with verdicts from the
   averaged probabilities. Pass conditions as registered in the
   board file: reproduction deviations against the stored
   pass-1 predictions fall from 3 items toward 0 under the
   corrected gate applied to the averaged read as a methods
   comparison, and the median top-2 margin of the averaged read
   is reported against the single-draw median 0.0006 with the
   share of items under margin 0.01 printed. Runs inside the
   Run 1 re-attempt session, under its own name and against the
   scale probe's own baseline (0.5164), per the labelling
   correction of 2026-11-29.
2. Two-runtime jitter (audit 2 item 4; deep idea experiment
   E-F, the full form of hypothesis P2). Judge the frozen probe
   pass 1 on two fresh runtimes; report the verdict-agreement
   count and the headline-difference distribution directly.
   Decides how many of the 17 registered bars sit inside the
   measured floor (desk count: 10).
3. Gap-noise re-judging (audit 2 item 5). Re-judge Stage A P0
   and P1B on a fresh runtime; measure the leg 1 gap's movement
   against the 3.67-point stretch the band proposal used.
4. Winner tune predictions (audit 1 item 5). Re-judge the 105
   tune items from the frozen winner checkpoint; the recompute
   either reproduces the receipt-only 0.7389 or replaces it as
   a provenance fact.
5. Run 1 session predictions pull and recompute (audit 1 item
   6). Pull the session's pass-1 predictions off the pod
   volume, then recompute the session read (0.0433, 275
   uncertain, 297 of 300 agreement) at desk under the corrected
   gate.
6. CAL-1 at full precision (audit 1 item 3). Pull the winner
   run's full-precision probabilities; settle the raw ECE's
   fourth decimal (0.1056 recorded against 0.1060 from stored
   files).
7. Leakage ceiling, test split (audit 1 item 2). Pull the test
   annotations with source fields; run the audit's specified
   correction (the label-purity count and the rule accuracy on
   the test split) and restate the ceiling sentence.
8. Base identity by tensor hash (audit 3). Fetch the thaitea
   weights at f2fe3c1 in a network window; diff per-tensor
   hashes against the staged base; the loss-masking audit's
   re-gate inherits whichever statement survives.
9. First-batch identity (audit 3). Step-0-only rerun on the
   retrain stack, printing the 8 item ids and the first loss;
   settles whether the 0.1182 first-loss gap is a weights fact
   or a batch fact.
10. Band width (audit 3). With item 4's file and the recovered
    run's per-item tune predictions judged in-session, compute
    the paired interval for the tune macro-F1 difference
    (0.6213 against 0.6533) instead of the bare 0.05 band.
11. Sensitivity refit under both last-4 readings (audit 3).
    Inside Run 2's session: the governing refit set is the
    second clarification's (train items 69749, 69971, 70063,
    70549); run the superseded reading once, for the record,
    and print both winners.
12. The registered runs themselves: the loop test's pass 2
    under the corrected gate, then the sufficiency race on all
    204 tune items with its sensitivity refit, read under T24's
    detection limit (no AUC difference under about 0.22 is
    certifiable on the probe) and the PRD's own criteria.
13. X4, independence under drift. In the same drift window S1
    needs: re-retrieve evidence for the frozen items, re-judge,
    and recompute the cross-form agreement against the frozen
    read.
14. Compression screen, prospective leg (audit 3). Score the
    next new checkpoint's predictions (the ranking session's
    arms are the candidates) with the screen before any
    stratified read of that checkpoint is registered.
15. Fit discipline, prospective test (board Change 2). Attaches
    to the next fitted artifact anywhere in the study: the fit
    headlines only if it beats the plain read under the decide
    rule on its governed quantity, passes a no-silencing count
    check, and has its fitting-cost ledger row computed in the
    same run. After T4 and T5, the no-silencing check must name
    its convention.
16. Similarity audit. Owner-gated: one approved network window
    (finish the encoder download, one tar stream pass, VERITE
    leg first). Not a GPU item; listed because its blocker is a
    decision, and it is the only audit with no desk route
    around it.

## 8. Cross-checks against the fix pass

The fix-execution pass ran several of the same named tests from
the pipeline map independently, with its own scripts
(swarm_tests/fix_execution/). Where the scopes match, the
numbers agree: the extended refit (identical argmins and losses
on all four forms), the split-half transfer on the Stage B
forms (identical held-half values in all four cells), the fit
assertion (identical deltas on all four forms), the race
detection limit (AUC 0.8445, difference +0.3086, smallest
certifiable difference about 0.22; interval endpoints differ in
the third decimal under different resampling streams), the phi
null (same verdict on both arms it scored), and the drill
intervals at 10,000 resamples (it covered the three tune
screens and the Phase 3 eval interval; this sweep covered the
G12 confirmation screen; no verdict changes side in either).
This sweep extends three of them: split-half transfer to the
Arm W forms (where one form fails), the phi null to the Arm W
arms, and the demotion and X2 tests, which the fix pass did not
score. One discrepancy the fix pass found and filed (finding
78a6201b) is outside this sweep's scope: the Phase 3 eval's
recorded point delta does not reproduce (0.0067 recorded, 0.0033
rerun), while its other quantities do.

## Files

Scripts: sweep_board.py, sweep_audit1.py, sweep_audit2.py,
sweep_audit3_dreams.py, beside this report. Outputs:
sweep_board_out.json, sweep_audit1_out.json,
sweep_audit2_out.json, sweep_audit3_dreams_out.json.
