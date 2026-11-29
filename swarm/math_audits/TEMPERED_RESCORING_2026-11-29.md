# Tempered-application rescoring: the fitted arms under the rule the fit specified

Ordered by math audit 2's high finding e1332992 (2026-11-29).
Desk work, $0, stored predictions only, no new judging.

The defect, in one paragraph. fit_calib.py fitted the
Amendment 6B.2 thresholds over temperature-scaled scores: its
candidates are the values of apply_temp(p, T) on the calib
slice, and its reported balanced accuracies are the tempered
rule's. Every scorer in the record then applied the stored
thresholds to the raw fake probabilities, and no probe read
applies the fitted temperatures. The recorded Stage B and
Arm W fitted reads therefore describe an applied rule that
the fit never specified, and the fit files describe a
specified rule that was never scored. This file scores the
specified rule.

The specified rule, exactly: for each arm, replace the fake
probability p with apply_temp(p, T) at the arm's own fitted
temperature (pair-only temperature for arms P0 and P3, the
evidence temperature otherwise), then apply the arm's fitted
threshold to the tempered value. Temperatures and thresholds
are the stored fit values: Stage B T 0.0328 pair, 0.03
evidence, thresholds 0.5456 and 0.52 (stageb_calib_fit.json);
Arm W T 5.02 and 5.02, thresholds 0.5849 and 0.2981
(wiki_calib_fit.json). Verdict semantics are unchanged from
audit_scorer.py and l0_restatement.py: an item is uncertain
when the choice label and the screen disagree. Leg 1 gaps
are read against the same comparator arm rescored under the
same rule (the stage's P0 for Stage B, Arm W P0 for Arm W).
Band zones are Amendment 1's, applied mechanically: A at or
under 2.00 points, B above 2.00 and at or under 12.00, C
above 12.00 and below 15.67, D at or above 15.67.

Marking: every restated number below is marked
RESCORED-UNDER-SPECIFIED-RULE. No recorded row is overwritten
or edited anywhere; the recorded rows stand as the record of
the applied rule. The computation is tempered_rescoring.py
in this folder, with its full output in
tempered_rescoring_results.json. Control: before restating
anything, the script recomputed the recorded rows under the
applied rule and reproduced L0_RESTATEMENT.md exactly on
every cell checked (headline, including-uncertain, uncertain
count, lost-correct, all six fitted reads). The audit's two
advance predictions for this test also land exactly: Stage B
P1A headline 0.3200 with leg 1 gap 7.33 points, Arm W P1A
leg 1 gap 15.33 points.

## Part 1: the restated rows (n = 300 every arm)

### Stage B (THR_B arms)

| Arm | Read | Headline | Incl. uncertain | Uncertain (n) | Leg 1 gap (points) and zone | Leg 2 lost-correct (n) |
| --- | --- | --- | --- | --- | --- | --- |
| P0 | recorded | 0.2533 | 0.5167 | 155 | 0.00, A (comparator) | 79, fail |
| P0 | RESCORED-UNDER-SPECIFIED-RULE | 0.2667 | 0.5167 | 150 | 0.00, A (comparator) | 75, fail |
| P1A | recorded | 0.5000 | 0.5133 | 6 | 49.67, D | 4, fail |
| P1A | RESCORED-UNDER-SPECIFIED-RULE | 0.3200 | 0.5133 | 128 | 7.33, B | 58, fail |
| P2A | recorded | 0.5000 | 0.5133 | 6 | 49.67, D | 4, fail |
| P2A | RESCORED-UNDER-SPECIFIED-RULE | 0.3200 | 0.5133 | 128 | 7.33, B | 58, fail |
| P1B | recorded | 0.5067 | 0.5067 | 0 | 51.67, D | 0, pass |
| P1B | RESCORED-UNDER-SPECIFIED-RULE | 0.3200 | 0.5067 | 107 | 14.33, C | 56, fail |

Including-uncertain accuracy never moves, in any row here or
below: tempering and thresholding change only which items
are marked uncertain, never the stored choice labels, so the
no-abstention read is identical under both rules.

Per-class, RESCORED-UNDER-SPECIFIED-RULE, Stage B P1A: of
152 pristine items, 58 uncertain, 58 lost-correct, 92
headline-correct (recorded: 2 uncertain, 0 lost, 150
headline-correct). Of 148 falsified items, 70 uncertain, 0
lost-correct, 4 headline-correct (recorded: 4 uncertain, 4
lost, 0 headline-correct). The choice-side collapse is
untouched by either rule: the arm's stored labels are what
they are, and its falsified headline read stays at the
floor (4 of 148 under the specified rule, 0 of 148 under
the applied rule).

Stage B P1B loses the study's only leg 2 pass. Recorded, it
abstained on nothing and lost nothing; under the specified
rule it abstains on 107 items and loses 56 correct labels,
so its leg 2 verdict flips from pass to fail. After this
rescoring, no fitted arm passes leg 2 under the specified
rule, and no leg passes anywhere among the fitted arms
outside the comparators' own zero leg 1 gaps.

### Arm W (fitted thresholds)

| Arm | Read | Headline | Incl. uncertain | Uncertain (n) | Leg 1 gap (points) and zone | Leg 2 lost-correct (n) |
| --- | --- | --- | --- | --- | --- | --- |
| P0 | recorded | 0.4933 | 0.5233 | 16 | 0.00, A (comparator) | 9, fail |
| P0 | RESCORED-UNDER-SPECIFIED-RULE | 0.3733 | 0.5233 | 90 | 0.00, A (comparator) | 45, fail |
| P1A | recorded | 0.4433 | 0.5567 | 63 | 15.67, D | 34, fail |
| P1A | RESCORED-UNDER-SPECIFIED-RULE | 0.2933 | 0.5567 | 136 | 15.33, C | 79, fail |

Per-class, RESCORED-UNDER-SPECIFIED-RULE, Arm W P1A: of
152 pristine items, 79 uncertain, all 79 of them
lost-correct, 6 headline-correct (recorded: 34 lost, 51
headline-correct). Of 148 falsified items, 57 uncertain, 0
lost, 82 headline-correct (recorded: 0 lost, 82
headline-correct; the falsified side is identical because
the arm's falsified labels and the screen agree there under
both rules). The mirror shape survives: every lost-correct
item still sits on the pristine side. It is larger under
the specified rule, 79 against 34.

### The Amendment 16 Stage B tune read (n = 100)

This read (uplift/score_tune_read.py, stageb_tune_read.json)
also scored through THR_B as applied, so it is restated too.
It carries no legs; its recorded claim is the headline delta.

| Arm | Read | Headline | Incl. uncertain | Uncertain (n) |
| --- | --- | --- | --- | --- |
| P0 | recorded | 0.2100 | 0.5500 | 63 |
| P0 | RESCORED-UNDER-SPECIFIED-RULE | 0.2500 | 0.5500 | 59 |
| P1A | recorded | 0.5000 | 0.5000 | 0 |
| P1A | RESCORED-UNDER-SPECIFIED-RULE | 0.3100 | 0.5000 | 34 |

Delta P1A minus P0, paired resampling, 10,000 resamples,
seed 20261122: recorded +0.29, interval [0.20, 0.38];
RESCORED-UNDER-SPECIFIED-RULE +0.06, interval [-0.05,
0.17]. Per-class P1A falsified headline stays 0.0 under
both rules (0 of 50); the tune slice's choice-side collapse
is again threshold-independent. The recorded conclusion,
that no reading of the tune slice supports an evidence
gain, survives and strengthens: under the specified rule
even the headline delta's interval covers zero, so the
+0.29 recorded delta was an artifact of the applied rule's
abstention asymmetry alone.

### A diagnostic that used THR_B, for completeness

audit_scorer.py's cross-as-stored side forced Stage A rows
through THR_B. Under the applied rule those reads are
headline 0.0833 (P0), 0.0633 (P1A), 0.0400 (P1B) with 256,
273, 280 uncertain. RESCORED-UNDER-SPECIFIED-RULE (Stage B
temperatures applied to Stage A scores, a mechanical
exercise only, since the fit belongs to another checkpoint):
headline 0.4433, 0.4100, 0.3333 with 40, 71, 107 uncertain.
No standing claim rests on these numbers: the scorer audit
already superseded that side with the corrected cross-stage
read, in which each stage is scored under its own native
rule, and the corrected read is untouched by this
rescoring.

## Part 2: what changes downstream

### The L0 detection claims

L0's gate had two directions. The detection direction
claimed the instrument fires on both known collapses on
leg 1 by wide margins: Stage B P1A and P2A at 49.67 points,
P1B at 51.67, Arm W P1A fitted at 15.67. Under the
specified rule none of those reads sits in zone D.
RESCORED-UNDER-SPECIFIED-RULE, the Stage B evidence arms
sit at 7.33 points, zone B, ordinary separation; P1B sits
at 14.33, zone C, indeterminate; Arm W P1A sits at 15.33,
zone C, indeterminate. So the detection claim, as a claim
about leg 1 on the fitted reads, does not survive the
specified rule: it was a property of the applied rule,
under which the silenced screen forced the evidence arms
to decide nearly everything and the decided-fraction gap
ballooned.

What still detects the Stage B collapse under the
specified rule is not leg 1. It is the choice side itself,
which no threshold convention touches: the arm labels
nearly every item pristine, and its falsified headline
read is 4 of 148 (RESCORED-UNDER-SPECIFIED-RULE) against
0 of 148 recorded. The collapse is real and visible in
both conventions; the leg that was credited with catching
it catches it in only one of them.

The negative-control direction is unchanged. Stage A P0
uses no fitted thresholds, its reads are identical under
both rules, and it still fails leg 2 at 25 lost of 300.
The L0 gate verdict (instrument broken as a binary
survival gate at the registered margins) therefore stands
under both rules, but for a thinner reason than the record
states: under the specified rule the instrument's problem
is no longer that it fires on the collapses and the
control alike at the registered lines; it is that it
fires on the control and on every ordinary arm, while the
collapses it was built to catch grade as ordinary (Stage B
evidence arms) or indeterminate (P1B, Arm W P1A) on leg 1
and are caught only by leg 2, which fires on everything
except an arm that abstains on nothing.

One recorded L0 sentence also changes. "Only one leg
passes anywhere outside the comparators' own zero leg-1
gaps: Stage B P1B on leg 2." Under the specified rule that
pass is gone (P1B leg 2 lost-correct 56,
RESCORED-UNDER-SPECIFIED-RULE), and the sentence should
read: no leg passes anywhere among the fitted arms.

### The band's edges

Amendment 1's collapse edge, 15.67 points, was copied from
the Arm W P1A fitted read, the smallest leg 1 gap among
the arms the record names as collapses. That read is an
applied-rule read. RESCORED-UNDER-SPECIFIED-RULE, the same
arm's gap is 15.33 points, which is below the edge it set:
graded against the adopted band, the arm that defined the
collapse edge lands in zone C, indeterminate, not zone D.

The band's supporting story was that its edges are
observed extremes with an empty stretch between them:
ordinary arms at or under 12.00 points, collapse arms at
or above 15.67, nothing between. Under the specified rule
that story no longer holds on the fitted reads. The
stretch is populated: Stage B P1B at 14.33 and Arm W P1A
at 15.33 (both RESCORED-UNDER-SPECIFIED-RULE) sit inside
it. And the ordering the story needs is inverted for the
pristine collapse: Stage B P1A, a named collapse, sits at
7.33 points, inside the ordinary range, below the worst
ordinary arm (Stage A P1B, 12.00, an unfitted read that
does not move). So the band as adopted grades the recorded
(applied-rule) table exactly as Amendment 1 describes, and
grades the specified-rule table differently on every
fitted arm: no fitted arm in zone D, two arms in the zone
the proposal described as empty, and one collapse inside
the ordinary band. The band's calibration story (edges
copied from observed extremes of the reads it grades) is
therefore a story about the applied rule's table. Which
table the band should be calibrated on is the same design
decision the audit named (temper the probe scores, or
convert the thresholds); this rescoring states the
consequence and does not redesign the band, move an edge,
or re-adopt anything.

