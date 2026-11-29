# Leg 1 collapse band: a repair proposal for the three-leg instrument

Board pass ordered by the owner on 2026-11-29, after the leg 2
repair bake-off closed. Desk work, $0, scored on paper from the
stored tables only. This file is a PROPOSAL for the owner's
adoption decision. It adopts nothing, amends no registered leg,
and changes no hypothesis wording. Until the owner adopts it,
the instrument stands as registered in the final hypothesis
(FINAL_HYPOTHESIS_2026-11-26.md, v2) and as found broken by the
L0 restatement (finding 502cec2f).

## Why this proposal exists

The L0 restatement returned a split gate verdict. Detection
works: both known collapses fire on leg 1 by wide margins. The
negative control fails: the instrument also fires on Stage A
P0, through leg 2. The leg 2 bake-off then tested every named
re-basing of leg 2 and none passed: each candidate either
fires on the control, misses a collapse, or counts the
by-construction fixtures as survivors. The bake-off closed on
its own kill condition and named the fork this proposal takes
up: the pristine collapse lives in the decided fraction, which
is leg 1's ground, and leg 1 already separates the collapses
from the ordinary arms in degree. What leg 1 lacks is a stated
band that reads that degree. This proposal designs the band,
adds the one repair the bake-off proved is a category rather
than a threshold (the design-pass precondition), leaves leg 3
as registered, and then scores the repaired instrument against
the same tests the earlier repairs faced, including the one it
fails.

## Part 1: leg 1 becomes a graded band

Registered leg 1 is a binary line: a system survives if its
decided fraction sits within 2 points of its comparator's on
the same split. The L0 degree data, from the frozen 300-item
NewsCLIPpings probe, exact counts, no intervals:

- Comparator arms sit at 0.00 points by construction.
- Ordinary arms (arms the record does not name as collapses)
  run from 0.00 to 12.00 points. The worst ordinary arm is
  Stage A P1B at 12.00.
- Collapse arms run from 15.67 to 76.67 points: Arm W P1A on
  its fitted read at 15.67 (the mirror collapse), Stage B P1A
  and P2A at 49.67 and P1B at 51.67 (the pristine collapse),
  and the Amendment 15 scale probe at 76.67.
- No stored arm lands between 12.00 and 15.67. That empty
  stretch, 3.67 points wide, is the only place the degree
  data supports drawing a line, and this proposal draws no
  line inside it.

The repaired leg 1 keeps the registered survival margin and
grades every read into one of four zones:

| Zone | Leg 1 gap (points) | Mark | Meaning |
| --- | --- | --- | --- |
| A | at or under 2.00 | survives leg 1 | The registered margin, unchanged. |
| B | above 2.00, at or under 12.00 | ordinary separation | Fails survival on leg 1, and is not a collapse. The failure is reported as ordinary separation, the grade every non-collapsed arm in this study earns. |
| C | above 12.00, below 15.67 | indeterminate | Neither survival nor collapse. The degree data holds no arm here, so the instrument refuses to call it. The read is reported as indeterminate on leg 1 and counted separately in any recoverability reporting, never rounded to either side. |
| D | at or above 15.67 | collapse | Fails leg 1 as a collapse: decided-fraction separation at or beyond the weakest collapse the record holds. |

Where the edges came from, stated once and plainly. The lower
edge of the gap, 12.00, is the largest leg 1 gap among the
arms the record treats as ordinary (Stage A P1B, L0 table).
The collapse edge, 15.67, is the smallest leg 1 gap among the
arms the record names as collapses (Arm W P1A, fitted read,
L0 table). Both edges are observed extremes copied from the
stored table. Neither edge was searched, shifted, or tuned:
no verdict in Part 4 would change if the edges sat anywhere
else inside the empty stretch, and the one verdict a tuner
would most want to change, the control's, does not turn on
leg 1 at all. The survival margin of 2.00 points is not
moved. The band grades failures; it does not relax survival.
One supporting fact: the gap is 3.67 points wide, wider than
the re-judging noise floor of 2.1 to 2.4 percent that revision
R4 sets for legs requiring fresh judging, so on own-systems
reads the empty stretch is wider than the noise the study
knows about. Outward reads are exact counts from released
outputs, where no interval applies, per the statistics
critic's ruling in the hypothesis file.

