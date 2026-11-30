# MJ5 controls on the winner's confirmation 300: results, 2026-11-29

Registration: `REGISTRATION.md` beside this file, committed
(7192f9c) before this run was computed. Script:
`mj5_controls.py`; numbers: `mj5_controls_out.json`. Population:
the 300 confirmation items of the MMFakeBench winner's stored
validation predictions, the partition the exposure ledger
verifies as disjoint from the winner's train, tune and calib
rosters.

Sanity anchor: the forced read (stored choice labels,
abstention removed) scores 0.6067 on this partition, the
ledger's value to the digit, so the controls are read from the
stored file the ledger describes. The checkpoint's margins are
real: the median choice margin on these 300 items is 0.8064,
against a median of 0.0018 on the NewsCLIPpings probe
checkpoints where round 1 ran.

## The native read

The winner's own arbitration read on the confirmation 300
(choice-side call against screen call at 0.5 and 0.5) leaves
114 items uncertain, decides 0.6200, and loses 70 correct
labels against its own forced read: leg 2 fires. The
arbitration rule itself is expensive on this checkpoint too,
which is the context the controls are graded in.

## The controls at matched coverage

The matched count is k = 118, the number of items the forced
read gets wrong (and so the oracle's abstention count).

| Control | Lost-correct | Registered leg 2 | Excess over random mean | Interval |
|---|---|---|---|---|
| C1 oracle | 0 | silent | −71.51 | [−79, −63] |
| C4 margin policy | 53 | fires | −18.51 | [−26, −10] |
| C2 random (mean of 1,000 draws) | 71.51 | fires in 100% of draws | 0 by construction | 2.5th to 97.5th percentile 63 to 79 |

Leg 1 at matched count: gap 1.33 points, zone A, identical for
C1, C2 and C4, as the registration stated in advance (at fixed
count the decided fraction is 0.6067 for all three, so leg 1
carries no discrimination signal among them).

C3, the collapse ladder (gold non-original items forced to
original and decided, f from 0.0 to 1.0): the decided fraction
rises monotonically from 0.6200 to 0.9233; the leg 1 zone moves
from A at f = 0 through B (f = 0.3, gap 10.00) and C (f = 0.5)
to D from f = 0.6 on; leg 2 fires at every rung, its count
falling from 70 to 8 as the flips empty the abstention set.
Leg 1 carries the ladder's signal, as in round 1.

## The frozen pass condition: PASS

The margin policy's lost-correct, 53, falls below random's
2.5th percentile at matched coverage, 63. The ordering the
round-1 frozen criteria asked for, oracle (0) below margin
policy below random mean, which failed on NewsCLIPpings
(Stage B: margin policy 79 against a random mean of 74.7),
holds here in full: 0 below 53 below 71.51, and the margin
policy's excess over random, −18.51, has its whole interval
below zero.

## What this does to the instrument's demonstrated scope

Stated plainly. The discrimination the instrument was missing
is a property of the checkpoint's margins, not of the policy
or the counting: where margins carry signal, as they do on
this winner (median 0.8064), the margin policy beats random at
matched coverage by a margin the frozen condition accepts,
and leg 2's counts order the three policies correctly. Where
margins are coin flips, as on the NewsCLIPpings probe, no
margin policy can pass, and the round-1 failure stands as a
scope limit of margin-based abstention on those checkpoints,
not as an instrument error. The instrument's demonstrated
scope is therefore: it grades abstention policies faithfully
on any checkpoint, and its discrimination test is informative
exactly where the checkpoint's margins are.

One part of the referee's MJ5 evidence stands unchanged, and
this run confirms rather than answers it: the registered leg
2 bar (lost-correct not under 1 percent of items) fires on
every control at this coverage, the oracle excepted, including
the legitimate margin policy that beats random by 18.5 labels.
At matched coverage the fixed bar measures how much a policy
abstains, not how well it chooses. That is why the
excess-over-random statistic now stands beside the registered
leg 2 in this report, and why the registered leg 2 itself is
reported unchanged, exactly as the registration froze it.

Checker: Muse (AI check), 2026-11-29. The sanity anchor,
the hard condition on C1, and the pass condition were each
recomputed from `mj5_controls_out.json` against the stored
predictions file before this file was written.