### The fitting-cost ledger, row 4 (and a note on row 1)

Row 4 of COMPRESSION_FITTING.md priced THR_B as applied
against the plain 0.5 rule. Its fitted column is the
applied rule. Restated with the specified rule as the
fitted column (plain column unchanged; recorded applied
values kept beside):

| Read (n = 300) | Plain at 0.5 | Fitted, as recorded (applied) | Fitted, RESCORED-UNDER-SPECIFIED-RULE |
| --- | --- | --- | --- |
| P1A headline accuracy | 0.1067 | 0.5000 | 0.3200 |
| P1A leg 2 lost-correct (n) | 122 | 4 | 58 |
| P1A leg 1 gap (points) | 39.33 | 49.67 | 7.33 |
| P1A uncertain (n) | 253 | 6 | 128 |
| P0 headline accuracy | 0.2933 | 0.2533 | 0.2667 |
| P0 leg 2 lost-correct (n) | 67 | 79 | 75 |
| Screen calls fake, P0 / P1A / P2A / P1B (n of 300) | 44 / 259 / 259 / 250 | 0 / 0 / 0 / 0 | 7 / 134 / 134 / 107 |

Three of the row's claims change in kind, not only in size.

First, the silencing claim. The row's central cost, that
the fitted thresholds delete the screen form from the
panel (at THR_B the screen never calls fake on any arm, so
the panel is one form plus a constant, the silencing the
independence read recorded), is true of the applied rule
only. Under the specified rule the screen takes both calls
on every arm (7 to 134 of 300 by arm), so no silencing
occurs and the cost that appears in no accuracy column
disappears. The independence read's Stage B phi gap (phi
not defined on any Stage B arm, because one form never
varies) is likewise an applied-rule fact.

