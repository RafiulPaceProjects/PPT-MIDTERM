# Critical check of the final plan, 2026-11-29

A skeptical outside read of FINAL_PLAN_2026-11-29.md (v1), the
three PRDs, dream 4 and its graph, and the aggregate. Each item:
the plan item named, the attack as a reviewer would make it, the
citation that backs the attack, and the refinement that answers
it. Ranked by the damage done if a reviewer raises it first.
Where a criticism cannot be answered today, the item says what
the plan must disclose instead. Plain words. Cost: $0.

## Item 1. The audit instrument is checked only on the failures that inspired it, and the outward claim does not wait for the check

Plan items: List B item 1 (L0, LAYA's own three legs); Part 7.

Attack: H-A's three legs are computed by the study's own
scoring path, the same path whose fitted-read defect
manufactured the claimed +24.8 evidence win before its own
audit caught it. L0 tests that instrument on the two known
collapses, Stage B pristine and Arm W mirror, which are the
very cases that taught the study what a collapse looks like.
Detecting the two failures the instrument was built around
shows nothing about a third kind. And Part 7 states the
outward novelty claim today, while L0 sits in List B as a
parallel desk check, not a gate. The reviewer's question
writes itself: what validates the validator, and why does
the claim not wait for the answer?

Citations: dream_graph node i-scorer-fitted (the defect that
caused-by the +24.8 claim and explains the pristine
collapse); Li2026coherence (li2026coherence.md: a typed
model's probabilities can break the axioms, partition sum
1.14, so coherence is a precondition for trusting any leg);
finding fad41f9e (release type bounds every restatement
leg).

Refinement: L0 becomes a gate in v2. Part 7's outward
wording is provisional until L0 passes. L0 gains a negative
control named in advance: at least one arm known not to
have collapsed (Stage A P0) on which the instrument must
not fire; an instrument that fires on everything detects
nothing. The inward coherence battery (avenue 30653f08)
runs on LAYA's own outputs before any rival is graded
under dream 4's X3.

## Item 2. The 204 amendment changes a registered fit set after its data existed

Plan item: Run 2 gate (3:50 to 5:20 PM block); List C seed
and decision lines.

Attack: the race PRD registers trigger 3's fit set as the
carve's 200 tune items; that fix was the board's main
protection against a leaking control. The carve as built
holds 204 items. The plan recommends amending to all 204
today, hours before the run, on the owner's word. The
reason (no honest rule exists for dropping 4) is sound,
but the shape is a registered design element changed after
its data existed, by the people the run's completion
benefits. That is the silhouette of HARKing even when the
motive is clean, and a reviewer who diffs PRD against run
log will find it in minutes.

Citations: finding a556613a (the 204 against 200 mismatch,
open, medium); sufficiency-race PRD, board fix 2;
Messoudi2026riskbudget (messoudi2026riskbudget.md:
threshold rules chosen by loose empirical selection break
their risk budgets in roughly half of settings, against
7.8 percent for a certified rule; the discipline is that
the rule is fixed before the read, not fitted to
convenience).

Refinement: the amendment is filed as a written amendment
in research-brain before any race output exists, stating
what existed when: carve built 2026-11-27, mismatch found
in bundle assembly, no race output yet. The race also
reports a sensitivity read: trigger 3 refit on the 204
minus the last 4 items by item-ID order, a mechanical rule
named in the amendment itself, labelled descriptive. If
the win flips under the sensitivity refit, the verdict is
reported as fit-set-sensitive, in those words.

## Item 3. The W1 gate rests on a provenance reading adopted because it lets the run proceed

Plan item: Run 3 gate (3:10 to 3:50 PM block).

Attack: the W1 PRD bans substitute bases and names the
public thaitea laya-vision repo as banned. The bundle base
is that repo at revision f2fe3c1, and the study log names
it as the original base. The plan converts this into an
owner confirmation: Rafiul confirms the repo is the
original, and the run proceeds. A confirmation is a
decision, not evidence. Read cold, the sequence is: a ban
written for exactly this risk was read away at the moment
it became the obstacle.

Citations: finding f014ad3e (base identity needs
confirmation; bundle base is thaitea at f2fe3c1, hash
matching the recorded revision); w1-retrain PRD, protocol
step 0 and board pass (the methods critic's objection was
this exact risk).

Refinement: the gate in v2 rests on the recorded evidence
alone: the study log line naming the base, the sha256
match to the repo revision, the config match, and the
exact trainable count 114,728,323. The owner's word is
recorded as the decision to accept that evidence, not as
part of it. The PRD's ban is amended in writing before
the run to say what it meant: no base other than the
recorded one. Every downstream use calls the output
"recipe-recovered from the recorded base," and the
loss-masking audit's re-gate carries the caveat that base
identity rests on one log line and a hash. What cannot be
answered today: the original pod is gone, so no stronger
proof exists; the plan discloses the basis instead of
upgrading it.

## Item 4. The runtime changed from the registered one, and the reproduction gate can be shopped

Plan items: bundle move (1:00 to 1:40 PM); Run 1 protocol.

Attack: both GPU PRDs register Colab free GPU as the
runtime. Today runs on the NRP hub A100 because Colab
refused three times. That alone is a footnote. The risk
is the loop PRD's pass-1 reproduction gate: if the read
misses tolerance on the hub, nothing in v1 stops a quiet
retry on another runtime until a pass 1 matches the
record, which turns a fail-closed gate into a filter that
selects the run agreeing with the stored numbers. The W1
PRD itself concedes GPU arithmetic differs across
hardware, so a mismatch is a real possibility, not a
hypothetical.

Citations: loop-test PRD, budget section (Colab free GPU
is the registered runtime) and protocol step 1 (the gate
and its tolerances); w1-retrain PRD, board concession on
cross-hardware arithmetic.

Refinement: v2 records the runtime change as an
environment amendment in the run log before Run 1
starts. The gate gets one attempt per runtime per day. A
failed gate is reported as a failed gate, with the
runtime named as a suspect, and any second attempt on a
different runtime needs a board note filed before it
runs. The plan text names and bans gate-shopping.

## Item 5. One checkpoint, one pass, and a grouping designed after pass 1 was known: the mechanism claim outruns its design

Plan items: Run 1 outcome wording; the G4 registration
(1:00 to 1:15 PM block); Part 7's loop sentence.

Attack: Run 1 is one checkpoint, one pass, 300 items, no
seed replication; the seed-variance routes sit unchosen
in List C. SUPPORTED is a performance verdict on that
single read, but v1's Run 1 section says it "gives paper
two a mechanism result." The mechanism read is G4's
split, and the split's grouping variable (whether pass
1's two forms disagreed) was designed in dream 3 and
registered this morning, after pass 1's collapse (274 of
300 uncertain) had been known inside the study for days.
A reviewer can say the grouping was chosen with the
pass-1 distribution in view. Underneath: pass 2 re-reads
the same model's own probabilities, so post-loop
agreement is agreement with a shared prior, not
independent support; the literature prices that gap
(FinVeriQA: shared-evidence verification catches 35
percent of errors against 77 percent for independent
evidence).

