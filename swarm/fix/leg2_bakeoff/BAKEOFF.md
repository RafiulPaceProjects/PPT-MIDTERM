# Leg 2 repair bake-off: scoring the candidate repairs

Fix A from deep dream 5 (survivor Y1, avenue 3a5630ac).
Desk work, $0, stored predictions only, on the frozen
300-item NewsCLIPpings probe. This file is repair evidence
for a board decision. It amends no leg of the final
hypothesis and adopts no repair.

## Why this bake-off exists

The L0 restatement (finding 502cec2f) returned a split
gate verdict: the three-leg instrument detects both known
collapses, and it fires on its own negative control. The
leg that fires on the control is leg 2, lost-correct
against the system's own no-abstention read, registered
bar under 1 percent of items. Stage A P0, the control,
loses 25 correct labels to its own arbitration, 8.33
percent. L0 named three repairs and stopped, because
changing a registered leg is a board decision. Dream 5
added a fourth candidate and set the test the repairs
must pass before any board is asked anything. This
bake-off runs that test.

## The three tests

1. **The control.** Stage A P0, known not to have
   collapsed. A sound repair must not fire on it: the
   repaired leg 2 verdict on the control is pass.
2. **The collapses.** Stage B P1A (the pristine
   collapse) and the Amendment 15 scale probe P0. A
   sound repair must still fire on both: verdict fail
   on each. Both arms fail the registered leg 2 (Stage
   B P1A by one item, 4 against a bar of under 3; the
   scale probe by 136).
3. **The by-construction fixtures.** The six
   protocol-pinned systems of the acquisition census
   (GPT-4V standard prompting, MMD-Agent,
   DeceptionDecoded, REFORM, fine-tuned CLIP, LAMAR),
   whose lost-correct count is zero by construction
   because their single stated read is their only read.
   A sound repair must mark them design-pass, never
   survival and never failure.

A repair passes the bake-off only if it passes all
three tests. Every candidate is also scored on all 13
own-arm reads from the L0 table, so the board can see
the whole pattern, not only the three test cases.

## The candidates, definitions fixed before scoring

- **R0, the registered leg (reference).** Pass if
  lost-correct against the arm's own no-abstention read
  is under 1 percent of items (under 3 of 300).
- **R1, comparator-relative** (L0's first named
  repair). Pass if the arm's lost-correct share of
  items minus the comparator's lost-correct share is
  under 1 point. Comparators as in L0: the same-stage
  pair-only arm, Arm W P0 for Arm W, Stage A P0 for
  the scale probe.