Second, the size of the favourable delta. The ledger's
verdict turned on row 4 firing dream 5's kill condition:
THR_B's delta on the Stage B evidence headline was
favourable by 0.3933 (0.5000 fitted against 0.1067 plain).
RESCORED-UNDER-SPECIFIED-RULE, the fitted headline is
0.3200 and the delta is +0.2133. The kill condition still
fires (the delta is favourable), so the ledger's verdict
(the strong claim that fitting is never neutral here
closes; the ledger stands as a table) survives, but the
margin that fired it is a little over half the recorded
size, and it was not bought by silencing anything.

Third, the leg 1 cost flips sign. As recorded, the fit
made the P1A leg 1 gap 10.33 points worse than plain
(49.67 against 39.33). Under the specified rule the fit
makes it 32.00 points better than plain (7.33 against
39.33). The row's sentence that the fit's price is paid
elsewhere needs its leg 1 line reversed under the
specified rule; its leg 2 line also halves (118 fewer
lost as recorded; 64 fewer lost,
RESCORED-UNDER-SPECIFIED-RULE).

Row 1 (Arm W thresholds) is built the same way, so its
fitted column is also the applied rule. Restated briefly:
P1A leg 1 gap, plain 4.33, recorded fitted 15.67,
RESCORED-UNDER-SPECIFIED-RULE 15.33 (cost 11.00 points
worse than plain, against 11.33 recorded); P1A leg 2
lost-correct, plain 13, recorded 34,
RESCORED-UNDER-SPECIFIED-RULE 79 (the cost grows from 21
extra labels lost to 66); P1A headline, plain 0.5133,
recorded 0.4433, RESCORED-UNDER-SPECIFIED-RULE 0.2933
(cost 0.2200 worse, against 0.0700 recorded); P0 leg 2
lost-correct, plain 11, recorded 9,
RESCORED-UNDER-SPECIFIED-RULE 45, so the row's one
favourable cell (2 fewer lost under the fit) reverses:
under the specified rule the fit loses 34 more than
plain on that cell too. Screen calls stay two-sided under
both rules (P0 273 recorded, 185 rescored; P1A 208
recorded, 285 rescored), so row 1's no-silencing note
stands. The ledger's closing ranking also moves: its
second-worst cost was Arm W's leg 2 at 21 extra labels;
RESCORED-UNDER-SPECIFIED-RULE that cost is 66 extra
labels, the largest label cost in the ledger, ahead of
every Stage B figure under either rule. CAL-1's held-out
ECE cost (0.2899) remains the worst single cost overall,
in its own units, untouched by this rescoring.

