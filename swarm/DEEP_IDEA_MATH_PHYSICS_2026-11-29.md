# Deep idea, math and physics, 2026-11-29: the name outlives the quantity

## Method

One pass, owner-ordered, sitting one layer above the day's
math audits (math audit 1 scoring, math audit 2 gates, math
audit 3 training and race, the deep math review board with its
supplement, the tempered rescoring, the vision teardown, the
comparative autopsy with its errata, the MMFakeBench
re-simulation, the knob inventory) and above the pipeline
failure map being written from the same audits by a sibling
pass. That map catalogues where the pipeline breaks; this pass
does not repeat its catalogue. Its job is the hypothesis layer:
one deep idea that states the math failures and the physics
failures as a single claim, six hypotheses under it in two
families, the experiment for each, and the desk experiments run
in full on stored files before this file was written. The pass
and kill conditions below were fixed from the audit record
before the scripts ran. Every number in the results section
comes out of the five scripts saved beside this file
(exp_a_tolerance_audit.py, exp_b_computation_order.py,
exp_c_information_ledger.py, exp_d_path_census.py,
exp_e_fitted_numbers.py, with their _out.json outputs). Cost:
$0, desk work only. The MMFakeBench test set stays closed;
every experiment reads stored validation, tune, probe, or
held-out outputs.

## The deep idea

Every failure found in this pipeline today is one failure in
two costumes: a name that outlived its quantity. The math
failures are names kept while values moved underneath them: a
tolerance smaller than one item, an average whose computation
order was never stated, a threshold fitted in one space and
spent in another. The physics failures are the same names kept
while information drained underneath them: five computations
answering to "the probability", stages that destroy labels no
later stage can restore, and bars set inside the weather of
the machine that reads them; a pipeline does not transport
numbers, it transports named quantities, and it breaks exactly
where a name survives a transformation its quantity did not.

## The hypotheses

### Math family: claims about the quantities and the rules

**M1, the quantum claim.** A tolerance or bar stated on a
proportion is measurable only if it is an integer count of
items at its own n; anything under one item, and any decimal
that is not an integer multiple of 1/n, cannot be applied as
written, and the study's registered set contains such bars.
Deciding quantity: the item conversion of every registered
proportion and count bar. Pass: at least one registered bar is
sub-quantum (width under 1 item). Kill: every registered bar
is an integer item count of at least 1 item.

**M2, the computation-order claim.** Averaging order and
rounding provenance move reported values at the reported
precision, so a headline value quoted without its computation
order is under-specified: two honest computations of the same
named quantity from the same stored file can disagree in the
last reported digit, and some can disagree well above it.
Deciding quantity: the count of headline AUC and ECE reads
whose 4-decimal value changes across the registered variants
(per-class then average against pooled; round-first against
average-first; the two stored ECE binnings against equal-mass
binning). Pass: at least 2 reads move. Kill: no read moves.

**M3, the fitted half-life claim.** A fitted number's headline
life is bounded by its fit split: every fitted number that
headlined a verdict in this study on a fit split of at most
210 items failed held-out checking, was demoted, or survives
only as an unidentified point, and no such fit survived with
its identity intact. Deciding quantity: the inventory of
fitted headline numbers with fit split size and held-out fate,
plus a split-half transfer test on the one calib slice stored
in full. Pass: the inventory shows no counterexample, a fit at
n at most 210 that headlined and passed held-out checking
unchanged and identified. Kill: one such counterexample.

### Physics family: claims about information and numerics in the movement

**P1, monotone locatable loss.** Label information loss
through the pipeline's stages is monotone and locatable stage
by stage from stored reads: each stage's entering and leaving
correct counts can be computed, the losses rank, and one stage
holds the largest single loss. Deciding quantity: the stage
ledger over the probe chains (judging to verdict rule, verdict
to gate delivery, and the fitting stage read as applied
against as specified). Pass: the ledger closes for every named
chain and the largest stage loss is unique. Kill: any named
stage whose counts cannot be recovered from stored files, or
a tie at the top.

**P2, the jitter floor.** Session jitter is a physical floor,
not a nuisance: at n = 300 the re-judging noise floor is 2.1
to 2.4 points (6.3 to 7.2 items, finding 743f3fce as carried
by the board), the one measured session deviation was 3 items,
and the worst-case headline jitter is about 8.7 items, so any
bar tighter than about 7 items at n = 300 measures weather,
not systems. Deciding quantity, desk leg: the count of
registered bars inside the floor, from the same enumeration
as M1. Pass (desk leg): at least 3 registered bars inside the
floor. Kill (desk leg): at most 1. The full form is decided
only by the hub experiment E-F below.