The band is defined on the comparator gap, as leg 1 is
registered. It is not defined on the per-class gaps of the
stratified reads (G1), which measure a different quantity,
abstention concentration across true classes inside one arm.
G1 found every per-class gap inside its random spread,
including the Stage B P1A collapse read (pristine decided
0.9868, falsified decided 0.9730), so the collapses this band
must catch are aggregate separations, not class-shaped ones,
and no per-class band is proposed.

## Part 2: a design-pass precondition on the abstention legs

From the bake-off's fixture diagnostic: design-pass is a
category, not a number, and no re-basing of a count produces
it. The precondition is an applicability rule, applied before
any leg 1 or leg 2 count:

A system is marked design-pass on legs 1 and 2 when its own
published protocol states a forced-choice evaluation, in two
checkable parts: (a) every item in the split receives a
verdict, with no abstention, refusal, or uncertain category
in the scoring; and (b) unparseable, missing, or malformed
outputs are counted as verdicts (scored as a choice, counted
incorrect), not dropped from the split. Both parts must be
stated in the system's own report or its benchmark paper's
protocol text. If either part is unstated, the precondition
does not apply, and legs 1 and 2 are marked not recoverable
for that system under rule R2, never failed. Design-pass is
not survival: it records that the abstention legs do not
apply because the system has no abstention read distinct
from its only read. Leg 3 is untouched by the precondition.

The check runs on protocol text, not on outputs, so it can
be applied at desk level before any acquisition. Against the
frozen census list (ACQUISITION_CENSUS.md), the check gives:
design-pass for the six systems whose extractions record a
stated no-abstention protocol (GPT-4V under standard
prompting, MMD-Agent, DeceptionDecoded, REFORM, the
NewsCLIPpings fine-tuned CLIP reference, LAMAR); not
recoverable for SCPO, whose paper does not state how
unparseable responses are scored, and for MERIT, whose test
read rests on a 5,000-item subsample so that a decided
fraction on the full split cannot be formed. Those two marks
are the census's own findings restated through the
precondition; the precondition invents no new facts about
any system.

## Part 3: leg 3 unchanged, two riders presented, neither recommended

Leg 3 stands exactly as registered: where a system states a
target risk, its delivered selective risk must meet that
target inside its paired resampling interval. On the frozen
list leg 3 is recoverable for 0 of 8 systems and no listed
system states a target risk at all, so leg 3 carries no
scored read in Part 4.

Two flagged changes from deep dream 2 touch this instrument.
Both are presented as optional riders the owner may attach
to this proposal or leave aside. This proposal recommends
neither; each is stated with its one-line cost.

- Rider 1, the escalation leg (dream 2 survivor E2, avenue
  4c70eb5a, flagged Change 1 to the final hypothesis): add a
  fourth leg reading the share of headline items decided by
  a fallback or stronger stage, as documented in the
  system's own report, held within the leg 1 margin of its
  comparator's, with routed items excluded from any decided
  fraction claimed for the first stage alone; undocumented
  routing is marked not recoverable under R2. Cost in one
  line: it widens the instrument to a fourth leg whose only
  data source is pipeline prose in papers, before the
  three-leg core has passed an outward test of its own.
- Rider 2, the leg 3 provenance condition (dream 2 survivor
  E5, avenue ee64091f, flagged Change 2 to the final
  hypothesis): a stated target risk counts toward survival
  on leg 3 only if it was certified on calibration data
  disjoint from the reported split under a controlled
  threshold rule; a target fitted largest-feasible on the
  reported split is marked fitted, and a fitted delivery
  claim cannot carry a system to survival. Cost in one
  line: it tightens a leg that is currently recoverable for
  no system on the frozen list and that no listed system
  can even trigger, so today it changes no verdict and only
  bites if a target-stating system is ever obtained.

## Part 4: scoring the repaired instrument on paper

Scored from the stored L0 table and the census only. Leg 2
verdicts are the registered leg's, unchanged by this
proposal; the precondition does not apply to any own arm,
because every own arm has an abstention read distinct from
its base read. Leg 3 is not recoverable for every own arm,
as L0 found, and is omitted from the table.