### The Fix A bake-off fixtures

The bake-off (swarm_tests/fix/leg2_bakeoff/BAKEOFF.md)
scored its candidates on the L0 table, so every Stage B
and Arm W fitted cell in it is an applied-rule cell. Its
Test 2 collapse fixture is Stage B P1A. Restated cells for
that fixture, RESCORED-UNDER-SPECIFIED-RULE (comparator
Stage B P0 also rescored: lost-correct 75, against 79
recorded):

| Candidate | Recorded cell (Stage B P1A) | RESCORED-UNDER-SPECIFIED-RULE | Verdict on this fixture |
| --- | --- | --- | --- |
| R0 registered (lost, bar under 3) | fail, 4 | fail, 58 | unchanged |
| R1 comparator-relative (differential, points) | pass, -25.00 | pass, -5.67 | unchanged (still misses) |
| R2 gain-relative (gain, points) | fail, gain -0.31 | fail, gain +4.48 against a loss share of 19.33 | unchanged |
| R3 design-abstention bar (lost vs bar) | pass, 4 vs 6.08 | pass, 58 vs 68.71 | unchanged (still absolves) |
| R4 baseline swap (lost, bar under 3) | fail, 79 | fail, 105 | unchanged |
| R4 uncertain-only variant | 3 | 72 | unchanged |