**P3, the identity failure.** The five probability paths are
not five errors but one identity failure: the pipeline
transports several different quantities under the single name
"probability", and its stored files cannot tell them apart.
Deciding quantity: the census of stored prediction files by
producing path, and the share of files that name their own
path in their own fields. Pass: at least 3 distinct paths
attested in stored prediction files, and under half of files
naming their own path. Kill: at most 2 paths attested, or a
majority of files self-identifying.

## The experiments, defined

**E-A, the tolerance audit (DESK, decides M1 and the desk leg
of P2).** Data: the registration files (final hypothesis and
Amendment 1, the loop-test PRD, the sufficiency-race PRD, the
W1 retrain PRD, the ranking registration with its errata, the
board note). Procedure: enumerate every registered tolerance,
allowance, and bar stated on a proportion or a count; convert
each to items at its own n; flag sub-quantum, non-integer, and
inside-floor (width or required movement at most 7 items at
n = 300, against the measured floor). Decision thresholds in
probability space (THR_A, THR_B, THR_W, Phase 3 tau, the gate
margin knob, the AUC line, the gated target) are listed
separately as out of species for the quantum rule and are not
counted. Read: the counts. A pass for M1 means the study's own
rulebook contains bars that cannot be applied as written; a
kill would clear the rulebook and leave the 0.0033 incident a
one-off.

**E-B, the computation-order audit (DESK, decides M2).** Data:
the stored prediction files behind every headline AUC and ECE
on file (the four reads of the saved AUC recompute, the
MMFakeBench baseline validation read, the four VERITE arm
reads, the four noul screen AUC and ECE reads, the CAL-1 raw
and tempered ECE reads). Procedure: recompute each read under
the registered variants and count moves at 4 decimals. Read:
the count and the movers named. A pass means the study's
citation rule must grow: every quoted value names its
computation order beside its path. A kill would mean the
0.9303 incident was a single slip, not a species.

**E-C, the information ledger (DESK, decides P1).** Data: the
stored probe prediction files (Stage A, Stage B, Arm W, scale
probe), the two calib fit files, and math audit 1's stored
gated reads. Procedure: for each chain, count forced-correct
labels at judging, headline-correct labels after the verdict
rule, and delivered-correct labels after the gate; read the
fitting stage as the applied rule against the specified rule
(temper first, then threshold, the tempered rescoring's own
procedure). Read: the ranked stage losses and whether the
largest is unique. A pass locates the pipeline's largest
information loss in one named stage, which is where any repair
money goes first. A kill, a stage whose counts are not in the
stored files, would itself be a provenance finding.

**E-D, the probability-path census (DESK, decides P3).** Data:
every stored prediction file on this VM (preds, capture, and
paired prediction files, deduplicated by sha256). Procedure:
classify each unique file by its own fields into P1 (predict
path), P2 (training-side tempered), P3 (captured gap), or
unidentifiable; count P4 and P5 artifacts separately (they
store no prediction rows); check whether any file names its
own path in its own fields. Read: the counts and the
self-naming share. A pass means the identity failure is the
normal state of the stored record, not an episode. A kill
would mean the files mostly speak for themselves and the
teardown overstated the case.

**E-E, the fitted-number inventory and transfer test (DESK,
decides M3).** Data: the audits' fitted numbers (CAL-1 and its
split-half repair, THR_B, THR_W, the Phase 3 frozen point, the
NCP pack temperature, the Stage B fit surface) and the Stage B
calib prediction file in full (200 pair-only rows). Procedure:
tabulate each fitted number with fit split and held-out fate;
then split the calib slice in half by a fixed seed, run the
study's own fit procedure (fit_calib.py: NLL temperature,
balanced-accuracy threshold over tempered values) on one half,
apply it as specified to the other, both directions, and read
delivered balanced accuracy against the in-sample value and
against the plain rule on the same held half. Read: whether
any inventoried fit is a counterexample, and what the transfer
test does to the fitted parameters and to the delivered rule.
A pass bounds every future fit by its split: the registration
must state fit n beside the number, and a fit under a stated
size cannot headline. A kill restores fitted numbers to
ordinary evidence.

**E-F, the two-runtime jitter measurement (HUB, registered
only, decides the full form of P2).** Data: the frozen 300
probe and the scale probe checkpoint, judged pass-1 in a fresh
hub session under the board note's corrected gate, per-item
deviations printed. Procedure: compare the session read
against the stored read item by item, as the 2026-11-29 first
attempt did (3 deviations, headline off by exactly one item),
and record the deviation count as a property of the runtime
pair. Read: the deviation count. If a second, independent
runtime pair also deviates by at least 3 items, the floor is a
property of the runtimes, and every bar under it is retired or
restated in items above it. If two runtimes agree to 0 items
at identical settings, the floor was that day's weather, P2's
full form is killed, and the desk leg stands only as a count
of tight bars, not as physics.