Citations: finding 55525028 (the G4 registration, which
leads with its own timing: registered 2026-11-29, before
Run 1 has run); rajpurohit2026finveriqa.md (35 against 77
percent); zhou2026juryprobe.md (agreement is not
independent support until a dependence check on labelled
data says so); plan List C (seed routes A and B
unchosen).

Refinement: v2 rewords the Run 1 outcome: SUPPORTED
gives a performance result; the mechanism reading
belongs to G4 alone. The G4 registration gains a
disclosure line: the grouping was designed after pass-1
outputs existed inside the study and before any pass-2
output existed, so the split is a registered mechanism
read, not a confirmatory test of the grouping. Part 7's
loop sentence is narrowed to "on this checkpoint and
this probe," and Part 5 names a second-seed or
second-checkpoint replication as still owed, not
optional.

## Item 6. Fitted numbers keep arriving in registered dress

Plan items: bundle move (the stageb_calib_fit.json
recreation); Part 1's calibration sentence; Run 2's
trigger comparison.

Attack, three instances. (a) stageb_calib_fit.json does
not exist anywhere in the bundle; v1 recreates it from
values quoted in a docstring, after which a fitted
threshold pair (0.5456, 0.52) sits in the inputs looking
like a registered artifact, and the secondary Stage B
reads inherit it silently. (b) The split-half repair
(held-out ECE 0.0994 to 0.021 at T about 1.65) was fitted
on one half of the held-out set and read on the other
half of the same distribution; printed beside the
transfer failure, it invites the misread that
calibration transfers after all, when the governing rule
is that a calibration number is valid only for the fold
that fitted it. (c) The race pits one fitted contestant
(the representation selector) against two zero-shot
typed signals; a fitted win is the expected direction,
and v1 does not say so before the result exists.

