# Deep check and perspective checks, 2026-11-29

Independent verification pass on the load-bearing claims of
2026-11-29. Desk work, $0, stored files only. Every claim was
recomputed from its primary artifact where one exists on this
VM. Where no local artifact exists, the claim is graded on
that basis and the gap is named.

## Part 1: per-claim verdicts

### Claim 1. The gate arithmetic. VERIFIED on the stored side; the session side rests on the pod capture.

Recomputed from the stored predictions
(v2_probe/uplift/preds_scale_probe_300.jsonl) using the audit
scorer's own verdict rule (audit_scorer.py, THR_A 0.5/0.5):

- Stored headline 0.0467 (14 of 300 correct and decided).
- Including-uncertain 0.5000 (150 of 300).
- Uncertain 274 of 300.
- Pristine headline 0.0132 (2 of 152). Falsified headline
  0.0811 (12 of 148).

Every stored number in the board note reproduces exactly.
The session headline 0.0433 is 13 of 300, so the difference
is exactly one item: 1/300 is 0.003333 repeating, and the
registered tolerance 0.0033 is strictly less than one item.
The tolerance defect is arithmetic, not interpretation.

The three deviating items are coin flips in the stored read
itself, read directly from the stored file: val:1378
probabilities 0.4998 and 0.5002, fake probability 0.4999;
val:3243, 0.4991 and 0.5009, fake probability 0.5; val:4934,
0.4996 and 0.5004, fake probability 0.5.

Weakening, named: the session-side numbers (0.0433, 275
uncertain, 297 of 300 agreement) exist only in the pod
capture and the board note. No session prediction file was
pulled to this VM, so the deviation set cannot be recomputed
locally. The stored half of the claim is exact; the session
half is a single capture.

### Claim 2. Amendment 1 soundness. Text VERIFIED; one relabelling weakens the outward read.

The amendment's leg 2 quote matches the registered text in
FINAL_HYPOTHESIS_2026-11-26.md word for word: "its
lost-correct count against its own no-abstention read is
under 1 percent of items." The leg 3 quote matches word for
word as well. Leg 1 survival (within 2 points) is unchanged;
the band grades failures only.

Band edges trace to the L0 table
(swarm_tests/listb/l0_restatement/L0_RESTATEMENT.md): 12.00
points is Stage A P1B, the largest leg 1 gap among ordinary
arms; 15.67 is Arm W P1A on the fitted read, the smallest
gap among the named collapses. The full stored table (gaps
0.00, 4.00, 4.00, 12.00, 49.67, 49.67, 51.67, 15.67, 4.33,
and the scale probe at 76.67) has no arm between 12.00 and
15.67, so the empty stretch is real in the stored reads.

Weakening 1: the edges are order statistics of the same
thirteen reads the band grades. The amendment carries this
limit itself (board attack 1, standing), and it is real:
zone C is empty in sample by construction, and nothing
validates the band on a held-out collapse.

Weakening 2: the design-pass precondition relabels six of
the eight census systems. The census marked all eight not
recoverable, with the forced-choice design fact standing
beside the mark. The amendment marks six of them design-pass
on a reading of their published protocol prose, a reading
protocol the amendment itself calls untested. No new
evidence about the six systems arrived between the census
and the amendment. The outward result therefore reads softer
after the amendment than the census left it, on prose
reading alone.

### Claim 3. Census denominator integrity. VERIFIED as recorded, with the file's own cautions standing.

ACQUISITION_CENSUS.md freezes eight systems across three
benchmarks (six on MMFakeBench, the fine-tuned CLIP
reference on NewsCLIPpings, LAMAR on VERITE), frozen as of
2026-11-26 from the two named sources, with the voiding rule
stated: any later change to the list voids the prediction
instead of editing it. Recoverability is 0 of 8 on all three
legs. The file itself states it is a prediction check on
release practice, not a result, and records that every
release type is unknown rather than guessed.

