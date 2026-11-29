# Math audit 2 of 3: the gate and threshold math

Owner order 2026-11-29. Desk work, $0, stored files only.
Every number below was recomputed by the auditor's own code
from the stored prediction and calib files. Study scripts
were read as text and re-implemented, never run. Where a
quantity exists only in a session capture (the hub session's
own reads), the audit says so and checks only the stored
side.

The verdict rule used throughout, as documented in
audit_scorer.py: an item is uncertain when the choice label
and the noul screen disagree, that is when
(label = falsified) differs from (fake probability at or
above the threshold). The threshold is the pair-only
threshold for arms P0 and P3, the evidence threshold for
the other arms.

## Part 1: the variables

| Variable | Value | Source file | How it was produced |
| --- | --- | --- | --- |
| THR_A, pair and evidence | 0.5, 0.5 | v2_probe/audit_scorer.py; loop-test PRD | Registered plain thresholds. No fit. |
| THR_B pair threshold | 0.5456 | v2_probe/stageb_calib_fit.json | fit_calib.py on preds_calib_stageb.jsonl (n = 100, 50 falsified, 50 pristine): the observed tempered score maximising balanced accuracy |
| THR_B evidence threshold | 0.52 | same | same procedure, evidence form |
| Stage B temperatures | 0.0328 pair, 0.03 evidence | same | NLL argmin: grid 0.05 to 5.00 by 0.01, then 60 rounds of thirds refinement inside [grid best minus 0.02, grid best plus 0.02] |
| Arm W thresholds | 0.5849 pair, 0.2981 evidence | v2_probe/wiki_calib_fit.json | Same algorithm (fit_wiki_calib.py, NLL clipped at 1e-12) on preds_calib_wiki.jsonl (n = 100 per form, 50/50) |
| Arm W temperatures | 5.02 pair, 5.02 evidence | same | Same temperature search |
| CAL-1 choice temperature | 8.4214 (score and noul stay 1.0) | mainrun_artifacts/runs/full_soft_ce_735_calibrated/calibration.json | Fitted on the calib split (n_calib 210); ECE reported on that same split, 0.2664 to 0.0865 |
| Split-half temperature | 1.65 | CALIBRATION_FINDING_2026-11-22.md | NLL grid 0.5 to 3.45 by 0.05 on half A (500 val rows, seed 20261122 shuffle), measured on disjoint half B |
| Run 1 reproduction tolerance | headline within 0.0033; uncertain count within 2 | swarm_tests/loop-test/PRD.md, protocol step 1 | Registered before the run, written in the PRD as "within one item (0.0033)" |
| Corrected gate (board note) | headline within exactly 1/300; verdict agreement at least 297 of 300; other legs unchanged | BOARD_NOTE_GATE_TOLERANCE_2026-11-29.md; owner decision 2026-11-29 16:44 ET | Written after the failed attempt, for one fresh attempt |
| Leg 1 survival margin | decided fraction within 2.00 points of the comparator | FINAL_HYPOTHESIS_2026-11-26.md, revision R1 | Registered |
| Leg 1 band edges | 12.00 and 15.67 points; zones A to D | FINAL_HYPOTHESIS_AMENDMENT_1_2026-11-29.md; LEG1_BAND_PROPOSAL.md | Copied from the L0 table extremes: largest ordinary gap (Stage A P1B) and smallest collapse gap (Arm W P1A fitted) |
| Re-judging noise floor | 2.1 to 2.4 percent | FINAL_HYPOTHESIS_2026-11-26.md, revision R4 (finding 743f3fce) | Measured re-judging variation; margins on freshly judged legs must clear it |
| Leg 2 bar | lost-correct count under 1 percent of items | FINAL_HYPOTHESIS_2026-11-26.md, leg 2 | Registered. On 300 items: at most 2 items pass |
| EvidenceGate knob | 0.20 registered; sweep grid 0.05 to 0.50 | v2_probe/score_stageb.py (fire when P0 top-2 margin under 0.20 or P0 forms disagree); swarm_tests/fix/gate_knob/GATE_KNOB.md | Registered design constant |
| Probe margins (recomputed) | Stage A P0 max 0.0064, median 0.0018; Stage B P0 max 0.0128, median 0.0032; scale probe P0 max 0.0018; Arm W P0 median 0.6566 | stored preds, this audit | Top-2 gap of the choice probabilities |

## Part 2: the recompute table

