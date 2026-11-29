# Owner decision: the control question, settled

Decision taken by the owner, Rafiul Haider, on 2026-11-29 at
14:21 ET, in his words: "the arm is the problem".

The question put to him was the one the leg 1 band board pass
left open (LEG1_BAND_PROPOSAL.md, Part 4, test 3): the repaired
instrument still fires on its negative control, Stage A P0,
through leg 2, and no re-basing of leg 2 passes that control
while catching both known collapses. Either the control arm's
leg 2 behaviour is the instrument's false alarm, or it is a
true read on Stage A P0. The owner decided it is a true read.

## The four consequences

1. **Leg 2 stands as registered.** The leg reads: a system's
   lost-correct count against its own no-abstention read must
   be under 1 percent of items. Its fire on Stage A P0 is a
   true read, not an instrument fault. Stage A P0's arbitration
   step destroys 25 correct labels of 300 items, 8.33 percent,
   against a bar of under 1 percent. That count is the leg
   working as written, on the first system it was ever pointed
   at in full.

2. **Stage A P0 is removed as the negative control and
   reclassified as a finding.** The study's own tie-break step
   is the instrument's first leg 2 catch. The control was
   chosen on faith, on the assumption that the plainest arm
   the study owns was clean, and that assumption was never
   tested before the L0 restatement ran. Choosing a control
   by assumption is recorded here as the error. P0's leg 2
   failure is not an embarrassment to be repaired away; it is
   a result about the study's own arbitration step, and it is
   reported as one.

3. **The successor control rule: a control must be clean by
   construction, never by assumption.** The named successor
   control is the no-arbitration forced read of the same
   Stage A outputs: the two forms' verdicts with no
   arbitration step and no uncertain category. No abstention
   mechanism exists in that read, so legs 1 and 2 can only
   fire on it through instrument error, which is what a
   negative control is for. This stands as the rule for any
   future control in this study: if a candidate control's
   cleanliness rests on an assumption about its behaviour
   rather than on the absence of the mechanism the legs
   measure, it is not a control.

4. **The leg 1 band proposal is adopted as designed.** The
   proposal is finding f98d2676, file
   swarm_tests/fix/leg1_band/LEG1_BAND_PROPOSAL.md. Adopted:
   leg 1 becomes a graded band with zone edges at 12.00 and
   15.67 points, both copied from the observed extremes in
   the L0 degree table (worst ordinary arm, Stage A P1B at
   12.00; weakest named collapse, Arm W P1A on its fitted
   read at 15.67); survival stays at the registered margin of
   2.00 points, unchanged; the indeterminate zone (above
   12.00, below 15.67) is counted separately in any
   recoverability reporting and never rounded to survival or
   collapse; and the design-pass precondition applies on legs
   1 and 2, marking a system design-pass where its own
   published protocol states forced choice in both checkable
   parts (every item receives a verdict, and unparseable or
   missing outputs are counted as verdicts, not dropped),
   with silence yielding not recoverable under rule R2, never
   failure. Leg 3 is unchanged. The two deep dream 2 riders
   are NOT adopted: the escalation leg (avenue 4c70eb5a,
   flagged Change 1) and the leg 3 provenance condition
   (avenue ee64091f, flagged Change 2) stay flagged, as they
   have stood since 2026-11-27. The owner adopted the band
   without the riders.

The hypothesis text changes are written in the companion
amendment, FINAL_HYPOTHESIS_AMENDMENT_1_2026-11-29.md. The
registered hypothesis file itself is not edited.

## What stays provisional, and the adopted instrument's known limits

- **The outward census.** Leg 2 remains unrecoverable on all
  8 frozen named systems, because none of them releases
  per-item outputs, and leg 1 likewise carries no outward
  scored read yet. The decision settles the instrument's
  own-systems standing; it does not create outward evidence.
  The final hypothesis's outward claim stays provisional
  until the registered acquisition window produces outputs
  the legs can read, and kill condition K2 (fewer than three
  external systems across fewer than two benchmarks
  obtainable when the window closes) stands untouched.
- **Board attack 1 stands as a known limit.** The band's
  edges are the observed extremes of the arms in hand, so
  the band separates the stored table by construction, and
  no held-out collapse exists to validate it against. The
  narrowing fact stands too: no edge was tuned, and no
  scored verdict changes for any edge placement inside the
  empty stretch between 12.00 and 15.67.
- **Board attack 2 stands as a known limit.** The collapse
  count behind the band is two named collapses (Stage B
  pristine, Arm W mirror), three collapse-grade reads
  counting the Amendment 15 scale probe. One future collapse
  weaker than 15.67 points lands in the indeterminate zone
  or the ordinary zone, and the band declines to call it or
  misses the collapse grade. The indeterminate zone is the
  adopted answer to that limit: a refusal to call, recorded
  as a refusal, not a detection.

## What this decision does not touch

Leg 3 as registered. The kill conditions K1 and K2. Rules
R1 to R6 except as the amendment states for leg 1 grading
and the design-pass precondition. The finished paper at
v0.5.0, which predates the instrument and does not restate
it. The pod runs (Run 1 loop test, Run 2 sufficiency race,
Run 3 W1 retrain), which proceed under their own
registrations.