One caution beyond the file's own: the recoverability
prediction (leg 1 under 100 percent, leg 2 under 50 percent)
is satisfied by almost any release landscape short of full
per-item releases. A 0 of 8 read at the floor confirms the
prediction the way an empty room confirms a prediction that
few people would attend. The census is solid as a census;
its weight as a prediction success is small.

### Claim 4. W1 in band. VERIFIED as recorded; strength limited to a single pod capture.

Research-brain runs row 90ea2c62 records tune macro-F1
0.6213 against the original 0.6533, difference 0.0320,
inside the registered 0.05 band; tune accuracy 0.6190
against 0.6571; trainable parameters 114,728,323; checkpoint
header sound (804,696,880 bytes, 416 tensors). The
arithmetic checks. But no local artifact exists: the
checkpoint sits on the pod's persistent volume, and the
in-band claim rests on the pod capture transcribed into the
brain row. It should be cited as a recorded capture, not as
a locally verified artifact, until the checkpoint is pulled
off the volume and re-read.

### Claim 5. S1 verdict. VERIFIED, and the file is conservative in the right direction.

Spot check against LAYA_FINAL_RECORD.md section 2.3: the
CAL-1 temperature 8.4214, held-out ECE 0.1056 plain against
0.3955 fitted (worse by 0.2899, arithmetic checks), the
split-half refit T of 1.65 improving held-out ECE from
0.0994 to 0.021, and the NewsCLIPpings pack temperature
3.857 with held-out ECE 0.0127 all match the record exactly.
The S1 file's verdict (untestable as registered, neither
confirmed nor killed) follows from a fact it verifies: all
5,721 frozen retrieval rows carry one date, 2026-11-23, and
the only drift artifact measures evidence overlap, not
judged delivery. The file refuses to report the CAL-1 decay
as an S1 result. That refusal is correct and should be kept.

### Claim 6. Probe margins under 0.013. VERIFIED.

From the Fix C artifact (swarm_tests/fix/gate_knob/
GATE_KNOB.md), computed on the stored predictions: Stage A
P0 top-2 margins run 0.0000 to 0.0064 (median 0.0018); Stage
B fitted, 0.0000 to 0.0128 (median 0.0032). All 300 items in
both stages sit under 0.013, and under 0.05. The claim as
stated holds for the P0 choice form on the frozen 300 probe.

### Claim 7. Money. VERIFIED at the record level; the balance is a carried-forward read.

The closeout ledger closes exactly: funded $19.83 minus
final balance $3.2084 equals spent $16.6216. The research
brain records 34 runs started on 2026-11-29 with a combined
cost of $0, so swarm spend today is $0 in the brain's own
rows. Two disclosures travel with the figures and are
already in the closeout file: the $3.2084 balance is the
live read from the final review, carried forward, not
re-read today; and $4.4042 of the spend sits inside
probe-pod spans the ledger cannot attribute to a funding
tranche. Neither changes the totals.

## Part 2: perspective checks

### (a) The hostile IEEE reviewer

Strongest attack: the day's output is amendments, not
results. The instrument was repaired three times after its
reads were seen (a graded band fitted on the reads it
grades, a precondition that relabels six of eight outward
systems, a control swapped after it fired), each time by the
same team that runs the instrument, each time in the
direction of a softer verdict. The outward hypothesis, the
paper's centre, has zero tested systems. The loop hypothesis
has zero runs past its gate. A reviewer can write "the
authors audit everyone but themselves, and when their own
instrument fired, they amended it" and the day's file order
gives that sentence its footnotes.

What survives the attack: the failed gate attempt stands on
the record as failed, permanently, beside any later attempt;
the leg 2 bake-off closed against repair, at cost to the
authors' own control; the leg 2 text is untouched word for
word; the scorer audit history shows this team publishing a
correction that destroyed its own earlier headline. The
amendments are dated, sourced, and carry their attacks
inside them. That is not the file of a team hiding repairs.

### (b) The statistician