| Quantity | In the record | Recomputed | Match |
| --- | --- | --- | --- |
| L0 native reads, 13 arm reads (headline, including-uncertain, uncertain, decided fraction, lost-correct) | L0_RESTATEMENT.md tables | Identical on every cell, all 13 reads | yes |
| Scale probe pass 1: headline 0.0467 (14 of 300), including 0.5000, uncertain 274, pristine 0.0132, falsified 0.0811 | loop-test PRD; scale_probe_results.json | 14 of 300, 0.5000, 274, 2 of 152, 12 of 148 | yes |
| Board note deviating items (val:1378, 3243, 4934) stored probabilities | 0.4998/0.5002, 0.4991/0.5009, 0.4996/0.5004; fake 0.4999 to 0.5 | Exactly those values in preds_scale_probe_300.jsonl | yes |
| Gate arithmetic: stored 14/300 against session 13/300 | difference 0.003333 repeating against tolerance 0.0033 | 1/300 = 0.0033333; excess over tolerance 0.0000333 | yes (stored side; the session read itself is a pod capture) |
| EvidenceGate fire counts, knobs 0 to 0.50, both stages | GATE_KNOB.md grids | Identical at all 11 recomputed knobs (Stage A 44, 101, 160, 272, 298, 300...; Stage B 155, 186, 206, 241, 267, 285, 293, 300...) | yes |
| Margin ceilings | Stage A max 0.0064, Stage B max 0.0128, all under 0.013 | 0.0064 and 0.0128 exactly; scale probe max 0.0018 | yes |
| Band edges from the L0 table | 12.00 and 15.67 points, empty stretch 3.67 | 36 items and 47 items of 300; stretch 11 items | yes |
| Leg 2 control read | 25 lost of 300 = 8.33 percent against a bar of under 1 percent | 25 of 300; bar allows at most 2 | yes |
| CAL-1 held-out ECE, plain | 0.1056 | 0.1060 (difference 0.0004, binning level) | yes, near |
| CAL-1 held-out ECE at T = 8.4214 | 0.3955; cost +0.2899 | 0.3955; cost +0.2895 on my binning | yes |
| Split-half repair | T = 1.65; half B ECE 0.0994 to 0.021; full-val fit 1.6 | T = 1.65; 0.0994 to 0.0210; 1.6 | yes, exact |
| Calib fits, unrounded | Stage B T 0.0328/0.03, thr 0.5456/0.52, bal-acc 0.63/0.58, NLL 0.6929 to 0.6897 and 0.6930 to 0.6889; Arm W T 5.02/5.02, thr 0.5849/0.2981, bal-acc 0.61/0.51 | Every value reproduced exactly by re-running the documented procedure on the stored calib preds | yes |
| Calib fits, as stored (4-decimal rounding) | bal-acc 0.63 / 0.58 / 0.61 / 0.51 | 0.63 or 0.59 (see Flag 6) / 0.55 / 0.60 / 0.50 | NO, Flag 6 |
| Fitted rules scored on their own calib slices, as specified (tempered) | bal-acc 0.63 / 0.58 / 0.61 / 0.51 | 0.63 / 0.58 / 0.61 / 0.51 at unrounded values | yes |
| The same rules as actually applied to raw probabilities | (never scored in the record) | Stage B 0.50 / 0.50; Arm W 0.55 / 0.45. Plain 0.5 rule on the same slices: Stage B 0.50 / 0.51; Arm W 0.56 / 0.44 | mismatch, Flag 3 |

## Part 3: the flags

### Flag 1: the registered reproduction tolerance is smaller than one item

Step 1, the claim as recorded. The loop-test PRD, protocol
step 1, registers the pass-1 reproduction gate as "headline
within one item (0.0033) and uncertain count within 2". The
board note records the outcome: session headline 0.0433
against stored 0.0467, a fail.

Step 2, the recomputation. One item on 300 is 1/300 =
0.003333, repeating. The stored headline is 14 of 300
(recomputed from preds_scale_probe_300.jsonl). The session
read of 13 of 300 differs by exactly 1/300 = 0.0033333,
which exceeds the registered 0.0033 by 0.0000333. The
uncertain leg passed (275 against 274, inside 2). The fail
rests on the tolerance constant alone. The rounded 4-decimal
accuracies (0.0467 minus 0.0433 = 0.0034) fail too, so the
outcome does not depend on which representation is used.