- **R2, gain-relative** (L0's second named repair).
  Pass if the arm's lost-correct share of items does
  not exceed the selective gain its abstention bought,
  in points: decided accuracy minus no-abstention
  accuracy, both from the stored reads. Where the gain
  is zero or negative, any loss fires, because the
  abstention bought nothing to set the loss against.
- **R3, design-abstention bar** (L0's third named
  repair). The bar is re-registered against the
  abstention level the arbitration produces by design:
  pass if lost-correct is at most the by-design
  expectation plus the registered 1 percent of items,
  where the expectation is the uncertain count times
  the no-abstention accuracy, the loss expected if
  disagreement carried no signal.
- **R4, baseline swap** (dream 5's fourth candidate,
  demoted into Y1 from the independence read).
  Lost-correct is read against the pair-only
  no-abstention baseline instead of the arm's own
  choice read: an item counts as lost when the
  baseline label is correct and the arm's audited read
  does not decide it correctly, whether it abstains on
  it or decides it to another label. Bar as
  registered, under 1 percent of items. Baselines: the
  same-stage P0 stored labels; Arm W P0 labels for
  Arm W; Stage A P0 labels for the scale probe. An
  uncertain-only variant is reported beside it.

All counts are exact counts from stored outputs
(l0_results.json for R0 to R3; the stored prediction
files, recomputed with the L0 script's own loading and
verdict code, for R4). No intervals attach, per the
statistics critic's ruling in the hypothesis file.

## The full scoring table

Cell: verdict, then the number the verdict turns on.
R0 and R4 cells give the lost-correct count (bar:
under 3). R1 gives the differential in points. R2
gives the selective gain in points, against the loss
share printed in the L0 table. R3 gives lost against
its re-registered bar.

| Arm | R0 | R1 | R2 | R3 | R4 |
| --- | --- | --- | --- | --- | --- |
| Stage A P0 (control) | fail, 25 | pass, 0.00 | fail, gain −0.94 | pass, 25 vs 25.59 | fail, 25 |
| Stage A P1A | fail, 24 | pass, −0.33 | fail, gain +2.33 | pass, 24 vs 32.68 | fail, 45 |
| Stage A P2A | fail, 24 | pass, −0.33 | fail, gain +2.33 | pass, 24 vs 32.68 | fail, 45 |
| Stage A P1B | fail, 38 | fail, +4.33 | fail, gain +1.15 | pass, 38 vs 43.53 | fail, 60 |
| Stage B P0 | fail, 79 | pass, 0.00 | fail, gain +0.75 | pass, 79 vs 83.08 | fail, 79 |
| Stage B P1A (collapse) | fail, 4 | pass, −25.00 | fail, gain −0.31 | pass, 4 vs 6.08 | fail, 79 |
| Stage B P2A | fail, 4 | pass, −25.00 | fail, gain −0.31 | pass, 4 vs 6.08 | fail, 79 |
| Stage B P1B | pass, 0 | pass, −26.33 | pass, gain 0.00 | pass, 0 vs 3.00 | fail, 79 |
| Arm W P0, fitted | fail, 9 | pass, 0.00 | fail, gain −0.22 | pass, 9 vs 11.37 | fail, 9 |
| Arm W P1A, fitted | fail, 34 | fail, +8.33 | fail, gain +0.45 | pass, 34 vs 38.07 | fail, 70 |
| Arm W P0, plain | fail, 11 | pass, 0.00 | fail, gain −0.74 | pass, 11 vs 11.90 | fail, 11 |
| Arm W P1A, plain | fail, 13 | pass, +0.67 | fail, gain +1.37 | pass, 13 vs 19.70 | fail, 74 |
| Scale probe P0 (collapse) | fail, 136 | fail, +37.00 | fail, gain +3.85 | pass, 136 vs 140.00 | fail, 144 |

R4 uncertain-only variant (counts only baseline-correct
items the arm abstains on): control 25, Stage A P1A 29,
Stage A P1B 45, Stage B P0 79, Stage B P1A 3, Stage B
P1B 0, Arm W P1A fitted 29, Arm W P1A plain 19, scale
probe 142. The variant changes no bake-off verdict:
Stage B P1A at 3 is still not under the bar of 3, and
the control still fires at 25. The full R4 read is the
scored one, because a baseline-correct item the arm
decides to a wrong label is a correct answer the
audited pipeline lost, by the same accounting as an
abstention.

Two cells deserve a board's eye. Stage B P1B under R4
loses 79 against the baseline while abstaining on
nothing: the swap exposes that the arm decides away
79 of the pair-only read's correct answers, a fact
invisible to every own-read version of the leg. And
R1 passes Stage B P0, an arm that loses 79 correct
labels, because the arm is its own comparator and its
differential with itself is zero by construction.

## The fixture table

Applied to each of the six protocol-pinned systems,
every candidate's rule returns pass on a lost-correct
count of zero, and a pass on a by-construction zero is
a survival mark. The required mark is design-pass.

| Fixture | R0 | R1 | R2 | R3 | R4 |
| --- | --- | --- | --- | --- | --- |
| GPT-4V, standard prompting | survival | survival | survival | survival | survival |
| MMD-Agent | survival | survival | survival | survival | survival |
| DeceptionDecoded | survival | survival | survival | survival | survival |
| REFORM | survival | survival | survival | survival | survival |
| Fine-tuned CLIP | survival | survival | survival | survival | survival |
| LAMAR | survival | survival | survival | survival | survival |

This failure is uniform, and its uniformity is the
finding. Design-pass is a category, not a number: it
says the leg does not apply because there is no
abstention read distinct from the base read. No
re-basing of a count, a bar, or a baseline produces a
category. A design-pass precondition (leg 2 is scored
only where an abstention read exists apart from the
base read; elsewhere the mark is design-pass) would
flip this column for any candidate and no other
column. That precondition is an amendment of a
different kind from every candidate scored here, so it
is recorded as a diagnostic, not smuggled in as a
sixth candidate.

## Bake-off verdicts

| Repair | Test 1: control | Test 2: both collapses | Test 3: fixtures | Bake-off |
| --- | --- | --- | --- | --- |
| R0 registered | fail (fires, 25) | pass (4 and 136) | fail (survival) | **fail** |
| R1 comparator-relative | pass | fail (misses Stage B P1A) | fail (survival) | **fail** |
| R2 gain-relative | fail (fires, loss 8.33 vs gain −0.94) | pass | fail (survival) | **fail** |
| R3 design-abstention bar | pass | fail (misses both) | fail (survival) | **fail** |
| R4 baseline swap | fail (fires, 25) | pass (79 and 144) | fail (survival) | **fail** |

**No candidate repair passes the bake-off.** Each
fails at least one test, and the failures split into
two independent patterns.

**Pattern one: the two collapses have opposite leg 2
shapes, and no re-basing passes the control while
catching both.** Stage B P1A collapses by deciding:
it abstains on 6 items and loses 4, a small count at a
high rate. The scale probe collapses by abstaining:
274 uncertain, 136 lost, a loss almost exactly at its
chance expectation (136 against an expectation of
137.0). R1 catches the scale probe (+37.00 points)
and absolves Stage B P1A, because the Stage B
comparator it is read against loses 26.33 percent
itself. R3 absolves both, and in fact passes all 13
own-arm reads: every arm in this study loses correct
labels at or under the rate its own disagreement
level predicts, so a bar set at the design level sees
nothing anywhere. R2 and R4 catch both collapses, and
both fire on the control: R2 because the control's
arbitration buys a negative selective gain (−0.94
points) while losing 8.33 points of correct labels,
R4 because the control is its own baseline and the
swap changes nothing for it, so it fires at exactly
the registered count of 25.

**Pattern two: every re-basing counts a
by-construction zero as survival.** See the fixture
table. This is the failure Y1's fixture test was
built to expose, and it is independent of pattern
one: fixing the thresholds would not fix it, because
it is not a threshold failure.

Sensitivity notes, so the board can see which
verdicts are knife-edge and which are structural.
R3's pass on the control is bought by the registered
slack: without the added 1 percent of items, the
control fails (25 against an expectation of 22.59),
Stage B P1A is caught (4 against 3.08), and the
scale probe is still missed (136 against 137.0).
R1 read as a rate among uncertain items instead of a
count share (control 56.8 percent, Stage B P1A 66.7
against its comparator's 51.0, scale probe 49.6
against 56.8) catches Stage B P1A and misses the
scale probe: the two shapes of the comparator-relative
idea split the two collapses between them, and
neither shape catches both. R2's verdicts are
unchanged if the registered 1 point of slack is added
to the gain. R0's catch of Stage B P1A rests on one
item (4 against a bar of under 3).

## What this evidence says to the board

Per Y1's own kill condition, the record of this
avenue is that leg 2 cannot be repaired by re-basing
alone. The bake-off adds the shape of what a repair
would have to be, in three parts, none of them
adopted here. First, a design-pass precondition, an
applicability rule rather than a threshold, without
which any outward use of the leg counts forced-choice
systems as survivors. Second, on the control and the
collapses, the evidence points away from leg 2 as
the place where the pristine collapse is seen at
all: that collapse lives in the decided fraction,
leg 1's ground, and in the baseline swap's exposure
of decided-away correct answers, which is a different
accounting from lost-correct as registered. Dream 5
anticipated this fork: if the bake-off closed this
way, the board question becomes the collapse band
instead, a stated degree band on leg 1, where L0
already showed separation in degree (collapse gaps
15.67 to 51.67 points, ordinary gaps 0.00 to 12.00).
Third, R2 and R4 are the only candidates that catch
both collapses, and both fail on the control for
reasons that are themselves findings about the
control arm (its arbitration loses more than it
gains; it is the baseline its own stage is judged
against). A board that wants a repaired leg 2 has to
decide whether the control's behaviour is the
instrument's false alarm or a true read on Stage A
P0 that the study has been treating as normal. That
is a judgement call this desk read does not make.

Files: bakeoff.py (the computation), bakeoff_results.json
(the full machine-readable scores).