No bake-off verdict changes. Every candidate still fails
the bake-off, Test 3 (the by-construction fixtures) never
touched these reads, and the control (Stage A P0) is an
unfitted read that does not move. What changes is the
evidence under two of the bake-off's own notes.

The one-item note. The bake-off recorded that "R0's catch
of Stage B P1A rests on one item (4 against a bar of
under 3)". Under the specified rule the catch rests on
nothing narrow: 58 lost against a bar of under 3. The
knife-edge quality of that catch was an applied-rule
artifact.

The R3 sensitivity note. The bake-off recorded that
without the registered 1 percent of slack, Stage B P1A is
caught under R3 (4 against 3.08). RESCORED-UNDER-SPECIFIED-RULE,
the no-slack bar is 65.71 and the loss is 58, so R3 misses
Stage B P1A with or without the slack. That sensitivity
claim reverses.

Pattern one. The bake-off's first pattern says the two
collapses have opposite leg 2 shapes: Stage B P1A
collapses by deciding (abstains on 6, loses 4, a small
count at a high rate) while the scale probe collapses by
abstaining (274 uncertain, 136 lost). Under the specified
rule the opposition dissolves: Stage B P1A abstains on 128
and loses 58 (RESCORED-UNDER-SPECIFIED-RULE), so both
collapses carry large abstention counts, and what
distinguishes Stage B P1A is no longer its abstention
shape but its choice-side label collapse, which leg 2 does
not measure. The bake-off's conclusion that leg 2 cannot
be repaired by re-basing alone is untouched (it rests on
the control and the fixtures as much as on this fixture),
but its stated reason for why the pristine collapse is
hard for leg 2 to see needs restating: under the
specified rule leg 2 sees the arm plainly and fires; the
arm is simply not separable from the control by any
re-basing, which is the bake-off's deeper point and
survives.

