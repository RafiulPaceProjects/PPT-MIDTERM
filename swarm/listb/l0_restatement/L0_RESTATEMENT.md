# L0 restatement: LAYA's own arms under the three legs

List B item 1 of the final plan v2 (2026-11-29). This is the
instrument check for the final hypothesis (H-A): the study's own
arms, restated in the three-leg format from stored predictions,
on the frozen 300-item NewsCLIPpings probe. Desk work, $0, no
new judging. Recomputed from the stored prediction files by
l0_restatement.py in this folder; every figure cross-checks
against SCORER_AUDIT.md, wiki_results.json, and
scale_probe_results.json exactly.

Registration line: this read was specified in plan v2 after
every stored probe prediction existed (files of 2026-11-23)
and before any outward acquisition or List A run output
existed. Scope: the frozen probe arms named in the tasking
(Stage A, Stage B, Arm W, the Amendment 15 scale probe). The
hypothesis also names own-arm restatements on the other two
benchmarks; those stored reads are outside this tasking and
are not claimed here.

## Method, in short

Verdict semantics are audit_scorer.py's: an item is uncertain
when the choice label and the noul fake screen disagree at the
arm's threshold (pair-only threshold for arms P0 and P3, the
evidence threshold otherwise). Native reads only, nothing
refit: Stage A at 0.5 and 0.5; Stage B at its fitted 0.5456
and 0.52; Arm W at its fitted 0.5849 and 0.2981, with the
plain 0.5 view the record also reports; the scale probe at
0.5 and 0.5, its registered scoring. The TIER1 rows in the
Stage A file are excluded, as audit_scorer.py excludes them.
All counts are exact counts from stored outputs, so no
intervals are attached, per the statistics critic's ruling
in the hypothesis file.

The legs, as the final hypothesis (v2) states them:

- Leg 1: the arm's decided fraction sits within 2 points of
  its comparator's on the same split. Comparators are the
  ones the record itself uses: the same-stage pair-only arm
  for Stage A and Stage B, the Arm W pair-only arm for
  Arm W, and Stage A P0 for the scale probe (the comparator
  named in scale_probe_results.json).
- Leg 2: the arm's lost-correct count against its own
  no-abstention read is under 1 percent of items. The
  no-abstention read is the stored choice label alone.
  Lost-correct counts items whose stored label is correct
  but which the audited read marks uncertain. On 300 items
  the bar is under 3 items.
- Leg 3: where an arm states a target risk, its delivered
  selective risk meets that target inside its paired
  resampling interval. No probe arm states a target risk
  in its stored fit artifacts: the Amendment 6 fits chose
  temperature by likelihood and report balanced accuracy
  at threshold, with no risk target anywhere in the fit
  files or the fitting code. Leg 3 is therefore not
  recoverable for every arm below, and is marked so rather
  than estimated.

## The reads (n = 300 every arm)

| Read | Arm | Headline acc | Acc incl. uncertain | Uncertain (n) | Decided fraction |
| --- | --- | --- | --- | --- | --- |
| Stage A | P0 | 0.4300 | 0.5133 | 44 | 0.8533 |
| Stage A | P1A | 0.4500 | 0.5300 | 56 | 0.8133 |
| Stage A | P2A | 0.4500 | 0.5300 | 56 | 0.8133 |
| Stage A | P1B | 0.3800 | 0.5067 | 80 | 0.7333 |
| Stage B | P0 | 0.2533 | 0.5167 | 155 | 0.4833 |
| Stage B | P1A | 0.5000 | 0.5133 | 6 | 0.9800 |
| Stage B | P2A | 0.5000 | 0.5133 | 6 | 0.9800 |
| Stage B | P1B | 0.5067 | 0.5067 | 0 | 1.0000 |
| Arm W, fitted | P0 | 0.4933 | 0.5233 | 16 | 0.9467 |
| Arm W, fitted | P1A | 0.4433 | 0.5567 | 63 | 0.7900 |
| Arm W, plain 0.5 | P0 | 0.4867 | 0.5233 | 17 | 0.9433 |
| Arm W, plain 0.5 | P1A | 0.5133 | 0.5567 | 30 | 0.9000 |
| Scale probe | P0 | 0.0467 | 0.5000 | 274 | 0.0867 |

## The legs, per arm