Citations: finding 036afc91 (the missing calib file, open,
low); srivastava2026abstention.md (coverage validity
hinges on which fold supplied the calibration data);
sc-lec-risk-control.md (a largest-feasible fitted
threshold violating the very target it was fitted to
meet); messoudi2026riskbudget.md (as item 2).

Refinement: the recreated calib file carries a provenance
header inside it: fitted values, their source, today's
date, and the words "not a registered artifact"; every
THR_B-dependent read is labelled fitted wherever it is
reported. Part 1's calibration sentence is reworded so
the split-half number always travels with "fitted and
read inside one distribution." The race section states
in advance that trigger 3 is the only fitted contestant,
and its tune-set AUC is reported beside its probe AUC so
the fit's optimism is visible in the same table.

## Item 7. The recoverability denominators are the claimant's own

Plan items: List B item 2 (acquisition census); Part 7;
the H-A prediction the census serves.

Attack: H-A predicts leg 1 recoverable for under 100
percent and leg 2 for under 50 percent of "the frozen
named-system list." The list is the study's own: record
section 2.4 plus the review's comparator set, assembled
by the claimant. One system added or dropped moves both
rates. Worse, the leg-2 prediction is close to safe by
construction: it predicts a fact about the field's
release habits (almost no rival releases a no-abstention
read), not about any system's honesty, so it can come
true while saying nothing about abstention at all. A
reviewer calls the denominator chosen and the prediction
soft.

Citations: finding fad41f9e (release type bounds every
leg, so the list's composition decides the rates);
avenue fd372757 (dream 4's X1, the recoverability
forecast, which exists precisely to make this scorable
against a base rate); finding f0d2d45b (the registered
hypothesis wording).

Refinement: List B item 2 in v2 freezes the list as of
the hypothesis date, 2026-11-26, with a one-line
inclusion reason per system published inside the census
itself. Any later change to the list voids the
recoverability prediction instead of editing it. The
plan states plainly that leg-2 recoverability is a claim
about release practice, scored by X1's forecast against
its base rate, and is not evidence about rivals'
abstention.

## Item 8. Stratified desk reads have no uniform floor, and the reason census has no label check

Plan items: List B items 3, 4, and 7.

Attack: the per-class restatement slices a 200-item
held-out set and a 300-item probe by verdict class; the
reason census counts over abstention sets that are
small by construction; the firing-conditional read bands
what is left. Dream 4 itself demoted a firing-conditional
per-source read because its cells were too thin to read,
yet List B sets no minimum-cell rule, so each read can
decide how much evidence is enough after seeing its own
counts. That is a fitted threshold wearing a lab coat.
Separately, the reason census sorts abstentions into
absent, wrong-entity, misleading, and other with no
named labeller and no agreement check; SAFE-MR's
sufficiency labels, drafted by a frontier model and
human-reviewed, reached only 82 percent
pre-adjudication agreement. Unchecked reason labels
would carry the census's whole result.

Citations: sahoo2026margin (coverage gaps of 2.5 to 5.5
times at 80 percent coverage hide inside pooled reads);
imam2026zuse.md (per-source ECE about twice the pooled
figure; in-sample thresholds do not transfer);
safe-mr.md, field 17 (82 percent pre-adjudication
agreement on the double-reviewed sample).

Refinement: one rule for every List B stratified read,
fixed in v2 before any counts are seen: every cell
prints its n, and no cell under 30 items carries a
claim; such cells are descriptive only and marked as
such. The reason census names its labeller in advance;
if the labels are model-made, a hand-checked subsample
of at least 30 items reports agreement beside the
census, or the census is published as unvalidated.

## Item 9. Part 7 claims more than the review underneath it can carry

Plan item: Part 7, the novelty statement.

Attack: "no rival in its benchmark family has published"
is a universal negative resting on 152 extractions that
are, by the study's own protocol, model-drafted, with
the dual human check of fields 16 to 25 and 33 to 36
still owed. "Board-tested" describes the study's own
internal board, not an external review. A researcher
discounts both phrases on sight, and the discount
splashes onto the verified numbers nearby, which are
the study's actual strength (the final review scored
Results 5 of 10 and Honesty 9 of 10; the honesty is the
asset, and these two phrases spend it).