Strongest attack: multiplicity and selection. The band edges
are the extreme order statistics of thirteen reads, chosen
after those reads were seen; zone C is empty in sample by
construction, so the band cannot misgrade anything in sample
and says nothing calibrated about the next collapse. Dozens
of desk tests ran today with no error control across them.
At n of 300, one item is 0.33 points, and the study's own
re-judging noise floor is stated at 2.1 to 2.4 points, so
headline differences of one or two items carry no inferential
weight at all. The gate episode itself, a tolerance written
as 0.0033 where 1/300 was meant, shows the numeric discipline
was decimal-deep in at least one registered place.

What survives: the legs that carry inferential claims use
paired resampling intervals throughout, and the registered
leg 2 was not moved despite a full bake-off looking for a
defensible way to move it. The one-item arithmetic is exact,
not estimated. The negative results are reported with counts
(274 of 300, 25 of 300, 0 of 8), which lets any reader
recompute the weight of each claim, as this check did.

### (c) The replication skeptic

Strongest attack: the study's own probe read does not
reproduce bit for bit on a fresh runtime on the study's own
recorded stack; three of 300 verdicts flip on floating point
jitter because the checkpoint's probabilities sit at 0.499
and 0.501. The W1 recovery is a retrain from a recorded
recipe, not the lost artifact, and its fingerprints differ
from the original (the loss trace starts at a different
value). Nearly every number in the study is a single-session
read, and the one checkpoint recovered today lives on a pod
volume that has not yet been pulled to durable storage.

What survives: the stored prediction files carry full
provenance, down to per-item input hashes, and this check
recomputed the stored pass-1 read from those files and
matched the record exactly, every leg. The environment that
produced the stored reads is pinned in the files themselves
(torch 2.14.1, transformers 5.19.0). The coin-flip structure
is not hidden; it is measured, named, and filed as a finding
about the checkpoint. A replication that flips three coin
flips and matches everything else is, on this probe, what
replication looks like.

### (d) The dataset auditor

Strongest attack: the frozen evidence is single-date. All
5,721 retrieval rows are dated 2026-11-23, so every drift
sentence in the programme is structurally untestable until a
second retrieval day exists, and S1's honest verdict proves
it. The census rests on extraction fields that are LLM-draft
with the human dual check still pending, and every release
type in it reads unknown, which is absence of documentation
rather than documented absence. The frozen denominator
excludes six systems named in the study's own landscape by a
freezing rule; the rule was stated in advance, but an auditor
notes that the frozen list also happens to contain no system
with a documented abstention mechanism, which is the
population the hypothesis is about.

What survives: the freezing rule and its voiding condition
were written before the census ran, and the census publishes
its exclusions by name. Release types are recorded as
unknown rather than guessed, which is the auditor's own
standard. The single-date fact is disclosed inside the S1
file itself, with the exact artifact that would repair it
named. Per-class gold counts on the probe (152 pristine,
148 falsified) are published, not buried.

## Defend hardest

1. Leg 2 standing unrepaired, and its read on Stage A P0:
   arbitration on this study's own outputs destroys 25
   correct labels of 300 (8.33 percent) against a registered
   bar of under 1 percent. Recomputed today from stored
   files; exact.
2. The stored pass-1 read and its coin-flip structure:
   headline 0.0467, uncertain 274 of 300, and the three
   deviating items sitting at 0.499 and 0.501 in the stored
   read itself. Recomputed bit for bit from the stored
   predictions.
3. The CAL-1 decay: a temperature fitted on one distribution
   worsens held-out ECE from 0.1056 to 0.3955 on a read that
   played no part in fitting or selection, with the
   split-half repair beside it. In the final record, numbers
   verified today.

## Soften or drop before paper two is drafted

1. Any wording that the leg 1 band detects collapses. On the
   stored arms it grades them, with edges taken from those
   same arms. Say grading, on the arms in hand, until a
   held-out collapse exists.
2. The census framed as a prediction success. Report it as
   what it is, a release-practice census with a frozen
   denominator and 0 of 8 recoverability, and let the
   prediction sentence carry no more weight than a floor
   read can bear.
3. "W1 recovered." The original artifact is still lost. Say
   a recipe-recovered retrain, in band on the tune read as
   recorded in a single pod capture, with the checkpoint
   still to be pulled off the pod volume and re-verified.