Step 3, the mechanism. The PRD wrote the tolerance in the
study's house style, 4 decimal places, and rounded 1/300
down. A tolerance whose natural unit is one item cannot be
written at 4 decimals without changing its meaning: 0.0033
is 0.99 of an item. Any gate written this way on a 300-item
set fails every reproduction that differs by a single net
item, however faithful the runtime.

Step 4, the consequence. The Run 1 gate failure is a
measurement of the rounding, not of the runtime. The failed
attempt stands on the record (the board note's discipline,
which this audit does not disturb), but no sentence in the
study should cite the failure as evidence about checkpoint
reproducibility. The three deviating items are coin flips in
the stored read itself (probabilities recomputed above), so
the deviation pattern is what a faithful reproduction of
this checkpoint looks like.

### Flag 2: the corrected gate's legs sit exactly on the failed session's values

Step 1, the claim as recorded. The board note resolves that
a second attempt's gate is "headline within 1/300
(0.003333, repeating, not 0.0033), a verdict-agreement leg
of at least 297 of 300, and every other leg unchanged". The
owner authorized one attempt on those terms.

Step 2, the recomputation. The failed session's numbers,
checked leg by leg against the corrected gate: headline
difference exactly 1/300 (passes, at equality); verdict
agreement exactly 297 of 300 (passes, at equality);
uncertain difference 1 (inside the kept leg of 2). The
session that failed the old gate passes every leg of the
corrected gate, each at its exact edge. The agreement leg
itself is new: the registered gate had no agreement leg.

Step 3, the mechanism. The corrected legs were set from the
observed deviation, the same construction as the leg 1 band
edges: a line drawn at the extreme value
of the case it will judge cannot afterwards be cited as an
independent check on that case. This is disclosed in the
note itself, and the note's discipline (the failed attempt
stands; the corrected gate binds only a fresh runtime) is
the correct handling.

Step 4, the consequence. A pass on the fresh attempt will
show that a new runtime reproduces the stored read within
the deviation already observed once. It cannot show more
than that, and the study's wording after a pass should say
exactly that. The gate is a reproduction check calibrated
to one observed reproduction; it is not a tolerance derived
from the checkpoint's known jitter distribution, because
that distribution has never been measured (see the test
list, item 4's sibling: a two-runtime jitter read).

### Flag 3: the fitted thresholds were fitted on tempered scores and are applied to raw scores (material)

Step 1, the claim as recorded. stageb_calib_fit.json and
wiki_calib_fit.json present thresholds (0.5456/0.52 and
0.5849/0.2981) as the Amendment 6B.2 fitted operating
points, with balanced accuracies 0.63/0.58 and 0.61/0.51.
Every Stage B and Arm W probe read in the record (stage
results, the L0 table, the collapse grades, the fitting-cost
ledger) applies those thresholds through audit_scorer.py's
verdict rule.

Step 2, the recomputation. Three facts, all recomputed.
(a) The fit procedure (fit_calib.py, read as text) chooses
the threshold over TEMPERED scores: candidates are the
values of apply_temp(p, T) on the calib slice, and the
reported balanced accuracy is the tempered rule's. At
unrounded values my re-run reproduces the fits exactly.
(b) No scorer tempers anything: audit_scorer.py and
score_wiki.py apply the stored thresholds to the stored
RAW fake probabilities, and the compression_fitting note
confirms the fitted temperatures "the probe accounting does
not apply to the stored reads". A tempered threshold and a
raw threshold are different operating points. Converted to
raw units, the fitted rules are: Stage B pair 0.5015,
evidence 0.5006 (not 0.5456, 0.52); Arm W pair 0.8483,
evidence 0.0134 (not 0.5849, 0.2981).
(c) Scored on their own calib slices, the rules as applied
earn balanced accuracy: Stage B pair 0.50, evidence 0.50
(the applied thresholds sit above every raw score in the
slice: raw ranges [0.4980, 0.5035] and [0.4991, 0.5029], so
the applied rule calls nothing fake and scores the
all-negative 0.50); Arm W pair 0.55, evidence 0.45. The
plain 0.5 rule on the same slices earns 0.50, 0.51, 0.56,
0.44. On the fit's own data, the applied "fitted" Stage B
evidence rule is worse than the plain rule it replaced.

Step 3, the mechanism. Temperature scaling with T = 0.0328
stretches the calib slice's compressed raw range (width
about 0.005) across the whole tempered range, and the
threshold is a point inside the stretched range. Stored
without its stretch, the number 0.5456 floats above every
raw score the checkpoint produces anywhere: on the probe,
all four Stage B arms' fake probabilities lie inside
[0.4934, 0.5031], so at THR_B the screen calls fake on 0 of
300 items on every arm. The verdict rule then decides every
pristine-labelled item and marks every falsified-labelled
item uncertain, which is the arithmetic skeleton underneath
the Stage B evidence read (headline 0.5000, uncertain 6).
For Arm W, T = 5.02 compresses instead of stretching, and
the applied thresholds land at raw points the fit never
evaluated (0.5849 applied against a fitted equivalent of
0.8483; 0.2981 applied against 0.0134).