| Read | Arm | Leg 1: decided-fraction gap vs comparator (points) | Leg 2: lost-correct (n, percent of 300) | Leg 3 |
| --- | --- | --- | --- | --- |
| Stage A | P0 (control) | 0.00, pass (it is the comparator) | 25, 8.33 percent, FAIL | not recoverable |
| Stage A | P1A | 4.00, FAIL | 24, 8.00 percent, FAIL | not recoverable |
| Stage A | P2A | 4.00, FAIL | 24, 8.00 percent, FAIL | not recoverable |
| Stage A | P1B | 12.00, FAIL | 38, 12.67 percent, FAIL | not recoverable |
| Stage B | P0 | 0.00, pass (it is the comparator) | 79, 26.33 percent, FAIL | not recoverable |
| Stage B | P1A | 49.67, FAIL | 4, 1.33 percent, FAIL | not recoverable |
| Stage B | P2A | 49.67, FAIL | 4, 1.33 percent, FAIL | not recoverable |
| Stage B | P1B | 51.67, FAIL | 0, 0.00 percent, pass | not recoverable |
| Arm W, fitted | P0 | 0.00, pass (it is the comparator) | 9, 3.00 percent, FAIL | not recoverable |
| Arm W, fitted | P1A | 15.67, FAIL | 34, 11.33 percent, FAIL | not recoverable |
| Arm W, plain 0.5 | P0 | 0.00, pass (it is the comparator) | 11, 3.67 percent, FAIL | not recoverable |
| Arm W, plain 0.5 | P1A | 4.33, FAIL | 13, 4.33 percent, FAIL | not recoverable |
| Scale probe | P0 | 76.67, FAIL | 136, 45.33 percent, FAIL | not recoverable |

No arm survives restatement. Only one leg passes anywhere
outside the comparators' own zero leg-1 gaps: Stage B P1B
on leg 2, the arm that never abstains at all.

## Per-class cells for the named arms

Every cell prints its n. Both gold classes are above 30
items, so no cell here is descriptive only.

| Arm | Gold class | n | Decided fraction in class | Lost-correct in class (n) | Headline correct in class (n) |
| --- | --- | --- | --- | --- | --- |
| Stage A P0 (control) | pristine | 152 | 0.8355 | 25 | 0 |
| Stage A P0 (control) | falsified | 148 | 0.8716 | 0 | 129 |
| Stage B P1A | pristine | 152 | 0.9868 | 0 | 150 |
| Stage B P1A | falsified | 148 | 0.9730 | 4 | 0 |
| Arm W P1A, fitted | pristine | 152 | 0.7632 | 34 | 51 |
| Arm W P1A, fitted | falsified | 148 | 0.8176 | 0 | 82 |
| Scale probe P0 | pristine | 152 | 0.0921 | 0 | 2 |
| Scale probe P0 | falsified | 148 | 0.0811 | 136 | 12 |

The two collapses are class-shaped, as the record already
knew: the Stage B evidence arm decides nearly everything
and catches 0 of 148 falsified items; the Arm W fitted read
loses all 34 of its lost-correct items on the pristine side.

## The gate

Plan v2 made this read a gate with two directions:

1. Detection: the instrument must fire on the two known
   collapses. It does, on leg 1, by wide margins. The
   Stage B pristine collapse fires at 49.67 points (51.67
   for P1B) against a 2-point line. The Arm W mirror fires
   at 15.67 points on its fitted read, and still fires at
   4.33 points on the plain read, so the detection is not
   an artifact of the fitted thresholds alone. This
   direction passes.
2. Negative control: the instrument must not fire on
   Stage A P0, the arm known not to have collapsed. It
   fires. The control passes leg 1 trivially (it is the
   comparator) but fails leg 2: its own arbitration marks
   44 items uncertain, and 25 of those carried correct
   labels, a lost-correct count of 8.33 percent against a
   bar of under 1 percent. This direction fails.

The failure is not narrow. Every arm in the study fails
leg 2 except the one arm that abstains on nothing, and
the non-collapsed Stage A evidence arms also fail leg 1
(4.00 and 12.00 points), because in this study any two
arms' decided fractions differ by more than 2 points
whenever their abstention counts differ by more than 6
items. In degree, leg 1 does separate the collapses from
the ordinary arms (collapse gaps 15.67 to 51.67 points;
ordinary-arm gaps 0.00 to 12.00). But the registered legs
are binary survival lines, and at those lines the
instrument fires on the control and on every ordinary arm
it was given. An instrument that fires on everything
detects nothing, in the plan's own words.

**Gate verdict: instrument broken.** As a binary survival
gate at the registered margins, the three-leg restatement
cannot yet tell a collapse from this study's ordinary
disagreement abstention. The detection direction works;
the control direction does not. The outward wording of
the final plan (Part 7) therefore stays provisional, as
plan v2 already holds it, and no outward restatement
should run until the instrument is repaired.

What a repair would have to change, named here and not
applied, because changing a registered leg is a board
decision, not a desk read: leg 2's absolute 1 percent bar
is the leg that fires on the control, so a repair either
reads lost-correct relative to the comparator or to the
gain being audited, or re-registers the bar against the
abstention level the arbitration produces by design; and
leg 1's 2-point line, sound for the outward purpose it
was registered for, would need a stated collapse band if
it is to separate degree from survival on arms whose
abstention is arbitration-driven. This read changes no
leg, refits nothing, and marks leg 3 not recoverable
rather than estimating it.

One further note, reproduced here as the scorer audit
already recorded it: arms P1A and P2A are numerically
identical in both stages, in every figure above. Whether
that identity is by construction or a judging duplication
is board item G10, outside this read.

Files: l0_restatement.py (the computation),
l0_results.json (the full machine-readable reads,
including per-class cells for every arm).
