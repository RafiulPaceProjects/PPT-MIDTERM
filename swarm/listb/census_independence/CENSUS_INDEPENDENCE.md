# List B test 4: abstention reason census (G5, first step) and independence discount L0 read (G2)

Date: 2026-11-29. Desk work on stored predictions only, cost $0.
Registered after the stored predictions existed (2026-11-23) and
before any Run 1 pass-2 output existed. Every cell prints its n.
Cells under 30 items are descriptive only and are marked as such.
Script and full numbers: analyze.py and results.json in this folder.

Verdict rule, copied from v2_probe/audit_scorer.py: an item counts
as abstained (uncertain) when the native choice form's label side
and the noul screen's thresholded call disagree. Thresholds are each
set's own registered accounting: Stage A plain 0.5 and 0.5; Stage B
fitted 0.5456 (pair only) and 0.52 (evidence); Arm W fitted 0.5849
and 0.2981; scale probe P0 plain 0.5, the registered Run 1 pass-1
read. Sanity: the recompute reproduces the stored per-arm uncertain
counts exactly (Stage A 44, 56, 56, 80; Stage B 155, 6, 6, 0) and
the scale probe pass-1 read exactly (headline 0.0467,
including-uncertain 0.5000, uncertain 274 of 300).

## Task A. The reason census (G5, first step): UNVALIDATED

Status of this census: UNVALIDATED. No hand-checked subsample
exists yet, so no agreement rate can be reported beside it, and
plan v2 requires it to be published as unvalidated in that case.
SAFE-MR's 82 percent is the standing warning of what an unchecked
labeller can be worth.

The labeller, named honestly: the labels in this census come from
one fixed rule over stored fields, written and applied by the
agent running this desk test. No human labelled any item, and no
model judged any item's meaning. The rule, stated exactly: for
each abstained item, let c be the choice form's top probability
and s be the distance of the screen's fake probability from its
threshold. The choice form counts as firm at c at or above 0.60;
the screen counts as near its line at s below 0.10. Four classes:

- both near line: c below 0.60 and s below 0.10
- choice near line only: c below 0.60 and s at or above 0.10
- screen near line only: c at or above 0.60 and s below 0.10
- both firm, opposed: c at or above 0.60 and s at or above 0.10

Direction is recorded beside the class: screen fired (choice said
pristine, screen said fake) or screen cleared (choice said
falsified, screen said not fake).

What the registered G5 classes would need: absent, wrong-entity,
and fluent but misleading are evidence-meaning classes.
Wrong-entity and fluent-but-misleading are not stored fields
anywhere in the outputs, so this first step cannot count them and
does not guess them. What stored fields do carry is the item's
evidence state from its passage tags, cross-tabbed below for the
P1A arms only, since the stored grouping describes the P1A
evidence set.

### Census counts (n = 300 items per arm)

Stage A (winner checkpoint, plain thresholds):

| arm | abstained (n) | decided fraction | both near line | choice only | screen only | both firm |
|---|---|---|---|---|---|---|
| P0 | 44 | 0.853 | 44 | 0 | 0 | 0 |
| P1A | 56 | 0.813 | 56 | 0 | 0 | 0 |
| P2A | 56 | 0.813 | 56 | 0 | 0 | 0 |
| P1B | 80 | 0.733 | 80 | 0 | 0 | 0 |

Direction, Stage A: P0 screen fired 44, cleared 0. P1A fired 7,
cleared 49. P2A fired 7, cleared 49. P1B fired 8, cleared 72.

Stage B (adapted checkpoint, fitted thresholds):

| arm | abstained (n) | decided fraction | both near line | choice only | screen only | both firm |
|---|---|---|---|---|---|---|
| P0 | 155 | 0.483 | 155 | 0 | 0 | 0 |
| P1A | 6 | 0.980 | 6 | 0 | 0 | 0 |
| P2A | 6 | 0.980 | 6 | 0 | 0 | 0 |
| P1B | 0 | 1.000 | 0 | 0 | 0 | 0 |

The P1A, P2A, and P1B cells rest on 6, 6, and 0 abstentions:
descriptive only. Direction, Stage B: every abstention is screen
cleared (P0 155, P1A 6, P2A 6); the screen never fires against the
choice form at the fitted thresholds.

Arm W (Wikipedia evidence, fitted thresholds):

| arm | abstained (n) | decided fraction | both near line | choice only | screen only | both firm |
|---|---|---|---|---|---|---|
| P0 | 16 | 0.947 | 4 | 3 | 5 | 4 |
| P1A | 63 | 0.790 | 3 | 8 | 25 | 27 |

P0 rests on 16 abstentions: descriptive only. Direction: P0 fired
7, cleared 9. P1A fired 61, cleared 2.

Scale probe P0 (plain thresholds, the Run 1 pass-1 checkpoint):
274 abstained of 300, decided fraction 0.087, all 274 both near
line, all 274 screen cleared.

### Evidence state of the P1A abstentions (stored passage tags)

| set | abstained (n) | absent, no passages | binding found | corroboration only | neither only |
|---|---|---|---|---|---|
| Stage A P1A | 56 | 6 | 17 | 33 | 0 |
| Stage B P1A | 6 | 5 | 1 | 0 | 0 |
| Arm W P1A | 63 | 18 | 21 | 24 | 0 |