## Results, with verdicts

**E-A: M1 PASSES. The desk leg of P2 PASSES.** Seventeen
registered proportion and count bars were enumerated. One is
sub-quantum: the loop PRD's reproduction tolerance, headline
within 0.0033 at n = 300, which is 0.99 items, a tolerance no
runtime can satisfy or violate as written (M1's kill required
none; one is enough, and it is the one that already fired
once, on 2026-11-29). Seven bars are non-integer at their n,
including two pass-1 values the loop legs are stated against:
0.0467 and 0.0811 are rounded decimals of 14 of 300 and 12 of
148, so the legs quote their own comparators at a precision
the comparators do not have. Ten bars sit inside the jitter
floor: both reproduction tolerances (0.99 and 2 items), both
legs of the board's corrected gate (1 item, 3 items), the leg
1 survival line (2.00 points, 6 items, under the floor the
board itself recorded), the leg 2 bar (at most 2 items), the
race tie width (0.005 accuracy, 1.5 items), ranking Gate 2 as
first written (3 items; its errata at 2 items sits inside
too), and two H-H legs whose stored comparators sit at the
line (leg 2's point leg, distance 1 item; leg 3, distance 0,
the stored including-uncertain value is exactly 0.5000). One
more bar sits at distance 0 with no floor to judge it against:
H-H leg 4 at n = 148, where jitter has never been measured.
Only three bars are clean on every check: the leg 1 band's
lower edge (36 items), H-H leg 1 (a required movement of 137
items), and the strong form (a required movement of 115
items). Fourteen of seventeen registered bars carry at least
one flag. The pattern is not that the study writes bad bars;
it is that bars were written in the units nearest to hand,
decimals for tolerances and percents for losses, and the
conversion to items, the only units the data can pay in, was
never run until today.

**E-B: M2 PASSES, by a wide count.** Fourteen of nineteen
headline reads move at their reported precision under at least
one registered variant. The movement has three distinct
sources, and they are not the same size. The pooled
one-vs-rest variant moves all nine macro AUC reads, by up to
0.056 points (the MMFakeBench baseline validation read: 0.5755
as a macro mean, 0.5196 pooled): "macro OvR AUC" without its
averaging order names two quantities that can sit on opposite
sides of a claim. Equal-mass binning moves five of six ECE
reads, and on the noul screen reads it moves them by up to
0.094 (Stage B pair-only ECE 0.0182 equal-width, 0.1126
equal-mass), because the screen's probabilities are compressed
near 0.5 and the equal-width bins at the edges are nearly
empty; the binning family is a load-bearing part of an ECE
value on this data, and no ECE on file names it. Rounding
order moves exactly one read, the MMFakeBench winner
validation AUC, where round-first reproduces the recorded
0.9303 and average-first gives the exact 0.9302 (16279/17500):
the study's single most quoted AUC is the one value in the
set whose last digit is a provenance question. What does not
move is also recorded: the two stored equal-width ECE binnings
agree on all six ECE reads (as math audit 1 found), the four
screen AUCs move under no variant, and the CAL-1 tempered ECE
(0.3955) is stable under every variant tried, so the CAL-1
verdict never rested on an order choice. M2's sharpened form,
after this count: a value is under-specified unless it names
its averaging order, its binning family where it has one, and
its rounding order; the first two are the live ambiguities,
the third is a one-digit provenance debt on one number.

**E-C: P1 PASSES.** The ledger closes: every named stage's
entering and leaving counts were computed from stored files,
and the largest single-stage loss is unique. The ranked
losses, in correct labels destroyed at the stage: the scale
probe's verdict stage, 136 (of 150 correct choices, the
verdict rule converted 136 into abstentions and left 14
decided-correct; this is the Amendment 15 null stated as a
stage loss); the Arm W verdict stage under its specified rule,
79; the Stage B P0 verdict stage under its specified rule,
75; the EvidenceGate stage on Stage B, 65 (155 forced-correct
entering, 90 delivered correct of 173 decided); the Stage B
P1A verdict stage under its specified rule, 58; the gate on
Stage A, 43 (154 entering, 111 delivered of 204 decided); the
Stage A verdict stage, 25 (the leg 2 count against the study's
own control arm, the smallest loss in the ledger and the one
the hypothesis was built around). The fitting stage's entry
is of a different kind and is reported as such: read as
applied, Stage B P1A's verdict stage appeared to lose 4 labels
where the specified rule loses 58, so the space mismatch
concealed 54 lost labels and printed 54 phantom
headline-correct in their place; on Arm W it concealed 45 of
79. And one boundary fact the ledger surfaced on its own: 21
of the 300 Stage B P1A items carry the stored fake probability
0.5006 exactly, and they read differently under the specified
rule applied by tempering and under the same rule expressed as
a raw threshold at the equivalent value 0.50060032, because
the stored values are rounded to 4 decimals and the mass sits
on the boundary. The first version of this experiment's script
used the raw form and disagreed with the tempered rescoring by
exactly those 21 items; the tempering form governs, the script
was corrected, and the disagreement is kept here because it is
M2 operating on counts, not on fourth decimals: rounding
provenance moved 21 verdicts.