Step 4, the consequence. Every verdict that rests on the
fitted thresholds describes the applied rule, while the fit
files describe the specified rule, and the two diverge by
whole reads. Recomputed under the fitted-equivalent raw
thresholds (the rule the fit actually specified): Stage B
P1A headline 0.3200 (record: 0.5000), uncertain 128
(record: 6), leg 1 gap 7.33 points (record: 49.67, zone D
collapse; as specified: zone B, ordinary). Arm W P1A leg 1
gap 15.33 points (record: 15.67, zone D; as specified: zone
C, indeterminate, below the collapse edge the arm itself
set). The Stage B choice-side collapse (the arm labels 294
of 300 pristine) is threshold-independent and survives any
reading; the abstention accounting around it, the collapse
grades, the band's lower edge, and the fitting-cost
ledger's row 4 (which prices the applied fit, not the
specified one) do not. Which convention is correct is a
design decision for the board (temper the probe scores, or
convert the thresholds); that the record currently mixes
the two is not a decision, it is a defect.

### Flag 4: three of the four fitted temperatures are search-boundary artifacts

Step 1, the claim as recorded. The fit files report
temperatures: Stage B 0.0328 and 0.03; Arm W 5.02 and 5.02,
presented as the NLL-minimising values.

Step 2, the recomputation. The search grid runs 0.05 to
5.00, and the refinement bracket reaches only 0.02 past the
grid best. Arm W: grid best 5.0 (the grid's top), bracket
[4.98, 5.02], both forms return exactly 5.02, the bracket's
upper edge, while the NLL keeps falling past it (evidence:
0.7729 at 5.02, 0.7400 at 7.5, 0.7257 at 10, 0.6984 at 50;
pair: minimum about 0.6862 near T = 10, against 0.6962 at
5.02). Stage B evidence: grid best 0.05 (the grid's
bottom), bracket [0.03, 0.07], returns exactly 0.03, the
bracket's lower edge, while NLL at 0.02 is 0.6879, below
the fitted 0.6889. Only Stage B pair (0.0328) is an interior
optimum.

Step 3, the mechanism. A grid-plus-bracket search reports
its wall when the objective is still improving at the wall.
Three of the four temperatures are walls, not optima: the
procedure found "at least this much" in each case and the
artifact records the wall's coordinate as the fit.

Step 4, the consequence. Any sentence of the form "the
fitted temperature is 5.02" (or 0.03) overstates the fit.
The Arm W thresholds were chosen at T = 5.02 on an
objective whose optimum sits near or past T = 10, so the
threshold fit inherits an arbitrary temperature (compounding
Flag 3). The honest record is: temperature not identified
inside the searched range for three of four forms.

### Flag 5: the Stage B temperature fit sits on a chance-level surface

Step 1, the claim as recorded. The Stage B fit reports NLL
improving from 0.6929 (raw) to 0.6897 (fitted) pair, and
0.6930 to 0.6889 evidence, and builds thresholds on the
tempered scores.

Step 2, the recomputation. A constant 0.5 predictor scores
NLL = ln 2 = 0.6931. The Stage B noul form's raw NLL on its
calib slice is 0.6929 and 0.6930, at chance to the third
decimal. The whole fitted gain is 0.0032 and 0.0041 nats
per item on n = 100. Across T from 0.02 to 50 the evidence
form's NLL moves by less than 0.005 in total. The calib
slices are 50/50, so balanced accuracy moves in steps of
0.01 per item, and its standard error near chance is about
0.07: the fitted 0.63 sits inside the noise band of the
0.50 plain rule.

Step 3, the mechanism. Temperature fitting redistributes
probability mass; it cannot create signal. On a form whose
probabilities carry no ranking signal on the slice (NLL at
chance, raw range width 0.005), the NLL surface over T is
flat to within noise, and any argmin on it is a noise
coordinate. The threshold search then picks its operating
point on scores whose ordering is that same noise.

Step 4, the consequence. THR_B's specific values carry no
statistical support from the calib slice, as distinct from
the generic fact that a threshold above the probe's
compressed range silences the screen. The large probe
effects of THR_B (Flag 3) are the effects of an essentially
arbitrary point. Sentences crediting the Stage B fit with
selecting a good operating point should be dropped; the
fit selected a point, and the slice cannot say it is good.

### Flag 6: the stored fit artifacts do not reproduce their own reported balanced accuracies

Step 1, the claim as recorded. The fit files store T and
threshold rounded to 4 decimals and report balanced
accuracies of 0.63, 0.58, 0.61, 0.51.

Step 2, the recomputation. Scoring the fitted rule from
the stored artifact's own rounded values: Stage B evidence
0.55 (reported 0.58); wiki evidence 0.50 (reported 0.51);
wiki pair 0.60 (reported 0.61); Stage B pair 0.63 at the
stored rounded T but 0.59 at the unrounded fitted T
(0.0328156538), so its reported 0.63 belongs to the rounded
artifact, not to the computed fit. The two mechanisms
separate cleanly: the Stage B evidence T is exactly 0.03
in both versions, so its 0.58 to 0.55 drop is the
threshold's rounding alone (0.52 stored against an exact
candidate a hair off 0.52); the pair form's swing is the
temperature's rounding alone.

