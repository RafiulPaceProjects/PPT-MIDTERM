# Constructed controls: results, 2026-11-29

Protocol: `PROTOCOL.md` beside this file. One disclosure the
protocol itself requires: its frozen-criteria section, with the
per-control leg expectations and the legitimate-policy control
C4, was appended after the protocol's first registration and
before the control script was run or any output examined. The
expectations below are graded against that appended section,
which is the version that predates every number in this file.

Sanity anchor first: the harness reproduces the recorded base
reads exactly. Stage A P1A: 56 uncertain, leg 1 gap 4.00 points
(zone B), leg 2 lost 24. Stage B P1A under the applied
convention: 6 uncertain, gap 49.67 (zone D), lost 4. Under the
specified convention: 128 uncertain, gap 7.33 (zone B), lost
58. All five numbers match the L0 restatement and the tempered
rescoring to the digit, so the controls are read by the same
instrument that produced the record.

## P1, the hard condition: PASS

C0, the standing control, reads leg 1 gap 0.00 (zone A) and leg
2 lost 0. C1, oracle abstention (abstain on exactly the
wrong-label items: 141 items in Stage A, 146 in Stage B), loses
0 correct labels in both stages under both conventions, so leg
2 is silent everywhere it must be. No instrument error on the
control where the mechanism is absent.

## The controls, per stage and convention

C1 oracle, leg 1: Stage A gap 32.33, zone D (expected: the
oracle abstains at the error rate, far from the comparator's
coverage). Stage B applied gap 3.00, zone B. Stage B specified
gap 1.33, zone A: the one cell where the frozen expectation of
a firing missed, because under the specified convention the
comparator itself decides only half the probe, so the oracle's
decided fraction lands inside the survival margin. Recorded as
an expectation miss in one cell, not an instrument error; the
hard condition concerned leg 2.

C2 random abstention at the matched count (1,000 draws): leg 2
fires in 100 percent of draws in both stages. Mean lost-correct
75.0 in Stage A against 74.7 implied by the arm's forced
accuracy, and 74.7 against 74.9 implied in Stage B; the 95
percent ranges are [67, 84] and [66, 84]. The instrument's
response to uninformative abstention matches the rate the
counts imply, neither damped nor amplified.

C3 collapse ladder (forcing gold-falsified items to
pristine-and-decided, f from 0.0 to 1.0): decided fraction is
non-decreasing in f in every stage and convention, as frozen.
Stage B applied sits in zone D at every rung (gap 49.67 at
f = 0, the recorded collapse read) and its leg 2 count falls
from 4 to 0 as flips empty the abstention set. Stage B
specified climbs from zone B at f = 0 through C at f = 0.2 to
D at f = 0.4 and beyond, while its leg 2 count stays at 58 on
every rung: the flips convert abstentions into decided errors
without touching the correct labels the surviving abstentions
destroy, so leg 1 carries the ladder's whole signal under that
convention. Stage A moves the other way, from zone B toward A
as its decided fraction approaches the comparator's, with leg
2 falling from 24 to 3 and still firing at f = 1.0.

## C4 and the M7 discrimination test: PARTIAL, failing in Stage B

The frozen test: the instrument passes M7 only if lost-correct
orders oracle (0) below the legitimate margin policy below the
random mean, in both stages under the specified convention.

Stage A: 0 below 72 below 75.0. The ordering holds in point
values and nowhere else: 72 sits inside random's own range
[67, 84]. The margin policy abstains on 141 items whose
margins run to at most 0.0018, and 72 of them were correct;
the policy buys almost nothing over chance because on this
arm every margin is a coin flip.

Stage B: 0 below 79 fails. The margin policy loses 79 correct
labels, above the random mean of 74.7 and inside its range
[66, 84]. The ordering the test requires does not hold.

Read plainly: leg 2's counts are faithful in both stages (the
oracle is silent, random fires at the implied rate), and what
they expose is the policy, not an instrument error. On these
checkpoints the choice margin carries almost no information
about correctness, so a margin-based rejection policy cannot
separate itself from random abstention at matched coverage,
and in Stage B it is point-wise worse. The instrument can
distinguish a policy that destroys correct labels from one
that does not; it cannot certify a legitimate policy whose
legitimacy rests on a signal the checkpoint does not contain.
That is the operating characteristic the reviewer asked for,
and its limit is now measured rather than argued.

## Files

`constructed_controls.py` and `constructed_controls_out.json`
beside this file carry every control, rung, and draw statistic
reported above.

## Checker

Checker: this agent run (Muse subagent, LAYA reviewer-response
desk pass), 2026-11-29. Type: AI check. Checked: the protocol's
frozen pass conditions against the script's output JSON, cell
by cell; the base-arm anchor reads against the L0 restatement
and the tempered rescoring (five numbers, exact); the C2 means
against the forced-accuracy expectation computed independently
in the script. Artifact signed off:
`swarm_tests/constructed_controls/RESULTS.md` with its protocol,
script, and output JSON.
