# Final hypothesis, Amendment 1 (2026-11-29)

This amendment stands beside FINAL_HYPOTHESIS_2026-11-26.md
and changes the registered instrument as stated below. The
registered file itself is not edited. The authority for this
amendment is the owner's decision of 2026-11-29, 14:21 ET,
recorded in DECISION_CONTROL_2026-11-29.md, adopting the leg
1 band proposal (research-brain finding f98d2676;
swarm_tests/fix/leg1_band/LEG1_BAND_PROPOSAL.md) and settling
the control question the L0 restatement raised (finding
502cec2f).

## What changes

**1. Leg 1 becomes a graded band.** Registered leg 1 reads:
"(1) its decided fraction sits within 2 points of its
comparator's on the same split". That survival test is
unchanged: a system survives leg 1 only if its decided
fraction sits within 2.00 points of its comparator's. What
the amendment adds is the grading of every leg 1 read that
fails survival, by the size of the gap in points:

- Zone A, gap at or under 2.00: survives leg 1.
- Zone B, gap above 2.00 and at or under 12.00: ordinary
  separation. The system fails leg 1 and is not a collapse.
- Zone C, gap above 12.00 and below 15.67: indeterminate.
  The instrument refuses to call the read. It is counted
  separately in any recoverability reporting and is never
  rounded to survival or to collapse.
- Zone D, gap at or above 15.67: collapse. The system fails
  leg 1 as a collapse.

The edges 12.00 and 15.67 are the observed extremes in the
L0 restatement's degree table on the frozen 300-item
NewsCLIPpings probe: 12.00 is the largest leg 1 gap among
ordinary arms (Stage A P1B), and 15.67 is the smallest leg 1
gap among the arms the record names as collapses (Arm W P1A,
fitted read). No stored arm lands between them. The edges
were copied, not tuned; any placement inside the empty
stretch leaves every scored verdict unchanged.

**2. A design-pass precondition applies on legs 1 and 2.**
Before any leg 1 or leg 2 count, a system is marked
design-pass on both legs when its own published protocol
states a forced-choice evaluation in two checkable parts:
(a) every item in the split receives a verdict, with no
abstention, refusal, or uncertain category in the scoring;
and (b) unparseable, missing, or malformed outputs are
counted as verdicts (scored as a choice, counted incorrect),
not dropped from the split. Both parts must be stated in the
system's own report or its benchmark paper's protocol text.
If either part is unstated, the precondition does not apply
and legs 1 and 2 are marked not recoverable for that system
under rule R2, never failed. Design-pass is not survival: it
records that the abstention legs do not apply because the
system has no abstention read distinct from its only read.
Leg 3 is untouched by the precondition. On the frozen
eight-system census list, the precondition marks six systems
design-pass (GPT-4V under standard prompting, MMD-Agent,
DeceptionDecoded, REFORM, the NewsCLIPpings fine-tuned CLIP
reference, LAMAR) and leaves SCPO and MERIT not recoverable,
restating the census's own findings.

**3. The control rule.** Any negative control used to check
this instrument must be clean by construction, never by
assumption: the mechanism the legs measure must be absent
from the control, so a leg can fire on it only through
instrument error. The standing control is the no-arbitration
forced read of the Stage A outputs. Stage A P0, the former
control, is removed from that role and reclassified as a
finding: its arbitration step loses 25 correct labels of
300 (8.33 percent) against leg 2's registered bar of under
1 percent, a true read under item 4 below.

## What does not change

**4. Leg 2 is unchanged, word for word.** "(2) its
lost-correct count against its own no-abstention read is
under 1 percent of items." No re-basing, no new threshold,
no exception for own systems. The leg 2 repair bake-off
tested four re-basings and none passed; the amendment
records that the bake-off's fork is resolved the other way:
the leg stands, and the control it fired on was the fault.

**5. Leg 3 is unchanged.** "(3) where it states a target
risk, its delivered selective risk meets that target inside
its paired resampling interval." The leg 3 provenance
condition (deep dream 2, avenue ee64091f, flagged Change 2)
is not adopted and stays flagged.

**6. No fourth leg is added.** The escalation leg (deep
dream 2, avenue 4c70eb5a, flagged Change 1) is not adopted
and stays flagged.

**7. Everything else in the registered text stands.** The
survival rule in revision R1 (one failed recoverable leg
fails the system), rule R2 (a leg that cannot be computed
from released outputs is marked not recoverable and counts
toward the recoverability rate only), rules R3 to R6, the
prediction that at least one obtainable system fails at
least one recoverable leg, the predicted recoverability
rates (leg 1 under 100 percent of the frozen named-system
list, leg 2 under 50 percent), kill conditions K1 and K2,
and sub-hypotheses S1 and S2 are all as registered on
2026-11-26. The band grades leg 1 failures; it does not
relax the survival margin, and no stored survival verdict
changes under this amendment.

## Known limits carried with the amendment

The band is fitted on the collapses it must catch: its
edges are the observed extremes of the arms in hand, and no
held-out collapse validates it (board attack 1, standing).
The collapse count behind the band is two named collapses,
three collapse-grade reads counting the scale probe, so one
weaker future collapse lands in the indeterminate or
ordinary zone (board attack 2, standing). The precondition's
protocol-text check fails safe (silence yields not
recoverable, never design-pass) but its reliability as a
reading protocol is untested (board attack 3, standing in
part). These limits are part of the adopted instrument's
record, not reservations against the adoption.