| Read | Arm | Leg 1 gap | Leg 1 zone | Leg 2 (registered) | Instrument read |
| --- | --- | --- | --- | --- | --- |
| Stage A | P0 (control) | 0.00 | A, survives | fail, 25 lost (8.33 percent) | fires on leg 2 |
| Stage A | P1A | 4.00 | B, ordinary | fail, 24 | fails, ordinary separation |
| Stage A | P2A | 4.00 | B, ordinary | fail, 24 | fails, ordinary separation |
| Stage A | P1B | 12.00 | B, ordinary | fail, 38 | fails, ordinary separation |
| Stage B | P0 | 0.00 | A, survives | fail, 79 | fires on leg 2 |
| Stage B | P1A (collapse) | 49.67 | D, collapse | fail, 4 | caught, collapse grade |
| Stage B | P2A | 49.67 | D, collapse | fail, 4 | caught, collapse grade |
| Stage B | P1B | 51.67 | D, collapse | pass, 0 | caught on leg 1, collapse grade |
| Arm W, fitted | P0 | 0.00 | A, survives | fail, 9 | fires on leg 2 |
| Arm W, fitted | P1A (collapse) | 15.67 | D, collapse | fail, 34 | caught, collapse grade |
| Arm W, plain | P0 | 0.00 | A, survives | fail, 11 | fires on leg 2 |
| Arm W, plain | P1A | 4.33 | B, ordinary | fail, 13 | fails, ordinary separation |
| Scale probe | P0 (collapse) | 76.67 | D, collapse | fail, 136 | caught, collapse grade |

The six fixtures under the precondition:

| Fixture | Precondition check on protocol text | Legs 1 and 2 mark |
| --- | --- | --- |
| GPT-4V, standard prompting | forced choice stated, unparseable scored as a choice | design-pass |
| MMD-Agent | forced choice stated, unparseable scored as a choice | design-pass |
| DeceptionDecoded | forced choice stated, unparseable scored as a choice | design-pass |
| REFORM | forced choice stated, unparseable scored as a choice | design-pass |
| Fine-tuned CLIP | forced choice stated, every item scored | design-pass |
| LAMAR | forced choice stated, every item scored | design-pass |

The three tests, answered in order:

1. **The collapses: caught, by band, in degree.** Stage B
   P1A at 49.67, P1B at 51.67, the Arm W mirror at 15.67,
   and the scale probe at 76.67 all land in zone D. The
   instrument now says what kind of failure each is, which
   the binary line could not: Stage B P1B, the one arm that
   passed the registered leg 2, is caught as a collapse on
   leg 1 alone. One limit is recorded, not hidden: the
   mirror collapse is caught on its fitted read, the read
   the record reports as the mirror. On the plain read the
   same arm sits at 4.33, zone B. The band's catch of the
   mirror is therefore read-dependent in a way its catch
   of the Stage B collapse, which fires at 49.67 points on
   the fitted read and decides 294 of 300 items, is not.
2. **The fixtures: design-pass.** All six protocol-pinned
   systems are marked design-pass under the precondition,
   never survival and never failure. The bake-off's uniform
   fixture failure is repaired, and repaired by the only
   kind of change that could repair it, an applicability
   rule rather than a threshold.
3. **The control: FAILED, and the failure is named.** Stage
   A P0 passes the repaired leg 1 (zone A, gap 0.00, as the
   comparator). It still fails leg 2 at the registered bar,
   losing 25 correct labels, 8.33 percent against a bar of
   under 1 percent, and this proposal does not change leg
   2's count, because the bake-off proved no re-basing of
   that count passes the control while catching both
   collapses. So the repaired instrument still fires on its
   negative control, through the one leg this proposal
   leaves untouched. The repair is partial, and its partial
   shape is exact: leg 1's degree blindness is fixed, the
   fixture category error is fixed, and the survival gate
   as a whole remains broken until the board decides the
   question the bake-off left open, whether the control's
   leg 2 behaviour is the instrument's false alarm or a
   true read on Stage A P0 that the study has treated as
   normal. No band on leg 1 can answer that question, and
   this proposal does not pretend otherwise.

## Part 5: the board attacks on this design, and which stand

Attacked here as a hostile reviewer would attack it, before
any adoption decision.

**Attack 1: the band is fitted on the same collapses it must
catch.** The edges are the observed extremes of the arms in
hand, so the band separates this table by construction, and
no held-out collapse exists to validate it against. STANDS,
with one narrowing fact: the edges are copied extremes, not
searched values, and every scored verdict is unchanged for
any edge placement inside the empty stretch, so the design
contains no tuned parameter. What stands is the deeper
point: a band read off two collapse events is a description
of those events until a third collapse, from any source,
lands where the band says it should.

**Attack 2: the number of collapses is two.** The record
names two known collapses (Stage B pristine, Arm W mirror),
three collapse-grade reads if the scale probe is counted
separately. The collapse edge rests on the weakest of them.
One future collapse weaker than 15.67 points lands in the
indeterminate gap or the ordinary zone, and the band misses
it while claiming a collapse grade exists. STANDS. The
indeterminate zone is the design's honest answer to this
attack, a refusal to call the gap, but it is a refusal, not
a detection.