One further cell flips, outside the three tests. Arm W
P1A fitted under R3: recorded pass (34 against a bar of
38.07); RESCORED-UNDER-SPECIFIED-RULE, fail (79 against a
bar of 78.71), a miss by 0.29 of an item's worth of bar.
R3's recorded distinction of passing all 13 own-arm reads
therefore does not hold under the specified rule; it
passes 12 of the 13 (the scale probe and Stage A reads
are unfitted and unchanged; Stage B P0, P1A, and P1B
still pass under R3, P1B at 56 lost against a bar of
57.21, RESCORED-UNDER-SPECIFIED-RULE). This changes no bake-off
verdict, since R3 already failed Test 2 on both collapses
under either rule.

### Other recorded reads that consumed the applied rule

Named so nothing downstream is left silently standing on
the applied numbers. The abstention reason census
(CENSUS_INDEPENDENCE.md) reports Stage B uncertain counts
of 155, 6, 6, 0 across P0, P1A, P2A, P1B; those are
applied-rule counts. RESCORED-UNDER-SPECIFIED-RULE they
are 150, 128, 128, 107, so any census class shares built
on the Stage B abstention set describe the applied rule's
abstentions, a much smaller and differently shaped set
than the specified rule's. The compression index (Fix B,
Task 1) reports Stage B screen calls fake on P0 as 0 of
300 and builds its screen-near-line component on the raw
probabilities against the fitted pair threshold; under
the specified rule the P0 screen calls fake on 7 of 300
and the near-line component would be computed on tempered
scores. The index's Stage B value of 1.000 is not
recomputed here (its choice-side component alone saturates
it), but its screen component is an applied-rule number
and should be read as one. Arm W census and index reads
move by the Arm W counts restated in Part 1.

## Part 3: what does not change

The recorded rows stand. They are the accurate record of
the rule that was actually applied to the stored reads,
and every claim in the study that is explicitly a claim
about the applied reads (the scorer audit's reproduction
of the stage results, the L0 table as a table) remains
correct as stated. This rescoring adds the specified
rule's table beside them; it edits nothing.

Stage A, the scale probe, and every plain-threshold read
are untouched: they use no fitted artifact. Leg 3 remains
not recoverable for every arm under both rules, for the
reason L0 gave (no arm states a target risk). Amendment 1
stands as adopted: the band, the design-pass precondition,
and the control rule are unchanged by this file, and the
restated zones in Part 1 are the adopted band applied
mechanically to the rescored gaps, nothing more. The
owner's control decision also stands in both conventions,
since Stage A P0's leg 2 read (25 lost of 300) is an
unfitted read and identical under either rule.

The open design decision is the one the audit named and
this rescoring does not make: score the fitted arms by
tempering the probe scores (the specified rule, restated
here), or convert the fitted thresholds to raw units and
keep the scorers as they are. The two conventions are the
same rule only if the conversion uses the fitted
temperatures, in which case the converted thresholds are
Stage B 0.5015 and 0.5006, Arm W 0.8483 and 0.0134 (the
audit's raw equivalents), not the stored 0.5456, 0.52,
0.5849, 0.2981. Until the board picks one, every fitted-arm
number in the study should carry its convention with it.

## Files

- tempered_rescoring.py: the computation (recorded-rule
  control reproduction, then the specified rule).
- tempered_rescoring_results.json: the full machine-readable
  output, including per-class cells and the bake-off cells.