Step 3, the mechanism. Balanced accuracy on n = 100 is a
step function with steps of 0.01, and the maximising
candidate is by construction an observed score: one item
sits exactly on the step edge. Rounding the candidate (or
the temperature that positions the scores) to 4 decimals
moves the edge off that item, and the item flips side.

Step 4, the consequence. The artifacts every scorer reads
do not carry the fits as computed. Anyone re-deriving the
fitted rule from stageb_calib_fit.json or wiki_calib_fit.json
gets balanced accuracies 0.01 to 0.03 below the reported
ones. The probe reads are untouched (they consumed the
stored thresholds directly and consistently); what fails
is the fit files' self-consistency as a record of the fit.

### Flag 7: the Arm W evidence threshold is an arbitrary end of a flat ridge

Step 1, the claim as recorded. wiki_calib_fit.json reports
the evidence threshold 0.2981 at balanced accuracy 0.51.

Step 2, the recomputation. The maximum balanced accuracy
on the slice is 0.51, and it is achieved by tempered
thresholds spanning [0.2981, 0.7424], a ridge 0.44 wide.
In raw units at T = 5.02 that ridge spans [0.0134, 0.9951],
nearly the whole range. The procedure's tie-break (strict
greater-than over ascending candidates) keeps the smallest
maximiser, 0.2981, the ridge's extreme end. And 0.51 on
n = 100 is within noise of the 0.50 chance value (standard
error about 0.07).

Step 3, the mechanism. When the objective is flat across
the operating range, the argmax is a tie-break artifact.
The smallest-candidate rule systematically selects the
ridge's edge, the point most sensitive to any later change
of scale or slice.

Step 4, the consequence. The Arm W evidence threshold has
no identifiable fitted value; the fitted Arm W read, and
through it the leg 1 band's collapse edge, inherit that
arbitrariness on top of Flag 3's scale mismatch. A ridge
should be reported as a ridge (the interval of maximisers),
not as a point.

### Flag 8: the band's supporting noise comparison uses the single-read floor for a two-read difference

Step 1, the claim as recorded. The leg 1 band proposal
supports its edges with: "the gap is 3.67 points wide,
wider than the re-judging noise floor of 2.1 to 2.4 percent
that revision R4 sets".

Step 2, the recomputation. A leg 1 gap is a difference of
two decided fractions. If each read carries re-judging
noise of up to 2.4 points in its decided fraction, the
gap's worst-case movement is twice the floor, 4.2 to 4.8
points, which exceeds the 3.67-point stretch. Under
independent errors the typical movement is the
root-sum-square, about 3.0 to 3.4 points, just inside the
stretch.

Step 3, the mechanism. Differencing two noisy reads adds
their noise budgets; comparing the difference's stability
to a single read's floor understates the budget by up to a
factor of two.

Step 4, the consequence. The sentence as written does not
hold at worst case. The band itself does not depend on the
sentence: its edges are copied extremes, its verdicts are
unchanged for any edge placement inside the stretch, and
the outward reads it grades are exact counts from released
outputs, where R4's floor does not bind. The flag is on the
supporting argument, which should be corrected or dropped,
not on the adoption.

## Part 4: math that is good

