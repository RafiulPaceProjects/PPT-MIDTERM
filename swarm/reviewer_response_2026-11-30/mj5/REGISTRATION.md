# MJ5 registration: constructed controls on the MMFakeBench winner's confirmation 300

Registered 2026-11-29, before any control in this run was
computed. It answers the second-round referee's MJ5 item: the
round-1 constructed controls (swarm/reviewer_response_2026-11-29/
constructed_controls/) read leg 2 only on NewsCLIPpings probe
checkpoints whose choice margins are coin flips (median
0.0018), so the margin policy's failure there was guaranteed
and the instrument's discrimination was never tested where a
margin signal exists. This run repeats C1 to C4 on a
checkpoint with real margins: the MMFakeBench winner (full,
soft_ce, 735 steps), read on the confirmation partition of
its stored validation predictions.

Nothing in this registration changes a registered bar, a leg,
or a verdict. The legs are Amendment 1's: leg 1 graded by its
band (zone A at or under 2.00 points, B to 12.00, C below
15.67, D at or above); leg 2 firing when the lost-correct
count against the read's own no-abstention read is not under
1 percent of items (at n = 300, a lost count of 3 or more
fires; 2 or fewer does not). The registered leg 2 is reported
unchanged for every control; the excess-over-random statistic
below is an addition, not a softening.

## Population and reads

Population: the 300 confirmation items of the winner's stored
validation predictions,
`mainrun_artifacts/data/processed/midterm/trained_mmfakebench_val_v1/paired.predictions.jsonl`
(partition column equal to confirmation, status ok), in file
order. The exposure ledger (reviewer_m1/EXPOSURE_LEDGER.md)
verifies this partition is disjoint from the winner's train
(490), tune (105) and calib (105) rosters.

Forced read (leg 2 baseline): the stored choice label
(predicted_label) on every item, abstention removed. Sanity
anchor, computed before the controls are graded: the forced
accuracy on this partition must reproduce the ledger's
0.6067; if it does not, the run stops as a harness error.

Native arbitration read (leg 1 comparator): an item is
uncertain when its choice-side call and its screen call
disagree at (0.5, 0.5): the choice side calls fake when
predicted_label is not original and pristine when it is
original; the screen side calls fake when fake_probability
is at least 0.5. This is the study's arbitration rule, the
same rule that reproduces the winner's test restatement
(decided 0.6374, headline 0.4070, lost-correct 2,059) exactly
from the stored test file.

Margins: the choice margin of an item is the top-1 minus
top-2 of its stored choice probabilities (the probabilities
field of the same row).

## The controls

C1, oracle abstention: abstain on exactly the items whose
forced label is wrong, decide the rest. Lost-correct is 0 by
construction. Its abstention count k is the matched count for
C2 and C4.

C2, random abstention at the matched count: abstain on k
items drawn uniformly without replacement; 1,000 draws, numpy
PCG64 seeded 20261122 (the round-1 stream convention). Per
draw: lost-correct and the leg 2 firing. The decided fraction
is constant across draws at fixed k, so leg 1 cannot respond
to this control; its signal is carried by leg 2 alone.

C3, collapse ladder, adapted to this dataset: from the native
arbitration read, take the items whose gold label is not
original, in file order (F of them), and force the first
round(f times F) of them (halves rounded up) to the label
original and decided, whatever their stored state, for f in
0.0, 0.1, ..., 1.0. This is the round-1 ladder's move (the
falsified class forced to pristine) with original as this
dataset's pristine class. Per rung: decided fraction, leg 1
gap and zone against the comparator, and lost-correct against
the rung's own forced read (the corrupted labels with
abstention removed).

C4, legitimate margin policy: abstain on the k items with the
smallest choice margin, k matched to C1's count.

## Pass condition, frozen

The referee's condition, registered verbatim in effect: the
run's discrimination test PASSES if C4's lost-correct falls
below the 2.5th percentile of C2's lost-correct distribution
at matched coverage. Any other outcome is reported as a fail
with the numbers as they land, never rounded up.

Hard condition, carried from round 1: C1's leg 2 is silent
(lost-correct 0). A firing is instrument or harness error and
the run stops there.

## Reporting, frozen

For every control: the registered leg 2 (lost-correct count
and firing against the under-1-percent bar), and beside it
the excess over random at matched coverage: the control's
lost-correct minus C2's mean lost-correct, with the interval
formed by mapping C2's 2.5th and 97.5th percentiles through
the same subtraction. Leg 1 (gap in points and zone against
the native arbitration read) is reported for every control;
at matched count the decided fraction is identical across
C1, C2 and C4, so leg 1 carries no discrimination signal
among them, and the registration states that in advance.

RESULTS.md must state plainly, in its own section, what this
run does to the instrument's demonstrated scope: whether the
margin policy's discrimination is now demonstrated on a
checkpoint whose margins carry signal, or whether the
limitation found on NewsCLIPpings stands on both datasets.

## Outputs

`mj5_controls.py`, `mj5_controls_out.json` and `RESULTS.md`
beside this registration. Checker: an identity line naming
who or what checked the outputs (an AI check is labelled as
an AI check).