**E-D: P3 PASSES.** Fifty-three unique stored prediction files
(52,135 rows) were censused after deduplication; the pulled
pod copies and staging copies collapse into their originals.
Three of the five paths attest in prediction files: P1, the
predict path, 28 files and 19,913 rows; P2, the training-side
tempered path, 11 files and 29,892 rows; P3, the captured-gap
path, 13 files and 2,120 rows. P4 and P5 store no prediction
rows at all: P4 leaves reports, P5 leaves two fit files, and
their reads live in result files that name neither. One file
is unidentifiable in the strong sense: preds_pilot30.jsonl,
210 rows, carries no probability fields of any kind, so no
path can be assigned to it from anything it contains. And the
self-naming count is zero: not one of the 53 files carries a
field stating its temperature or its path. Provenance for
every stored probability in this study lives outside the file
that carries the probability, in scripts, run logs, and audit
memory. P3's pass condition asked for under half of files
naming their own path; the measured share is 0 of 53.

**E-E: M3 PASSES in its stated form, with a rider that cuts
the other way and is not smoothed.** The inventory holds seven
fitted numbers. Of the three that headlined verdicts with a
fit size on file, all at 100 to 210 items: CAL-1's temperature
8.4214 (fit on 210) failed held out, worsening ECE from 0.1060
to 0.3955 on a read it never saw; THR_B (fit on 100 per form)
was demoted when its space mismatch was found; THR_W (fit on
100 per form) was demoted with it, and its evidence threshold
is the end of a flat ridge, balanced accuracy 0.51 from raw
0.0134 to 0.9951, so the fitted value is not identified by its
own fit. The two fits that held, the Phase 3 frozen point and
the NCP pack temperature 3.857, carry no fit size on file,
which is the provenance form of the same gap: the study cannot
say how large the evidence under its surviving fits was. The
split-half repair of CAL-1 (temperature near 1.65) held on its
read and never headlined, so it is not a counterexample. The
transfer test then adds the rider. Split in half by a fixed
seed, the Stage B calib slice's two halves fit temperatures of
0.03 and 5.02, a factor of about 167 apart, both at the search
grid's walls, on the same 200 items from the same slice: the
fitted temperature does not survive contact with the second
half of its own evidence. But the delivered rule mostly does:
balanced accuracy transferred within 0.047 in both directions
(0.6032 in-sample to 0.5564 held; 0.5564 in-sample to 0.6032
held), and the full fit's rule delivered the same on each held
half as the half's own fit. So the half-life binds the
parameter, not the delivered accuracy, on this slice: what a
small fit cannot promise is that its number means anything,
even when the rule it rides on happens to travel. M3 stands
for registrations (state fit n, and do not headline a fit
whose identity a half-split of its own slice would not
reproduce), and it does not license the stronger claim that
small fits deliver badly; on this slice, one did not.

## What the verdicts do together

Six desk legs, six passes, and the passes are not six separate
results. They are the deep idea measured six ways: the
rulebook's bars are written in units the data cannot pay
(M1), the headline values do not name the computations that
produced them (M2), the fits do not carry the size of their
own evidence (M3), the losses concentrate in named stages that
no aggregate reports (P1), the bars sit inside the machine's
weather (P2, desk leg), and the central transported quantity
has no identity papers (P3). The one leg still open is the
physical one: E-F, the two-runtime measurement, is registered
above and rides the next hub session, and until it runs, P2's
full form is a desk count with a mechanism, not a measurement.
Nothing in this pass touches a registered leg of the final
hypothesis, proposes a wording change to it, or reopens the
closed test set.

## Filing

Research brain: run 466656e6-3234-4a12-8b6a-09ec451394f1; the
deep idea as avenue ce530d83-3dd4-472d-954c-020d65b8cb0c
(proposed); five findings, one per desk experiment (tolerance
audit 258dd4af, computation order b843e18c, information ledger
5fe59cfb, probability paths 8dd39b68, fitted numbers
f4f40833), each read back. Scripts and outputs beside this
file: exp_a_tolerance_audit.py, exp_b_computation_order.py,
exp_c_information_ledger.py, exp_d_path_census.py,
exp_e_fitted_numbers.py, and their _out.json files. Copy under
swarm/ in the repository beside the math audits.