Citations: the systematic review protocol's extraction
caveat, conceded in plan Part 1; FINAL_REVIEW_2026-11-23
(rating 7.2 of 10, Results 5, Honesty 9).

Refinement: Part 7 in v2 reads "none of the 152 papers
read in this study's review," with the extraction
caveat attached in the same sentence, and
"board-reviewed inside the study" in place of
"board-tested." The claim keeps its substance and loses
its two weakest phrases.

## Item 10. The programme's shape invites the salami and HARKing reading, and today's registrations need their timing lines

Plan items: the whole day; Part 7.

Attack: one model, one 300-item probe, three PRDs, five
new dream-4 avenues, and about 96 avenues in the book
can be assembled by an unkind reader into one study
sliced thin, with registrations written after most of
the underlying data exist. The defence is real: each
registration precedes the outputs it judges, and dream
4's method section states that discipline per item. But
v1 never states the two-paper shape or the timing
defence in one place, so the unkind version goes
unopposed in the document a reviewer actually reads.

Citations: research-brain avenues audit of 2026-11-29
(96 avenues, 93 proposed, 3 shortlisted; finding
77bb4152); DEEP_DREAM_4_2026-11-29, method section
(nothing already registered was re-proposed; survivors
checked against the standing book).

Refinement: Part 7 in v2 gains two sentences: the
programme is two papers (the systems paper, final at
v0.5.0; the methods paper, H-A with H-H as its
mechanism test), and the avenue shelf is that
programme's audit trail, not a submission list. Every
registration and List B read filed today carries the
line "registered after X existed, before Y existed,"
naming both, on the pattern finding 55525028 already
uses.

## Item 11. Part 1 says the registrations survive, on the same day the plan amends them

Plan item: Part 1, first solid bullet.

Attack: small, and corrosive for exactly that reason.
"Registered protocols were followed and the
registrations survive" sits in the same document as a
recreated calib file (item 6), a fit-set amendment
(item 2), and a base-provenance amendment (item 3). A
careful reviewer quotes the two halves against each
other and trusts neither.

Refinement: Part 1 in v2 lists today's three amendments
by name inside the solid column, as amendments filed
before any affected output exists. The claim becomes
"registrations survive, with three amendments, listed
here," which is stronger because it is checkable.

## Item 12. H5 "met with qualification" lets a qualification do a verdict's work

Plan item: Part 1, the negatives bullet (the phrase
lives in the aggregate, section 4, and Part 1 repeats
it).

Attack: on transfer, the fitted temperature worsened
held-out ECE from 0.1056 to 0.3955. Calling H5 met,
with the qualification carrying the failure, is the
kind of sentence a reviewer circles in red, because
the verdict word and the evidence point opposite ways.

Citations: AGGREGATED_RESULTS_2026-11-29, sections 3
and 4 (the CAL-1 numbers and the H5 line);
lan2026detectiondecision.md (calibration must be
re-measured per target dataset; a typed model's
calibration does not transfer better than a plain
model calibrated on target data).

Refinement: Part 1 in v2 reads: "H5: the registered
calibration claim held on its own split and failed on
transfer; both are reported." No verdict word does
double duty. What cannot be answered today: the
aggregate is a delivered document; v2 records the
rewording as owed to any future version of it rather
than editing a delivered file silently.

## What cannot be answered today, collected

- Instrument validation beyond L0 with its new negative
  control: a true outward validation needs rivals'
  per-item outputs, and the acquisition window has not
  opened (plan List C). Disclosed in v2 Part 5.
- Seed replication of any headline read: routes A and B
  are unchosen (List C). Every single-run result today
  is labelled single-run where it is reported.
- W1 base identity beyond one log line and a hash: the
  original pod is gone (item 3). The basis is disclosed,
  not upgraded.
- The dual human check of extraction fields: needs
  human eyes (List C). Every literature-shaped claim in
  v2 carries the caveat until it lands.

Filed as research-brain findings alongside this file;
the refined plan is FINAL_PLAN_2026-11-29_v2.md, with
each change marked (refined: critique item N).