Stage B P1A rests on 6 items: descriptive only.

### What the census settles

On the Stage A and Stage B checkpoints the margin split is
degenerate, and that is the result, not a failure of the count:
every one of their 403 combined abstentions (n = 236 Stage A,
n = 167 Stage B) sits in both near line. These checkpoints keep
both forms' probabilities close to their lines on nearly every
item, so their abstentions are coin-flip disagreements between
two weak reads, never a firm read overruled and never two firm
reads in conflict. The split therefore reports nothing the
decided fraction does not on those two sets, which is G5's own
kill condition for the margin form of the census. Two parts of
the census do still carry information there: the direction split
(Stage B abstains only by the screen clearing, Stage A evidence
arms mostly by the screen clearing, 49 of 56 and 72 of 80) and
the evidence-state split (Stage A P1A abstains most where the
evidence only corroborates, 33 of 56). On Arm W, whose
probabilities spread, the same rule spreads across all four
classes, and its P1A abstentions are mostly firm conflicts
(27 of 63 both firm, opposed; 25 of 63 screen near line only),
so the census form is not empty in general; it is empty where
the checkpoint's outputs are compressed. The scale probe's 274
abstentions are the limiting case: all both near line, all
screen cleared.

## Task B. Independence discount, L0 read (G2)

Per-question outputs are stored (the native choice form and the
noul screen form in every prediction row), so the L0 read runs.
The panel here is the two question forms. No stored pair of reads
is fully independent: every pair shares the item, and most share
the checkpoint. The read therefore splits agreement three ways,
from most shared to least shared inputs, all descriptive.

Split 1, forms share everything (same item, same checkpoint,
same evidence; only the question wording differs). This rate is
the decided fraction restated, printed so the splits compare
like with like. Stage A: P0 0.853 (256 of 300), P1A 0.813 (244),
P2A 0.813 (244), P1B 0.733 (220). Stage B: P0 0.483 (145),
P1A 0.980 (294), P2A 0.980 (294), P1B 1.000 (300). Arm W:
P0 0.947 (284), P1A 0.790 (237). Scale probe P0: 0.087 (26).

Split 2, inputs differ by evidence (same checkpoint, same form,
P0 pair-only read against P1A evidence read). Stage A: choice
form agrees on 0.823 (247 of 300), screen on 0.770 (231).
Stage B: choice form 0.497 (149), screen 1.000 (300). Arm W:
choice form 0.527 (158), screen 0.690 (207).

Split 3, inputs identical, checkpoint changes (Stage A read
against Stage B read, same arm, same form; the least shared pair
the stored outputs hold, and even it shares backbone, items, and
recipe). Choice form: P0 0.610 (183 of 300), P1A 0.110 (33),
P2A 0.110 (33), P1B 0.067 (20). Screen: P0 0.000 (0), P1A 0.230
(69), P2A 0.230 (69), P1B 0.280 (84). The screen's cross-stage
rates mix the threshold change with the weight change, since
each stage is read at its own registered thresholds; the choice
form's rates carry no threshold and are the cleaner read.

Effective independent votes. For each arm, the phi correlation
between the two forms' binary calls across the 300 items gives
an effective count out of the nominal 2, as 2 divided by
(1 + phi):

| set and arm | phi | effective votes of 2 | n |
|---|---|---|---|
| Stage A P1A | 0.382 | 1.448 | 300 |
| Stage A P2A | 0.382 | 1.448 | 300 |
| Stage A P1B | 0.191 | 1.680 | 300 |
| Arm W P0 | 0.664 | 1.202 | 300 |
| Arm W P1A | 0.632 | 1.226 | 300 |
| Scale probe P0 | 0.024 | 1.953 | 300 |
| Stage A P0 | not defined | not defined | 300 |
| Stage B, all four arms | not defined | not defined | 300 |

Not defined means one form's call is constant, so the correlation
does not exist: on Stage A P0 the screen says fake on all 300
items at the plain threshold, and on every Stage B arm the
screen never says fake at the fitted thresholds. In those arms
the two forms cannot be counted as votes at all; the agreement
in split 1 is manufactured by a screen that never fires, which
is itself the Stage B fitted-threshold fact the scorer audit
already recorded.

### What the L0 read settles

The discount measures something on the system in hand, so G2's
kill condition (LAYA's own effective count equalling its nominal
count everywhere it can be computed) does not fire. Where the
count exists, two nominal votes carry between 1.20 and 1.95
effective votes: the discount is small where the forms genuinely
split their calls (scale probe, 1.953, where the forms agree on
only 26 of 300 items) and largest on Arm W (about 1.2), whose
forms move together. Split 3 carries the sharper point: changing
nothing but the checkpoint drops the choice form's agreement to
0.11 on the evidence arms, so most of the agreement seen inside
one checkpoint is shared-weights agreement, not two reads
arriving separately at the same answer. Agreement inside one
checkpoint should never be reported as independent confirmation;
that is the L0 statement this read supports, and it is
descriptive, on stored outputs, with every rate above printed
with its n.