1. The verdict rule and the L0 table. An independent
   recompute from the stored prediction files reproduces
   all 13 arm reads exactly (headline, including-uncertain,
   uncertain, decided fraction, lost-correct), including
   the control's 25 lost of 300 and the scale probe's 136.
2. The EvidenceGate sweep. Fire counts at every recomputed
   knob match GATE_KNOB.md in both stages, and the margin
   ceilings (0.0064, 0.0128) are exact. The conclusion the
   record draws (the knob is inert on the stated grid
   because every margin sits under 0.013) is arithmetically
   sound, and at knob 0 the disagreement leg alone fires on
   exactly the P0 uncertain counts (44 and 155).
3. The board note's arithmetic. 14 against 13 items,
   1/300 against 0.0033, the three deviating items'
   coin-flip probabilities: all verified against the stored
   file. The note's facts are right; Flags 1 and 2 concern
   the gates, not the note's honesty.
4. CAL-1 and its repair. The held-out ECE at T = 8.4214
   (0.3955) reproduces exactly; the split-half repair
   reproduces exactly (T = 1.65 fitted on half A, half B ECE
   0.0994 to 0.0210, full-val fit 1.6); accuracy is
   temperature-invariant at 0.7690 as the math requires.
   This is the study's cleanest piece of fitting math:
   fitted and measured on disjoint data, and it is the
   procedure the threshold fits should have followed.
5. The calib fit code's arithmetic. Re-implemented from
   its own documentation, it reproduces every stored fit
   value at unrounded precision, all four forms. The
   defects in Flags 3 to 7 are in the procedure's search
   bounds, its scale handling, and its storage rounding,
   not in its arithmetic.
6. The band edges as traced values. 12.00 and 15.67 are
   exactly the L0 extremes (36 and 47 items), the stretch
   is exactly 11 items, and no scored verdict changes for
   any edge placement inside the stretch. As a description
   of the stored table, the construction is exact.
7. Leg 2's arithmetic. 25 of 300 is 8.33 percent; the bar
   of under 1 percent admits at most 2 items on this probe;
   the control fails it by 23 items, not by a rounding
   margin.
8. The compression identity used by Fix B: for a two-label
   form, top probability under 0.60 is the same condition
   as top-2 margin under 0.20. Correct algebra, and the
   margins recomputed here confirm the saturation reads.

## Part 5: math that should be tested

1. Tempered-application rescoring (tests Flag 3). Re-score
   preds_stageB_300.jsonl and preds_wiki_300.jsonl with the
   fitted temperatures applied to the fake probabilities
   before thresholding, one consistent convention, and
   restate the L0 rows, the collapse grades, and the band
   zones under it. The fitted-equivalent reads in Flag 3
   predict the Stage B P1A gap falls to 7.33 points and the
   Arm W P1A gap to 15.33; the test settles both.
2. Extended-range temperature refit (tests Flag 4). Refit
   both calib files on a log-spaced grid from 0.005 to 50
   and report whether interior optima exist, and where.
3. Split-half threshold transfer (tests Flags 5 and 7).
   Fit each threshold on one half of its calib slice
   (seed 20261122 split), score balanced accuracy on the
   held half, both directions. The CAL-1 split-half is the
   template; a fitted threshold that cannot beat the plain
   0.5 rule on held data has no operating point.
4. Two-runtime jitter measurement (tests Flags 1 and 2).
   Judge the scale probe pass 1 on two fresh runtimes and
   measure the verdict-agreement and headline-difference
   distribution directly, so any future reproduction gate
   is set from the checkpoint's measured jitter, not from
   one observed deviation.
5. Gap-noise measurement (tests Flag 8). Re-judge the two
   arms that define the 12.00 edge (Stage A P0 and P1B) on
   a fresh runtime and measure the leg 1 gap's movement
   against the 3.67-point stretch, replacing the
   single-read floor comparison with the difference's own
   noise.
6. Artifact self-consistency check (tests Flag 6). Store
   fit values unrounded, or add a standing assertion to the
   fit procedure: the balanced accuracy recomputed from the
   stored file must equal the reported one. Run it on both
   existing fit files and record the deltas found here.
7. EvidenceGate sweep on an uncompressed checkpoint
   (extends the knob result). Arm W's P0 margins are
   healthy (median 0.6566, only 4 of 300 under 0.013). Run
   the same knob sweep on Arm W outputs to test whether
   the knob has a working range where margins are not
   compressed, which the current sweep, run only on
   compressed checkpoints, cannot show.
