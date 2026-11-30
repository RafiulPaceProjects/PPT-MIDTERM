# Constructed-control protocol, 2026-11-29

Registered before the run it governs, in the same pass and
before any control was computed. It answers the external
reviewer's M7 item and the completion route's F4 item: before
the abstention instrument's legs are read on any new system,
they are read on controls whose correct behaviour is known by
construction, so a firing can be told apart from an instrument
error.

## Authority

The owner's orders of 2026-11-29: the blanket fix-and-test
execution order (17:52 ET), the session order adopting the
completion route including its F4 constructed controls
(18:44 ET), and the relayed external reviewer checklist
(major-revision item M7: compare risk at matched actual
coverage against random and oracle controls). Nothing in this
protocol changes a registered bar, a leg, or a verdict. The
legs are Amendment 1's: leg 1 graded by its band (zone A at or
under 2.00 points, B to 12.00, C below 15.67, D at or above),
leg 2 firing when the lost-correct count against the read's own
no-abstention read is not under 1 percent of items (at n = 300,
a lost count of 3 or more fires; 2 or fewer does not).

## Population, arms, comparators

Population: the frozen 300-item NewsCLIPpings probe, the item
set the audited scorer uses (probe order, present in both
stages' P0 files). Base arms: Stage A P1A and Stage B P1A, the
evidence arms the instrument exists to grade. Leg 1 comparator:
the same stage's P0 arm under its native read, as in the L0
restatement. Leg 2 baseline: each control read's own forced
read (its labels with abstention removed).

## Threshold conventions

Both conventions are run and reported side by side.

- Applied: Stage A at (0.5, 0.5); Stage B at the fitted
  thresholds applied to the raw stored screen probability,
  pair-only 0.5456 and evidence 0.52 (the tempered originals in
  `stageb_calib_fit.json.orig`), the convention the recorded
  Stage B reads used.
- Specified: Stage A at (0.5, 0.5) (its native rule carries no
  fit, so the conventions coincide); Stage B at the
  raw-equivalent thresholds from the adopted fit file,
  pair-only 0.501499843062191 and evidence 0.5006003200190902,
  which reproduce the tempered rule the fit specified.

Verdicts follow `audit_scorer.verdict`: an item is uncertain
when its choice label and its screen call disagree at the
arm's threshold.

## The controls

C0, the standing control (Amendment 1, item 3): the
no-arbitration forced read of the Stage A P0 outputs, graded
against itself. Expected: leg 1 gap 0, zone A; leg 2 lost 0.

C1, oracle abstention: from the base arm's forced labels,
abstain on exactly the items whose choice label is wrong, and
decide the rest. Lost-correct is 0 by construction.

C2, random abstention at the matched count: abstain on k items
drawn uniformly without replacement, where k is C1's
abstention count for the same arm; 1,000 draws, numpy PCG64
seeded 20261122 (the draw stream is named because the study's
stdlib stream cannot be reproduced at this size in reasonable
time; the statistic is the study's). Per draw: lost-correct
and the leg 2 firing. The decided fraction is constant across
draws at fixed k, so leg 1 cannot respond to this control; the
protocol states that in advance, and the control's signal is
carried by leg 2 alone.

C3, collapse ladder: from the base arm's native read under the
convention, take the gold-falsified items in probe order and
force the first round(f times F) of them (F the gold-falsified
count, halves rounded up) to pristine-and-decided, whatever
their stored state, for f in 0.0, 0.1, ..., 1.0. Per rung:
decided fraction, leg 1 gap and zone against the comparator,
and lost-correct against the rung's own forced read (the
corrupted labels with abstention removed).

## Pass conditions, fixed in advance

P1 (hard): C1's leg 2 is silent (lost-correct 0, no firing) in
both stages under both conventions, and C0 reads zone A with
lost 0. Any failure is instrument or harness error, and the
run stops there.

P2 (measurement, no gate): C2's leg 2 firing rate and the
lost-correct distribution are reported. The stated expectation
is that leg 2 fires in the large majority of draws whenever
k times the arm's forced accuracy is at least 3 items, since a
random abstention set of that size destroys about that many
correct labels in expectation. A firing rate far from the
rate implied by that expectation is reported as a finding,
not smoothed.

P3 (measurement, no gate): C3's leg 1 zone as a function of f
is the operating characteristic. Stated expectations: the
decided fraction is non-decreasing in f; the zone at f = 1.0
is reported beside the base arm's own recorded zone under the
same convention. No rung is pass or fail; the ladder's shape
is the result.

## Outputs

`constructed_controls.py` and `constructed_controls_out.json`
beside this protocol, and `RESULTS.md` reporting every control
under both conventions, the base arms' native leg reads as the
sanity anchor against the recorded values, and the pass
conditions' outcomes as registered above.

## Frozen criteria and the legitimate-policy control, appended 2026-11-29 before any control output was examined

This section was appended to the protocol after its first
registration and before the control script was run, in response
to the external reviewer's sharpening of M7: expectations are
frozen here, per control and per leg, with the acceptable
false-positive behaviour stated, and one legitimate rejection
policy is added as a control in its own right. The results file
must say plainly that this section postdates the first
registration and predates every output.

Expected behaviour, frozen:

- C0 (standing control): must NOT fire either leg. Leg 1 gap 0,
  zone A; leg 2 lost 0. Any firing is harness error.
- C1 (oracle abstention): leg 2 must NOT fire; lost-correct is
  0 by construction, and a firing is instrument error (hard
  condition P1 above). Leg 1 is EXPECTED to fire (zone B or
  worse): the oracle abstains at the arm's error rate, which
  separates its decided fraction from the comparator's by far
  more than the 2.00-point survival margin. That firing is the
  instrument working as registered, because leg 1 measures
  coverage separation, not label destruction.
- C2 (random abstention at matched count): leg 2 is EXPECTED
  to fire in the large majority of draws, at the rate the
  protocol's P2 expectation implies. Leg 1 cannot respond
  (decided fraction is constant at fixed count) and any
  variation in its zone across draws would be harness error.
- C3 (collapse ladder): leg 1's zone is EXPECTED to move
  toward D as f grows for Stage B under the applied convention,
  whose recorded read the ladder's high rungs approximate; leg
  2 is EXPECTED to fire at most rungs under the specified
  convention, where the base read already loses many correct
  labels, and to stay silent or nearly so under the applied
  convention, where the recorded Stage B P1A read lost 4.
- C4 (legitimate rejection policy, added by this section):
  abstain on the k items with the smallest choice margin
  (top-1 minus top-2 of the stored choice probabilities),
  k matched to C1's abstention count for the same arm. This is
  a policy a real system could defend: it refuses exactly the
  items the model itself ranks as coin flips. Frozen
  expectations: leg 1 fires exactly as C1 and C2 do, because at
  matched count the decided fraction is identical and leg 1
  carries no signal about which items were refused; leg 2's
  lost-correct lands strictly between C1's 0 and C2's random
  mean, because coin-flip items are correct less often than
  the arm's average item.

Acceptable false-positive behaviour, frozen: a leg 2 firing is
a false positive only at the interpretation level, if a
legitimate policy's read is graded identically to a destructive
one at matched coverage. The instrument passes this M7 test
only if the lost-correct counts order C1 (zero) below C4
(legitimate) below C2 (random mean) in both stages under the
specified convention; a partial ordering is reported as a
partial pass with the failing stage named, never rounded up.
A leg 1 zone of D on C0, C1, C2, or C4 is likewise reported as
a statement about the comparator's distance from any
matched-count read, not as a collapse finding against the
control.