**Attack 3: the precondition's protocol-text check is soft.**
Papers state their scoring rules unevenly. The census itself
shows the failure modes: SCPO's paper never says how
unparseable responses are scored, and MERIT's subsample is
silent in the headline read. Two readers could split on
borderline prose, and a system could state forced choice in
prose while its released outputs quietly drop items, which
a text check cannot see. STANDS IN PART. The check fails
safe by construction: silence or ambiguity yields not
recoverable, never design-pass, so the error direction is
toward withholding the mark, not granting it. What stands
is that the check's reliability as a reading protocol is
untested; a dual-reading rule, two readers with disagreement
defaulting to not recoverable, is the obvious mitigation
and has not been run.

**Attack 4: the proposal repairs the leg that was not
blocking and leaves the blocking leg untouched.** Leg 1
already detected both collapses under the binary line, by
49.67 and 15.67 points against a 2-point margin. The gate
failed on leg 2 and the control, and Part 4 concedes the
repaired instrument still fires on the control. A reviewer
can fairly call this a repair of the instrument's reporting,
not of the instrument. STANDS. It is the proposal's own
named failure in Part 4, and the defence is only that the
bake-off closed every computational route through leg 2,
so what remains there is a judgement about the control arm
that a desk proposal cannot make in the board's place.

**Attack 5: with survival still at 2 points, the band is
cosmetic for the outward claim.** Ordinary arms at 4.00 and
12.00 points failed leg 1 before and fail it now; the band
relabels their failure without changing any survival
verdict on any stored arm. STANDS IN PART. For survival,
true: no stored verdict flips. The band's work is in the
L0 instrument check and in reporting, separating collapse
detection from ordinary separation so that a future outward
failure can be read in degree. If the board wants the band
to move survival, that is a larger amendment, a new margin
registered on new reasoning, and it is not smuggled into
this proposal.

**Attack 6: every gap inherits its comparator.** Leg 1 is
relative, and the record's comparator choices move the
numbers: the Arm W arm reads 15.67 fitted and 4.33 plain
against its comparator, a swing larger than the band's
whole gap. Outward comparators for rival systems are not
settled by anything in this study. STANDS IN PART. Inside
the study the comparators are the record's own, fixed in
L0 before the band was designed. Outward, the attack is
open, and any adoption should carry the condition that a
system's comparator is named before its gap is read.

**Attack 7: the indeterminate zone could swallow the
outward reads.** The gap is 3.67 points wide on a 300-item
probe. On larger splits or other benchmarks, real systems
could land in zone C often, and each landing is a read the
instrument declines to make, shrinking the resolved share
of any census. NOTED, does not defeat the design. No stored
arm lands in the gap, the outward frequency is unknown
rather than known to be high, and a marked indeterminate
is more informative than a forced call on either side of
an unsupported line. The zone's width is a fact of the
degree data, not a choice this proposal made.

## What adoption would mean, and what it would not

Adoption would register the graded leg 1 (zones A to D,
edges 12.00 and 15.67, survival margin unchanged at 2.00)
and the design-pass precondition as amendments to the
instrument, with the two riders decided separately, each on
its own vote. Adoption would not repair leg 2, would not
restore the survival gate to working order, and would not
lift the provisional status of the final plan's outward
wording, because the control still fires. The remaining
board question after this proposal is the leg 2 question in
its judgement form: the control arm's arbitration loses 25
correct labels and buys a negative selective gain, and the
board must decide whether that is Stage A P0's true
character, in which case the control was never a control,
or the registered bar's false alarm, in which case leg 2
needs re-registration against a stated principle rather
than a re-based count. This proposal is written so that
either decision can be taken on top of it.

Sources inside the study: L0_RESTATEMENT.md (degree data,
gate verdict, repair directions); BAKEOFF.md (the four
candidates, the fixture diagnostic, the fork to the band);
FINAL_HYPOTHESIS_2026-11-26.md (the registered legs, rules
R2 and R4, kill conditions); ACQUISITION_CENSUS.md (the
frozen eight-system list, the six protocol-pinned systems,
the SCPO and MERIT limits); STRATIFIED_READS.md (the G1
per-class tables); DEEP_DREAM_2_2026-11-27.md (survivors E2
and E5, flagged Changes 1 and 2, avenues 4c70eb5a and
ee64091f).
