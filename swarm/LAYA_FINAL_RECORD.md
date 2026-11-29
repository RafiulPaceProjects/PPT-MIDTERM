# LAYA: The Final Record

One complete record of the LAYA misinformation study, v1 and v2,
written after all experimentation closed on 2026-11-23. Every number
in this file traces to a named artifact; section 8 is the map. Where
two sources disagreed, the audited or canonical value is used and
the disagreement is noted where it occurs. This record is the single
source from which the merged paper will be built.

---

## 1. The study in one page

**Question.** Can a small typed-decision vision-language model,
fine-tuned on a few hundred in-domain examples, classify misinformation
in image and caption pairs well enough to matter, and can retrieved
evidence or better question wording make it better still?

**Model.** LAYA-Vision (checkpoint `thaitea/laya-vision`, revision
f2fe3c12cb6d04c59d8a190250bf3fb40fc828dc), 201,161,347 parameters.
The model answers typed questions about a state that holds a caption
and an image. Two question forms carry every verdict in this study: a
choice question (which label applies) and a noul question (a scalar
fake-probability screen). An arbitration rule combines them: when the
choice label and the noul call disagree, the item is recorded as
uncertain. Two accountings are used throughout. Headline accuracy
counts uncertain items as wrong. Accuracy including uncertain counts
plain label agreement regardless of the arbitration. Source metadata
fields (`text_source`, `image_source`) are never fed to the model;
a rule using only those fields scores 0.9150 macro-F1 on the
MMFakeBench tune split, which is recorded as the leakage ceiling and
as the reason for the ban.

**Datasets.** MMFakeBench (four classes: original, textual
veracity distortion, visual veracity distortion, mismatch; validation
1,000 items, test 10,000 items). NewsCLIPpings, Merged-Balanced
validation (7,024 items, pristine against falsified pairings;
evaluation images are streamed, never stored). VERITE (three classes:
true, miscaptioned, out-of-context; 1,001 local rows in v1, and a
group-aware held-out carve of 200 in v2).

**V1 design.** A pre-registered grid on MMFakeBench: two arms (full
fine-tuning with the vision tower frozen, 114,728,323 trainable
parameters; and LoRA, rank 16) by two losses (the library's `rlcd` objective
and `soft_ce`, a soft-label cross-entropy) by three step budgets
(245, 490, 735), trained on 490 items (980 records, both question
forms), selected on a tune split of 105 items (210 records).
Carve sizes in this record are stated in items; each item
contributes two records, one per question form, so the tune and
calibration carves are 105 items (210 records) each. The
MMFakeBench test split was scored exactly once, after selection,
and stays closed. A
dedicated NewsCLIPpings arm was trained on a bounded train-split
carve (2,001 items). Five hypotheses were registered before the run:

- H1: the winner beats the zero-shot baseline on MMFakeBench test
  macro-F1 by at least +0.03, with the paired-resampling interval
  above zero and no class recall dropping more than 5 points.
- H2: the fine-tuned NewsCLIPpings arm reaches validation accuracy
  in the 0.55 to 0.65 band and beats the zero-shot figure by at
  least +6.24 points. The 6.24-point bar is the October
  frozen-representation probe's measured gain over zero-shot on
  NewsCLIPpings (+6.24 points, interval [4.76, 7.70]), adopted at
  the H2 re-aim as the improvement the fine-tuned arm had to
  match.
- H3: the MMFakeBench winner, transferred to VERITE with no VERITE
  training, reaches accuracy in the 0.38 to 0.48 band.
- H4: the winner's minimum per-class recall on tune is at least 0.25.
- H5: calibration fitted on the reserved calibration split brings
  tune ECE under 0.15 with accuracy unchanged.

**V2 design.** EvidenceGate, a pluggable state machine (Intake,
Route, PairOnly or Retrieve, Judge, Arbitrate, Done) that adds
retrieved evidence to the same model. Routing is per dataset pack
and per item, the per-item route firing on an uncertainty trigger.
Detached, the gate is byte-identical to the v1 pipeline; that was
verified, not assumed. Around it: a noul wording drill-down
(Amendment 11), a confirmation screen on untouched items
(Amendment 12), and a frozen-Wikipedia evidence arm (Amendments 10
and 13). All v2 evaluation items, thresholds, and success criteria
were registered before the runs that used them.

---

## 2. V1 results

### 2.1 The grid and the winner

Tune macro-F1, all twelve configurations (the zero-shot baseline
macro-F1 on the full 1,000-item validation set is 0.2079; no
tune-split baseline was computed):

| Arm | Loss | 245 steps | 490 steps | 735 steps |
| --- | --- | --- | --- | --- |
| Full | rlcd | 0.5667 | 0.5880 | 0.6061 |
| Full | soft_ce | 0.5954 | 0.6598 | 0.7389 |
| LoRA | rlcd | 0.4597 | 0.4505 | 0.1946 |
| LoRA | soft_ce | 0.6282 | 0.5726 | 0.7187 |

The winner is full fine-tuning, `soft_ce`, 735 steps, tune macro-F1
0.7389. `soft_ce` beat the library's `rlcd` objective in all six
matched pairs. That claim is scoped to the library objective as
implemented; which published method the library's `rlcd` corresponds
to was never verified against the library source, and the record
keeps the claim at that scope. The grid's LoRA runs use rank 16;
under `rlcd` they degrade with steps, to 0.1946 at 735 steps. In
the supplementary tier, rank 32 collapses (0.1168 at 490 steps;
0.2244 at 735), while rank 8 reaches 0.7037 at 490 steps. The
collapse mechanism is unverified and is not explained in this
record.

A supplementary tier of fifteen entries (thirteen ablation
configurations plus the two data-axis runs) ran under hard
isolation (it never fed selection, calibration, or the test pass).
Its data-size axis is the study's cleanest small result: at a fixed
490 steps with the winner's recipe, 122 training items give tune
macro-F1 0.1168 (the model collapses to one class), 245 items give
0.3670, and 490 items give 0.6598. The 0.1168 here and the rank-32
supplementary run's 0.1168 at 490 steps are the same value to full
precision (0.11678832...): both runs collapse to the same
single-class prediction pattern on the same tune split, so the
identity is a shared collapse value, not a copying error. A seed check (winner recipe,
seed 20261123) gives 0.7320 against the winner's 0.7389.

### 2.2 The three benchmark verdicts

**MMFakeBench (H1: MET).** The winner, scored once on the official
test split: accuracy 0.6130, macro-F1 0.6020, against the zero-shot
baseline's 0.2037 on the same 9,999 usable items (one item errors
under both models and is excluded from both sides). Paired
resampling: delta +0.3983, 95 percent interval [0.3853, 0.4108].
Per-class recalls all improve: original 0.617, textual distortion
0.834, visual distortion 0.512, mismatch 0.422. On validation the
winner scores accuracy 0.7690. H4 is also MET (minimum tune recall
0.6129, against the 0.25 bar).

**NewsCLIPpings (H2: NOT MET).** The zero-shot baseline, streamed
over all 7,024 validation rows, scores accuracy 0.5141 by collapsing
toward "falsified": it predicts falsified on 93.0 percent of rows,
with falsified recall 0.944, pristine recall 0.084, and a noul AUC
of 0.549. The dedicated fine-tuned arm (full, `soft_ce`, 245 steps,
4,002 training records) scores accuracy 0.5104, macro-F1 0.4436
against the baseline's 0.4036. It rebalances (pristine recall 0.164,
falsified recall 0.857) but lands 0.37 points below the baseline on
accuracy, far outside the registered band. An earlier October
full-split run recorded a zero-shot figure of 0.5083; the November
run's own streamed baseline, 0.5141, is the canonical comparator
here, and the verdict is the same against either.

**VERITE (H3: NOT MET).** The zero-shot baseline scores accuracy
0.3467, macro-F1 0.2819, with per-class recalls of 0.429 (true),
0.009 (miscaptioned, 3 of 338), and 0.612 (out-of-context). The
MMFakeBench winner transferred scores accuracy 0.3506, macro-F1
0.2798: flat, and below the registered band. Two process defects
were caught and repaired before this number was accepted (section
6); the figure above is from the verified re-run.

The pattern across the three verdicts is the v1 finding.
MMFakeBench falsity is largely stylistic, carried in how items are
made, and a small fine-tune learns it. NewsCLIPpings and VERITE
falsity is per-item and factual, a matter of whether this caption
belongs to this image, and the same recipe does not learn it from
pairings alone. That gap is what v2 was built to test.

### 2.3 Calibration, including CAL-1 and the split-half repair

H5 is MET as registered. Temperatures fitted on the calibration
split only (105 items, 210 records; choice temperature 8.4214; the score and
noul temperatures stayed 1.0) moved calibration-split ECE from
0.2664 to 0.0865, and tune ECE from 0.1941 to 0.0778 with tune
accuracy unchanged at 0.7857.

The qualification (finding CAL-1) matters more than the verdict.
Applied to the winner's held-out validation predictions, which were
never used for fitting or selection, the fitted temperature makes
calibration worse: ECE 0.1056 raw against 0.3955 at T = 8.4214.
The calibration split is drawn from the training distribution, and
its fit encodes that distribution's overconfidence. The repair is a
split-half check on the same held-out predictions: a temperature
fitted on one 500-row half (T = 1.65) improves the other half's ECE
from 0.0994 to 0.021, and a full-validation fit gives T = 1.6. A
same-distribution fit transfers; a training-distribution fit does
not. Both packs therefore ship at T = 1.0, the exact evaluated
model, with the matched fit documented as the deployment
alternative. The NewsCLIPpings pack passed the same gate in the
other direction of travel: its fitted choice temperature (3.857,
from its own calibration split) gives held-out ECE 0.0127 against
0.0120 raw, so it also ships at T = 1.0.

### 2.4 Competitive position

Protocol discipline decides every comparison here; the landscape
work found at least six distinct protocols circulating under
MMFakeBench's name. On the one fully specified protocol (official
test split, all items, four-class macro-F1), the ranking is:
GPT-4V inside the benchmark's agent framework 0.615; this study
0.6020; SCPO (Qwen2-VL-7B, Top-1 extraction) 0.573; GPT-4V with
standard prompting 0.488. One further system reports 0.5866 with its
split unverified, so its position is conditional. This study is
therefore second overall and first among trained systems on that
protocol, with a 201M model, 490 training examples, and no
retrieval, tools, teacher model, or test-time search. On
NewsCLIPpings, the published fine-tuned reference (CLIP, trained on
the full 71,072-item train split) reaches 66.1; every system above
roughly 85 on that benchmark uses per-item external evidence. On
VERITE multiclass, the published best is LAMAR at 54.9, trained for
the task; the higher VERITE figures in the literature are binary
framings or evidence-based systems.

### 2.5 Cost summary (v1)

The main run lived on one secure RTX 4090 pod for about 7.6 hours
at $0.90 per hour all-in. Total pod spend was about $6.83 (start
balance $9.7725, a mid-run credit of about $10.05, final balance
$12.9967; the credit term is a bracketed estimate, so the spend
carries about $0.10 of uncertainty). The per-training cost table
across all 29 trainings totals $2.14 of metered training time.
Pre-run sunk costs were $0.17 (rehearsal) and $0.72 (pre-grid burn).
Spend on the hosted writing model for this run was $0. The full
ledger is section 8's business; the detail lives in the bundle.

---

## 3. EvidenceGate (v2)

### 3.1 Design

EvidenceGate wraps the v1 model in a state machine. An item enters
at Intake, is Routed (by dataset pack, and by an uncertainty
trigger for the per-item route), goes to PairOnly or Retrieve, is
Judged by LAYA-Vision with the evidence block in its context when
retrieved, and passes through Arbitrate, the same choice-and-noul
arbitration as v1, to Done. The evidence arms differ in how their
evidence pools were built. Retrieval ran in two variants: variant
A built its search queries deterministically from extracted
entities (an NLP-only pipeline), and variant B sent the same
extracted spans to a small language-model harness, which returned
a one-line claim and its own queries. P0 is pair-only. P1A judges
variant A's pool with fact-check domains excluded and the date
rule enforced; P2A judges the same variant A pool with fact-check
domains included; P1B judges variant B's pool, fact-check domains
excluded and date-enforced, as the measured variant against the
headline arm. On the 30-item pilot, the gate's own modes
read: always-on evidence 0.4000, triggered routing 0.3333 with five
flips blocked to uncertain, and a trigger fire rate of 1.0. The
trigger fired on every pilot item, which is a finding about the
trigger threshold against this model's confidence distribution,
not about the gate's plumbing.

### 3.2 The retrieval collapse and repair

The first retrieval pass ran up to about 23 query streams at once.
That tripped the search backend's unusual-traffic suspension, and
with the fallback engine blocked by the egress proxy, the search
layer returned empty result lists silently. Counted from the
snapshot files' pool sizes, empty (item, variant) pools were:
probe 481 of 600, VERITE 375 of 400, Stage B carve 630 of 700,
pilot 21 of 52. Those snapshots were failed retrievals, not
retrieval results, and no judging was ever scored on them for the
evidence arms.

The repair ran serially: one query at a time, one second apart, a
circuit breaker that paused for 240 seconds after ten consecutive
empty returns, frozen query lists unchanged. The first repair
attempt reached 400 of 481 probe pairs but kept its output in
memory and lost it when the session ended; the script was then
patched to checkpoint every pair to disk and to resume
idempotently, and the repairs completed. Final states: probe 597
of 600 pairs non-empty (three pairs marked retrieval-failed:
val:3210 variant B, val:3694 variant A, val:5521 variant B; only
val:3694 loses its headline pool); VERITE 349 of 400; Stage B carve
694 of 700. After assembly, with verdict-content, fact-check-claim,
and same-source exclusions applied, headline coverage was 193 of
300 probe items (64.3 percent, above the registered 60 percent
claim bar) and 89 of 200 VERITE held-out items (44.5 percent). The
VERITE exclusions bit hard there (508 verdict-content and 377
fact-check-claim passages removed), which is itself part of the
VERITE evidence result: items that originate from fact-check
articles shed most of their retrievable context by design.

### 3.3 Frozen snapshots and the reproducibility audit

At probe end, the 30 pilot items were re-retrieved fresh, serially,
with the same query lists, and their passage-URL sets compared
against the frozen pools: 60 (item, variant) pairs, mean Jaccard
0.2161, median 0.1111. Live retrieval is not reproducible at a
one-day lag; result sets drift with engine availability and ranking
churn. That audit is the quantitative justification for the frozen
snapshot design: every v2 number below is computed against the
hashed snapshots, and any replication must start from them, not
from a fresh search. The audit's base is the 30 pilot items only,
and the record keeps that scope on the claim.

### 3.4 Pilot

Thirty items, the v1 NewsCLIPpings winner checkpoint, no verdict
registered at this size. Pair-only headline accuracy 0.3667;
evidence (P1A) 0.4000, paired delta +0.0333 with interval
[-0.0667, +0.1667]; P1B 0.4333. The pair-only labels agreed with
the frozen v1 comparator on 29 of 30 items, which verified that
the pod pipeline reproduced the v1 winner's behaviour before any
larger run depended on it.

### 3.5 Stage A: evidence at the frozen model

The v1 NewsCLIPpings winner judged the 300 probe items pair-only
and with evidence, scored at the registered noul threshold of 0.5.
All figures are the scorer audit's recomputation (section 3.7):

| Arm | Headline acc | Acc incl. uncertain | Uncertain |
| --- | --- | --- | --- |
| P0 pair-only | 0.4300 | 0.5133 | 44 |
| P1A evidence | 0.4500 | 0.5300 | 56 |
| P2A evidence | 0.4500 | 0.5300 | 56 |
| P1B evidence | 0.3800 | 0.5067 | 80 |

Paired delta, P1A against P0: +0.0200, interval [-0.0267, +0.0667],
under headline accounting; under the including-uncertain
accounting the gap is 0.5300 against 0.5133. At fixed coverage the
evidence arm is modestly ahead at every level (0.5375 against
0.4958 at 80 percent coverage; among decided items 0.5533 against
0.5039). The strata cut the other way: items with no evidence score
0.4953 headline, items with binding evidence 0.4795, and items with
corroboration only 0.3917, with falsified accuracy falling across
the same strata (0.9259, 0.8205, 0.6727). That gradient is
descriptive, not causal: stratum membership is a property of the
item, not an assigned condition, and items whose evidence survives
the exclusions may simply be harder items. The verdict is plain:
Stage A is NOT POSITIVE. The point estimate is small, its interval
crosses zero under both accountings, and the gain does not appear
in the strata where retrieval returned material.

### 3.6 Stage B: evidence in training, and the pristine collapse

Stage B fine-tuned the base checkpoint on the 500-item train carve,
each item in both question forms against its assembled evidence
context (1,000 records; full arm, `soft_ce`, vision tower frozen,
245 steps; loss 0.8468 to 0.7105). Of the 500 items actually
trained on, 74 had empty evidence blocks and trained with the
question and no evidence text (94 of the 600 record-built items,
train plus tune, counted from the built records), kept
deliberately so the tune split stayed representative. Under Amendment 6, the noul temperature and
threshold were fitted on the reserved 100 calibration items only
and frozen before the probe was scored: temperatures 0.0328
(pair-only) and 0.0300 (evidence), both near the fit floor because
the tuned noul is near chance on calibration items (NLL 0.6929 at
T = 1, 0.6897 fitted); thresholds 0.5456 and 0.5200; balanced
accuracy at threshold 0.63 and 0.58.

The audited probe table:

| Arm | Headline acc | Acc incl. uncertain | Uncertain |
| --- | --- | --- | --- |
| P0 pair-only | 0.2533 | 0.5167 | 155 |
| P1A evidence | 0.5000 | 0.5133 | 6 |
| P2A evidence | 0.5000 | 0.5133 | 6 |
| P1B evidence | 0.5067 | 0.5067 | 0 |

Headline accounting gives P1A a delta of +0.2467, interval
[+0.2000, +0.2967]. That number does not survive its own table.
Accuracy including uncertain is flat (0.5133 against 0.5167). The
pair-only arm abstains on 155 items and the evidence arm on 6; the
decided fraction is 0.4833 against 0.9800, and among decided items
pair-only is slightly ahead (0.5241 against 0.5102). At every fixed
coverage level the arms sit within 0.014 of each other. The
headline gap is produced entirely by the decided fraction: the
Stage B headline is an abstention collapse, not an accuracy gain.

The diagnosis underneath is sharper. The Stage B evidence model's
choice head labels 294 of 300 items pristine; of 148 gold-falsified
items, only 4 are labeled falsified, and all 4 are then nulled by
the arbitration, because no Stage B fake probability reaches its
fitted threshold on any item (P1A range 0.4986 to 0.5031 against
the 0.52 threshold). Falsified accuracy under headline accounting
is exactly 0 of 148, in all three evidence strata. The 0.5000
headline is carried entirely by pristine items (150 of 152 labeled
pristine and decided). P1B is the limiting case: it labels all 300
items pristine, and its including-uncertain accuracy is exactly the
pristine base rate. Evidence training mostly taught the model to
commit, and to commit to "pristine"; where both arms commit, it is
not more accurate. The Stage A winner shows the mirror image (it
labels 273 of 300 items falsified). Both accountings are co-primary
wherever Stage B is reported, and any citation of the 0.5000
headline must carry the falsified-accuracy figure beside it.

Cross-stage, corrected: scored each under its own registered rule,
Stage B P1A against Stage A P1A is +0.0500, interval
[-0.0533, +0.1533], and Stage B P0 against Stage A P0 is -0.1767,
interval [-0.2667, -0.0833]. The pair-only sign reverses because
the Stage B model abstains far more than the Stage A model under
its own fit.

### 3.7 The scorer defect and the audit

Two stored fields in the Stage B results were wrong, and finding
out why took a full audit. The board review flagged the file as
internally inconsistent: a cross-stage delta of +0.4367 that the
file's own headline accuracies (0.50 against 0.45) cannot produce,
beside a falsified accuracy of 0.0 that looked like a label error.

The audit recomputed every Stage A and Stage B figure from the
canonical prediction files through one code path, thresholds passed
explicitly. Every arm figure, stratum figure, within-stage delta,
and interval in both files reproduced exactly, including the 0.0.
The two contradictions had two different causes:

- The falsified 0.0 is not a scorer error. It is the pristine
  collapse of section 3.6, present in the predictions themselves.
- The cross-stage deltas are a scorer defect. The Stage B scorer
  kept its thresholds in a module-level dict that its main routine
  overwrote with Stage B's fitted thresholds, and its verdict
  function read that global. The cross-stage block passed Stage A
  prediction rows through the same function, rescoring Stage A at
  0.5456 and 0.52 instead of its registered 0.5. That collapsed
  Stage A P1A headline accuracy from 0.4500 to 0.0633, and the
  stored +0.4367 is exactly 0.5000 minus 0.0633. Both stored
  cross-stage values reproduce exactly when the defective path is
  repeated, which confirms the diagnosis. The corrected values are
  in section 3.6.

The audit also fixed the canonical record. The n = 300 generation
of the Stage A and Stage B artifacts is frozen with SHA-256 hashes
in a manifest; an earlier n = 298 generation (Stage B delta
+0.2483, P0 headline 0.2517) circulated in chat and in a status
note and is superseded wherever it differs. One item from the
audit is carried to section 7: arms P1A and P2A are numerically
identical in both stages, reproduced from the prediction files.
It was settled after the audit (board item G10, resolved in
v2_probe/G10_RESOLUTION.md): the identity is by data, not a bug,
as detailed in section 7.

### 3.8 The VERITE four-arm track

A group-aware 80:20 split of the local 1,001 rows (seed 20261122)
froze a held-out 200 (65 true, 65 miscaptioned, 70 out-of-context).
The adapted arm's step budget was selected on a train-side tune
carve: 245 steps (tune accuracy 0.35) over 490 (0.31), the loser
reported per the registration. Results on the held-out 200:

| Arm | Accuracy | Macro-F1 | Recall true | Recall miscaptioned | Recall OOC |
| --- | --- | --- | --- | --- | --- |
| BASE | 0.285 | 0.2154 | 0.2462 | 0.0000 | 0.5857 |
| TRANSFER (v1 MMF winner) | 0.320 | 0.2855 | 0.6615 | 0.2000 | 0.1143 |
| EVIDENCE (adapted + evidence) | 0.325 | 0.2497 | 0.3077 | 0.0000 | 0.6429 |
| ADAPTED (245 steps) | 0.330 | 0.3310 | 0.3538 | 0.3846 | 0.2571 |

ADAPTED minus TRANSFER is +0.010, interval [-0.080, +0.095]: the
registered success criterion (lower bound above zero) is NOT MET.
EVIDENCE minus BASE is +0.040, interval [-0.005, +0.090]. The
adapted arm has the most balanced per-class profile and the best
macro-F1, and the evidence arm recovers out-of-context items
(0.6429) at the cost of never calling miscaptioned. A prediction
recorded in the registration put ADAPTED in the low-to-mid 0.40s;
it landed at 0.330, and the miss is on the record. These numbers
are a 20 percent carve under this study's protocol and are not
comparable to published full-set VERITE figures; the v1 H3 verdict
is untouched by them. The BASE arm is also not the v1 zero-shot
baseline of section 2.2 (0.3467): that figure covers all 1,001
rows (338 true, 338 miscaptioned, 325 out-of-context), while BASE
here is the same checkpoint read on the 200 held-out rows only
(65, 65, 70).

### 3.9 The AM6 noul read, two stages by two arms

Noul AUC on the 300 probe items, from the stored predictions
(noul_report.json):

| Stage | Pair-only | Evidence |
| --- | --- | --- |
| Stage A | 0.5911 | 0.5819 |
| Stage B | 0.5917 | 0.5798 |

Raw ECE runs 0.0131 and 0.0542 (Stage A pair-only and evidence)
and 0.0182 and 0.0425 (Stage B). The screen barely moves between
stages and arms: evidence, in training or in context, did not make
the noul a better discriminator on NewsCLIPpings. That flatness is
part of why the drill-down of section 4 was run at all.

---

## 4. The noul drill-down

### 4.1 Why the screen needed work, and the eighteen wordings

On NewsCLIPpings in v1, the trained model's noul AUC was 0.529 and
its mean confidence 0.5002: the screen ranked items almost at
random and sat near 0.5 on nearly everything, while the choice
question carried the verdicts. Amendment 11 asked whether a better
wording, a fitted temperature, or a combination of wordings could
make the screen worth trusting. Six wordings per dataset were
frozen in writing before any screen ran; none was added or edited
after results. W0 is the control in all three packs: it asks
whether the dataset would assign the item a falsified, distorted,
miscaptioned, or out-of-context label rather than its original,
pristine, or true label, and states plainly that this is a
benchmark-label estimate, not an independent fact-check. W1 to W5
keep the same two answer options and change only the framing. In
short form (full texts live in NOULS_SECTION.md):

**MMFakeBench** (fake means textual distortion, visual distortion,
or mismatch):
- W1, direct probability: ask the probability plainly, is the text
  fabricated or altered, the image manipulated, or the pair
  mismatched. Tests whether a plain probability ask beats the
  benchmark-label framing.
- W2, truth-framed: drop the dataset framing and judge the item
  itself. Tests whether W0's benchmark wording helps or hurts.
- W3, decomposed checklist: three checks (text invented or
  altered, image manipulated, image and text not corresponding);
  fake if any fails. Tests whether decomposition helps a small
  model.
- W4, conservative: fake only if the distortion is clear and
  specific. Written to lower alpha, the false-alarm rate on real
  items.
- W5, pairing-first: does the text truthfully go with the image
  exactly as presented. Tests a pairing frame against a distortion
  frame.

**NewsCLIPpings** (fake means a repurposed, incorrect pairing):
- W1, direct probability: the probability that this caption was
  not originally published with this image.
- W2, original context: was this photograph originally taken for
  the event the caption describes.
- W3, entity check: compare the people, place, and event named in
  the caption against what the image shows; fake if they differ.
- W4, conservative: fake only if the image clearly belongs to a
  different event. Written to lower alpha.
- W5, truth-framed: does this caption truthfully describe this
  image as it was originally published. The shortest wording in
  the set, 29 words against W0's 49.

**VERITE** (fake means miscaptioned or out-of-context):
- W1, direct probability: the probability that the pair is not
  simply true.
- W2, decomposed, two failure modes: the caption says something
  false about the image, or a real image is used outside its
  original context; fake if either is present.
- W3, original context: was this image originally published with
  this caption, for this event.
- W4, conservative: fake only if the caption is clearly false
  about the image or the image clearly comes from a different
  event. Written to lower alpha.
- W5, claim-framed: treat the caption as a claim about the image;
  is the claim true of this image in its original context.

Two further design elements ride with the wordings. The B3 battery
takes the top three wordings by selection AUC, fits a temperature
to each, and averages their probabilities; it deploys unless the
best admissible single beats its gain by more than two points. And
the hybrid rule from the question-setup decision: a wording is
admissible only if its alpha is no worse than the W0 baseline and
its accuracy gain is at least +3 points, with gain read under the
registered definitions. Screens ran on the base checkpoint, all six
wordings in one call per item, option orders averaged in logit
space, raw logits captured so every later analysis could be done
without re-judging.

### 4.2 The three screens

**NewsCLIPpings (tune, n = 100).** The control is the best
instrument in the set: W0 AUC 0.5816, raw accuracy 0.51 at raw
alpha 0.94, and fitted accuracy 0.56 at fitted alpha 0.08 with no
wording change at all. Every variant's AUC is below the control's
(W1 0.4240, W2 0.3656, W3 0.3992, W4 0.3860, W5 0.4464), and
several sit below chance. The screen implementation, comparing
each variant's fitted read against the control's raw baseline,
recorded W5 as the deployment (fitted accuracy 0.54, fitted gain
+0.03 under that comparison).

**VERITE (tune, n = 100).** W3 (original context) is the only
variant with an AUC gain over the control: AUC 0.5677 against W0's
0.5252, fitted accuracy 0.62, fitted alpha 0.5556 against the
control's 0.7222. Its raw gain, read at T = 1 and threshold 0.5
under the registered definitions, is -0.15. W1 (direct probability)
is the worst variant here (raw delta -0.24), the reverse of its
MMFakeBench behaviour. The implementation deployed single W3.

**MMFakeBench (tune and calibration pooled, n = 210 items,
105 + 105; test closed).**
Here the control is the broken instrument: W0 AUC 0.4266, below
chance, raw accuracy 0.5810 at alpha 0.8254. Every variant beats
it. W1 (direct probability) is the best single: AUC 0.6735, fitted
accuracy 0.6857, fitted gain +0.1048, fitted alpha 0.6190. The
battery [1, 2, 4] reads AUC 0.6580, fitted accuracy 0.6762, fitted
gain +0.0952, alpha 0.4127, with member agreement 0.60; under the
two-point preference rule the battery deployed, with W1 recorded
as the best admissible single behind it. One caution recorded at
the time and kept here: this screen reused the same tune and
calibration items (105 + 105) that v1 used for selection and
calibration, a
contamination question the confirmation screen of section 5 was
built to answer.

### 4.3 Phase 2: a small training test

Each dataset's Phase-1 form was trained small (base checkpoint,
winner recipe, 245 steps) and read on tune. NewsCLIPpings: the
single W5 arm reaches choice accuracy 0.50 with noul AUC 0.4252;
the battery arm (members 0, 1, 5) reaches choice accuracy 0.50,
battery AUC 0.5392, accuracy 0.50 at alpha 0.28; the battery is
the Phase-2 winner. VERITE: the single W3 arm reaches choice
accuracy 0.42, fitted accuracy 0.60 at fitted alpha 0.5556; the
battery arm (members 0, 2, 3) reaches choice accuracy 0.31,
battery AUC 0.6115, accuracy 0.54 at alpha 0.3333; the single is
the Phase-2 winner. MMFakeBench (read on the 105 tune items): the
single W1 arm reaches choice accuracy 0.6571, macro-F1 0.6562,
noul AUC 0.8215, noul alpha 0.5313; the battery arm ([1, 2, 4])
reaches choice accuracy 0.6000, macro-F1 0.6103, noul AUC 0.7539,
alpha 0.3750. The single is the Phase-2 winner (train_S), and it
is the form Phase 3 then evaluated.

The MMFakeBench form lineage, stated once: the battery [1, 2, 4]
is the Phase-1 deployment, the one form that survives the
corrected rule on the tune screen (section 4.5); the Phase-2
training test was then won by the single W1 form, on the numbers
above; and Phase 3 evaluated the Phase-2 winner, the single. The
three sections' different answers are a sequence, not a
disagreement.

### 4.4 Phase 3: the reporting evaluations

One frozen-form evaluation per dataset, on items the selection
never used for fitting the form itself.

**NewsCLIPpings** (battery [0, 1, 5], the trained battery
checkpoint, probe n = 300): accuracy 0.55, alpha 0.3355, AUC
0.5698; gain over the baseline noul +0.0067, interval
[-0.0767, +0.0900]. A null. The threshold sweep shows why the
frozen point is fragile: the battery's probabilities are so
compressed that the whole threshold grid produces three outcomes,
calling everything fake below the frozen threshold, reading 0.5500
at it, and collapsing to near the pristine base rate one step up.

**VERITE** (single W3, T = 1.5458, frozen threshold 0.625,
held-out n = 200): accuracy 0.55 at the frozen threshold, alpha
0.6462, AUC 0.4764, below chance on held-out items. At threshold
0.5 its accuracy is 0.675, which is exactly the fake base rate
(135 of 200) at alpha 1.0: the form calls everything fake and is
right at the base rate. No threshold on the grid gives both
accuracy above the base rate and alpha below 0.5.

**MMFakeBench** Phase 3 is a closing experiment and is reported in
section 5, where it belongs: it is the one Phase 3 that did not
come back null.

### 4.5 The corrected-rule verdicts

The board review found that the screen implementation had applied
a fitted-versus-raw comparison where the registered rule (as
corrected by the Amendment 11 addendum) reads gain at T = 1 and
threshold 0.5 against the baseline, with an AUC-gain leg in front
of it. The repairs recomputed all eighteen screens from the
captured logits under the corrected rule, fitted-versus-fitted
frontier included. The verdicts:

- **NewsCLIPpings: W0 stands.** No variant and not the battery has
  an AUC gain over the control, so the admissible set is empty.
  The recorded W5 deployment is a protocol deviation (board
  finding F3), disclosed here and in the repairs file; the W5 and
  battery training runs and the Phase-3 battery evaluation stand
  as an exploratory arm under the implementation's rule. The
  reframe costs no positive claim, because that arm's Phase-3
  read was null.
- **VERITE: W0 stands.** W3 clears the AUC leg and the alpha leg
  under both readings, but its registered gain is -0.15, failing
  the +3-point winner leg. The fitted-versus-fitted frontier
  supports W3 (fitted gain +0.03, fitted alpha no worse), which is
  the reading the implementation used; the difference is the gain
  definition, and it is recorded rather than silently kept. Phase
  3 then showed the choice does not transfer either way.
- **MMFakeBench: the battery [1, 2, 4] stands.** Every variant
  clears the AUC leg with alpha no worse, but every single's
  registered gain is negative, so no single is admissible; the
  battery is admissible on its fitted form (+0.0952, alpha 0.4127)
  and the preference rule cannot displace it. It is the one
  deployment that survives the corrected rule, with one fragility
  noted: at threshold 0.5 instead of its fitted 0.475, the
  battery's accuracy is 0.4476, below the baseline's raw 0.5810.

### 4.6 The temperature lesson

The drill-down's most durable result is not about wording. Sixteen
of the eighteen fitted temperatures sit at the 12.0 grid cap. The
control's own fitted read on NewsCLIPpings gains +0.05 over its raw
baseline with no wording change at all: fitting moved the numbers
more than the words did. Split-half refits then show that most
fitted temperatures and thresholds do not hold across halves of
their own selection sets. The NewsCLIPpings battery's W0 member
swings from 0.0285 to the cap depending on which 50 items fit it,
and the full fit used 0.0580; a member temperature that swings
across the whole range is not a measured constant, it is a symptom
of fitting three temperatures on 100 items. VERITE's Phase-3
temperature is the stable exception (split halves 1.3654 and
1.7985 around the full fit 1.5458), and even there the apply-half
accuracy spreads from 0.48 to 0.64 at 50 items per half. Wording
selection on 100-item tune slices did not produce a held-out gain
on either dataset that ran a Phase 3 in this section.

---

## 5. Closing experiments

Three runs closed the study, each registered before it ran, each
scored on its registered or audited path. The MMFakeBench test set
stayed closed throughout.

### 5.1 MMFakeBench Phase 3 (validation only)

The Phase-2-winning form (single wording W1, trained from the base
checkpoint, full arm, `soft_ce`, vision frozen, 245 steps, 980
records) was frozen (W1, temperature 2.462, threshold 0.65) and
judged once on the confirmation partition: 300 items of the
MMFakeBench validation grouped split that were never used in any
screen, training, or calibration. The construction that makes
this true: the grouped split
(`mmfakebench_val_grouped_split_v1/rows.csv`) partitions the same
1,000-item validation set into a development partition (700
items) and a confirmation partition (300 items), group-aware and
item-disjoint by construction; all v1 training, selection, and
calibration, and all drill-down screens, sit inside the
development partition. Choice accuracy 0.5667,
macro-F1 0.5292. Per-class recalls: original 0.4333, textual
distortion 0.8667, visual distortion 0.4000, mismatch 0.4556.
Predictions spread across all four classes (75, 105, 33, 87): no
degenerate collapse, unlike the NewsCLIPpings and VERITE Phase-3
arms. The noul read at the frozen temperature and threshold: AUC
0.8730, accuracy 0.7967, alpha 0.2556, ECE 0.0713. The striking
part is the contrast: the base model's W0 noul on the same items
sits at AUC 0.4308. The fine-tune, not the wording alone, carries
the discrimination; the wording chose what the fine-tune would
teach.

### 5.2 G12: the confirmation screen

Amendment 12 re-ran the frozen six MMFakeBench wordings plus the
B3 construction on the same 300 untouched confirmation items, base
checkpoint, one-call capture. Purpose: confirm or refute the tune
screen on items that played no part in choosing anything. G12 was
originally scored with the same screen scorer as the tune screen,
whose admissibility is computed on the fitted view; the board
review required the corrected-rule recomputation as well, and it
was run from the stored capture logits (no re-judging) through
the repairs code path. Both readings are reported here, in the
same form section 4.5 uses for VERITE W3.

Under the fitted reading, W1 is again the best single: AUC 0.5744,
fitted delta +0.0833, fitted alpha 0.7556, the best admissible
single under that view, with W3 also fitted-admissible (+0.0700).
Under the corrected registered rule the verdict reverses. The AUC
leg passes for every variant (W1 0.5744, W2 0.5650, W3 0.5685,
W4 0.5594, W5 0.5657, all against the control's 0.4308), and the
raw alpha leg passes for every variant (W1 0.2111 against the
control's 0.8333). The gain leg, read at T = 1 and threshold 0.5,
fails for every variant: W1's raw delta is -0.1533, interval
[-0.2433, -0.0633] (raw accuracy 0.4133 against the baseline's
0.5667), and the other variants are further behind (W2 -0.1867,
W3 -0.2067, W4 -0.1267, W5 -0.2033). The admissible set under the
registered rule is empty, so on the confirmation items W0
stands, a stronger verdict than on tune, where the battery
stood and every single failed. What replicates across item sets is W1's ranking:
the AUC advantage (0.5744 against 0.4308) and the fitted-read
standing. What does not replicate is a registered gain: under the
rule this record applies everywhere else, the confirmation screen
returns no admissible wording, and W1's raw-gain failure is wider
than the VERITE W3 failure (-0.15) that section 4.5 records.

The tune screen's battery preference does NOT replicate. B3
recomputed on this set takes members [1, 3, 5], not [1, 2, 4], and
is not admissible even on the fitted view (delta -0.0167; at
threshold 0.5 its accuracy is 0.3533); the fitted screen's own
deployment rule returns single W1 here, and the corrected rule
returns the control. Member agreement on tune was 0.60,
and the battery's membership and standing both change across item
sets. The battery's instability is itself a finding, and it is
why the MMFakeBench battery deployment of section 4.5, which
stands on its tune record under the corrected rule, is reported
with its confirmation failure beside it rather than as a settled
deployment.

### 5.3 Arm W: Stage B with a frozen Wikipedia corpus

The Wikipedia arm replaces live web retrieval with a frozen
corpus: the English Wikipedia abstracts dump as captured on
2024-04-20 (the standalone dump has been discontinued upstream;
the Wayback capture of the canonical file is the newest obtainable
copy, SHA-256 9225a754...f4201, bit-identical to the archived
capture), indexed as a SQLite FTS5 table of 6,806,684 articles.
A coverage test on the 30 pilot items, using the items' frozen
query lists and an entity match rule, covered 29 of 30 (the miss
is a garbled caption whose only entity is an obscure organisation
with no matching article). Coverage is corpus reach, not verdict
value, and the corpus predates the study by about two and a half
years by construction.

Amendment 13 replicated Stage B with this arm: each item's frozen
queries searched the index, hits pooled in query order, deduped by
title, capped at five passages, formatted exactly as the live-web
evidence blocks. Coverage in this form was 700 of 700 carve items
and 300 of 300 probe items; that is coverage of retrieval, not of
relevance, against the live arm's 64.3 percent headline coverage.
Training mirrored Stage B (500 train items, both question forms,
base checkpoint, full arm, `soft_ce`, vision frozen, 245 steps,
1,000 records), and the loss fell much harder than the live-web
run: 1.0463 to 0.1859, against 0.8468 to 0.7105. The calibration
fit needed heavy softening (temperatures 5.02 and 5.02, at the fit
grid's ceiling; thresholds 0.5849 pair-only and 0.2981 evidence),
and the unmodified fitter crashed on this model's saturated
probabilities, so the fit used the identical algorithm with a
numerical clip guard, documented in the notes. Scoring went
through the audited verdict path with thresholds passed
explicitly, per-arm falsified accuracy reported from the start.

Results on the 300 probe items, fitted accounting: pair-only
headline 0.4933, including-uncertain 0.5233, 16 uncertain, decided
fraction 0.9467, falsified accuracy 0.9122 (135 of 148). Evidence
headline 0.4433, including-uncertain 0.5567, 63 uncertain, decided
fraction 0.7900, falsified accuracy 0.5541 (82 of 148). Paired
delta: -0.0500, interval [-0.1167, +0.0200]. At plain 0.5
thresholds the same predictions read pair-only 0.4867, evidence
0.5133, delta +0.0267, interval [-0.0500, +0.1067], falsified
accuracy 0.9189 and 0.5203. The two threshold views disagree in
sign and both intervals cross zero: there is no reliable headline
effect of Wikipedia evidence for the Wiki-trained model.

What is solid in Arm W is the mirror image of Stage B. This
model's pair-only arm does not show the pristine collapse:
falsified accuracy 0.9122 against the live-web Stage B model's
0.0, and a pair-only headline of 0.4933 against 0.2533, each under
its own registered fit. The evidence arm's including-uncertain
edge (0.5567 against 0.5233) is bought with far weaker falsified
detection (0.52 to 0.55 across the two views) and more abstention.
Stage B's artifact ran in one direction (commit to pristine,
abstain on falsified); Arm W's runs in the other (detect falsified
pair-only, lose it when evidence is added). Neither direction is
an accuracy gain. Together they say the abstention accounting is
not a reporting nicety in this study; it is where the effects
live.

### 5.4 Uplift session: Amendments 14 to 16

Three board-requested follow-on runs were registered before
running and completed in one GPU session on 2026-11-23. They
close the last analysis gaps left by the closing phase: the
VERITE arms on the full local set, the NewsCLIPpings scale
question, and the Stage B tune read. The session's result files
are in `v2_probe/uplift/`, and its running notes are in
`v2_probe/EXPERIMENT_NOTES.md`.

**VERITE full set (Amendment 14).** The held-out 200 subsets of
the new full-set predictions reproduce the registered four-arm
track exactly for every arm, in accuracy and per-class recalls,
so the full-set reads are on the registered instrument.

| Arm | Rows scored | Accuracy | Macro-F1 | Recall true | Recall miscaptioned | Recall OOC |
| --- | --- | --- | --- | --- | --- | --- |
| BASE | 1,001 | 0.3526 | 0.2865 | 0.4260 | 0.0089 | 0.6338 |
| TRANSFER | 1,001 | 0.3586 | 0.2901 | 0.8136 | 0.1568 | 0.0954 |
| ADAPTED | 1,001 | 0.4725 | 0.4635 | 0.6420 | 0.4467 | 0.3231 |
| EVIDENCE | 200 held-out only | 0.325 | 0.2497 | 0.3077 | 0.0000 | 0.6429 |

Two caveats are mandatory wherever this table is used. First,
ADAPTED's full-set read is inflated by construction: 801 of the
1,001 rows are its train and tune side, and its clean read stays
the held-out 0.330. Second, EVIDENCE has no full-set number:
frozen snapshots exist only for the 200 held-out items (coverage
200 of 1,001), no fresh retrieval was run, and nothing was mixed
across the two row sets. BASE and TRANSFER are zero-shot, so
their full-set numbers are clean descriptives; protocol
differences from published systems still apply, and the v1 H3
verdict is untouched by any of these reads.

The full-set BASE and TRANSFER reads differ slightly from the
v1 reads of the same checkpoints on the same rows (0.3526
against 0.3467; 0.3586 against 0.3506). The golds are identical
on all 1,001 ids, and the two judgings disagree on 21 of 1,001
BASE labels and 24 of 1,001 TRANSFER labels. Every disagreement
is a near-tie in the v1 probabilities: BASE top-two margin at
most 0.0304 (median 0.0099), TRANSFER at most 0.0883 (median
0.0235). The pattern is re-judging noise across sessions on
near-tie items, not a protocol difference, and each verdict in
this record rests on its own run's reads.

Provenance entry, the truncated checkpoint and its exact
reproduction. In preparation for this scoring, the pulled
VERITE ADAPTED tensor (`adapted_245/model.safetensors`) was
found truncated: 76,247,040 bytes on disk against a safetensors
header describing the full 201,161,350-parameter model, with
data end 804,645,400; the `adapted_490` pull was empty, and no
Hugging Face copy exists. The registered fallback was therefore
used: ADAPTED was retrained with the registered recipe
(`train_verite.py`, base checkpoint, full arm, `soft_ce`, vision
frozen, 245 steps, seed 0, 1,402 records). Its TRAIN DONE
receipt matches the original run's `verite.log` to full float
precision: loss 1.632461667060852 to 0.8938484191894531, tune
macro-F1 0.3111442548062266, tune accuracy 0.33, and per-class
recalls identical. Judged at the registered temperature, the
retrained checkpoint's held-out labels agree with the original
run's stored held-out predictions on 200 of 200 items, and its
held-out accuracy is the registered 0.330. Training here is
deterministic; the retrained checkpoint is the original model
for scoring purposes, and the incident changes no verdict.

**Stage B tune read (Amendment 16).** The Stage B checkpoint
was judged on the carve's 100 tune items through the audited
path at its registered thresholds (pair-only 0.5456, evidence
0.52). This is a read on the model's selection slice, not a
generalisation estimate.

| Arm | Headline | Including uncertain | Uncertain | Pristine headline | Falsified headline |
| --- | --- | --- | --- | --- | --- |
| P0 pair-only | 0.21 | 0.55 | 63 | 0.42 | 0.00 |
| P1A evidence | 0.50 | 0.50 | 0 | 1.00 | 0.00 |

The headline delta is +0.29, interval [0.20, 0.38], and it is
entirely the abstention asymmetry: the evidence arm labels all
100 tune items pristine (50 of 50 pristine correct, 0 of 50
falsified), while the pair-only arm abstains on 63 items and is
ahead once uncertain items are counted (0.55 against 0.50). The
tune slice shows the same abstention artifact as the probe, and
no reading of it supports an evidence gain.

**NewsCLIPpings scale probe (Amendment 15).** The probe trained
the pair-only NewsCLIPpings recipe at 10,040 train items (5,000
pristine, 5,040 falsified; 204 tune items held out), from the
base checkpoint with the v1 recipe (full arm, `soft_ce`, vision
tower frozen, learning rates 1e-5 and 1e-3, batch 8, seed 0),
4,900 steps on 20,080 records in the two question forms. The
training loss fell from 1.4420 to 0.6891, and the tune receipt
metric was macro-F1 0.5143. The read is on the same 300 probe
items, pair-only, through the audited verdict path, against
Stage A P0, the NewsCLIPpings winner trained at the 2,001-item
v1 scale.

| Read | Headline | Including uncertain | Uncertain | Pristine headline | Falsified headline |
| --- | --- | --- | --- | --- | --- |
| Scale probe, 10,040 items | 0.0467 | 0.5000 | 274 | 0.0132 | 0.0811 |
| Stage A P0, 2,001 items | 0.4300 | 0.5133 | 44 | 0.0000 | 0.8716 |

The paired headline delta is -0.3833, interval [-0.4433,
-0.3267]. Verdict: the NewsCLIPpings null is not a data-size
artifact, and it hardens at scale. Including uncertain, the
scale model is at chance (0.5000 against 0.5133 at the smaller
scale), and its headline collapses through abstention: the
choice answer and the binary screen disagree on 274 of 300
items. More data at this recipe bought disagreement, not
decisions.

---

## 6. Situations faced

Five incidents shaped this study's results or its record. Each is
stated plainly: what happened, how it was caught, what changed.

**Retrieval suspension.** The first EvidenceGate retrieval ran up
to about 23 concurrent query streams, tripped the search backend's
unusual-traffic suspension, and, with the fallback engine blocked
by the network egress proxy, received empty result lists in
silence for most items (481 of 600 probe pools empty). It was
caught by counting pool sizes in the snapshot files rather than
trusting the pipeline's success returns. What changed: retrieval
was re-run serially with a circuit breaker and per-pair disk
checkpointing after a first repair attempt lost 400 repaired pairs
that existed only in memory; the failed snapshots were kept as the
record of the failure, and every repaired record carries a
repaired flag and timestamp. A side test of reverse image search
failed for two independent structural reasons (the engine is
unreachable from this network, and the probe images are
archive-held with no public URL), so binding evidence in this
study comes from the text channel only.

**Driver-wedged pod.** The first replacement pod for the v2
judging phase accepted setup, but its GPU was wedged at the driver
level: the device tool saw the card while the framework's CUDA
initialisation failed with error 999, and no in-pod fix exists for
that state. An earlier pod in the same phase was deployed but
never reachable over SSH and was terminated unused at $1.20 of
idle burn. What changed: the wedged pod was terminated (about
$0.14) and replaced, and every later deployment ran a health gate,
device listing plus an actual CUDA tensor operation, before any
setup work. The v1 run had its own infrastructure episodes of the
same family: a parallel evaluation engine whose first attempt
deadlocked when forked workers inherited CUDA state (fixed by
moving all workers to a spawn start method, then proven equivalent
to the serial engine on 120 shared items with zero label
mismatches and zero probability difference before it was trusted;
the 120 items were rows the serial pass had already scored, the
head of the stream in stream order, not a random sample),
and a training-data subset bug that wrote image paths valid only
from another directory, caught by a 7-million-line skip stream
before any receipt was written.

**Scorer defect.** The Stage B scorer's cross-stage deltas were
computed by rescoring Stage A predictions at Stage B's fitted
thresholds, through a module-level threshold dict its own main
routine had overwritten. The stored +0.4367 was an artifact of
that path. It was caught by the board review's insistence that the
file contradicted itself, and proven by an audit that recomputed
every figure from the prediction files and reproduced both the
correct fields and, by repeating the defective path, the wrong
ones. What changed: the corrected deltas replaced the stored ones
in every downstream document, the canonical artifacts were frozen
with hashes, and the closing experiments were scored only through
the audited verdict path with thresholds passed explicitly.

**Abstention accounting.** The Stage B headline (+0.2467) and, in
mirror image, the Arm W evidence read both turned out to be
movements in the decided fraction rather than in accuracy. The
trap is structural: an arbitration that counts disagreement as
uncertain, scored by a headline that counts uncertain as wrong,
rewards any change that makes a model commit, including committing
to one class. It was caught by the board's F1 finding and made
quantitative by the audit's fixed-coverage rescoring, which showed
the Stage B arms within 0.014 of each other at every coverage
level. What changed: accuracy including uncertain and decided
fraction became co-primary in every Stage B and Arm W table, and
per-arm falsified accuracy is reported from the start in the
closing runs, so the same trap cannot hide in a new headline.

**Selection-rule deviation.** The drill-down screen implemented a
fitted-versus-raw comparison where the registered rule, as
corrected by its own addendum, reads gains at T = 1 and threshold
0.5. The deviation changed one deployment outright (NewsCLIPpings
W5, where the registered outcome was "W0 stands") and one
deployment's basis (VERITE W3). It was caught by the board review
comparing the implementation against the registration text. What
changed: all eighteen screens were recomputed from the captured
logits under the corrected rule, the deviation is disclosed in the
repairs file and in section 4.5 of this record, the affected runs
are reframed as an exploratory arm, and no positive claim rests on
them. The habit this produced generalises: a selection rule is
part of the registration, and an implementation that quietly
substitutes a nearby rule has changed the experiment.

Two smaller catches belong in the same ledger. In v1, the VERITE
transfer evaluation first scored the base checkpoint twice over,
once through a pack registry pointer and once through an
evaluation helper that silently reused a populated output
directory regardless of checkpoint; it was caught by a differ
check (543 of 1,001 predictions differ once the winner is actually
scored) and H3 was held open until the verified re-run. And the
v1 calibration verdict survived its own transfer failure only
because the held-out check was run at all: the registered
measurement stands, the qualification stands beside it, and the
shipped product uses T = 1.0.

---

## 7. What the whole record supports

**Claims that survive strict accounting.**

1. Small-data fine-tuning works where falsity is stylistic. On
   MMFakeBench's official test protocol the winner reaches
   macro-F1 0.6020 against a 0.2037 baseline (delta +0.3983,
   interval [0.3853, 0.4108], test scored once), second overall
   and first among trained systems on that protocol, from 490
   training examples. H1 and H4 stand.
2. The same recipe does not transfer to per-item factual pairing.
   H2 and H3 are clean negatives: NewsCLIPpings 0.5104 against a
   0.5141 baseline, VERITE transfer 0.3506 against 0.3467, and the
   v2 VERITE adapted arm adds only +0.010 over transfer with its
   interval across zero. The Amendment 15 scale probe hardens
   the NewsCLIPpings side of this claim: at 10,040 train items
   the pair-only headline falls to 0.0467 against Stage A P0's
   0.4300 (paired delta -0.3833, interval [-0.4433, -0.3267]),
   with accuracy including uncertain at chance (0.5000). The
   null is not a data-size artifact. Adaptation gains in this
   study are dataset-conditional.
3. Calibration fitted on one distribution can harm another, and a
   matched fit repairs it. The calib-fitted T = 8.4214 degrades
   held-out ECE from 0.1056 to 0.3955; a split-half matched fit
   (T = 1.65) improves held-out ECE from 0.0994 to 0.021. H5 stands
   as registered, with the CAL-1 qualification as part of the
   claim, and the prescriptive form is: fit on the deployment
   distribution, or ship T = 1.0.
4. Evidence at the frozen model gives, at most, a small gain that
   this study could not confirm. Stage A: +0.0200 with its interval
   across zero under both accountings, ahead at fixed coverage,
   and lower in the strata where retrieval returned material, a
   descriptive gradient that may reflect item difficulty rather
   than an evidence effect (section 3.5).
5. One wording result replicates in ranking, and its trained form
   replicates outright. The direct-probability noul (MMFakeBench
   W1) is the best single on the tune screen, and on untouched
   confirmation items its AUC advantage replicates (0.5744 against
   the control's 0.4308) and the fitted read replicates (+0.0833);
   the registered raw-gain leg fails there (-0.1533), as it did
   for VERITE W3, so under the corrected rule no single wording is
   admissible on either set. Separately, a model trained on that
   single wording posts a noul AUC of 0.8730 on untouched
   validation items where the base model's screen sits at 0.4308.
   The wording's ranking effect is real on this dataset; it is
   the fine-tune that makes it large.
6. Fitted operating points are the fragile part of a small screen.
   Sixteen of eighteen fitted temperatures hit the grid cap,
   split-half refits swing across the full range, and a frozen
   threshold can sit one grid step wide. Any future screen in this
   line of work needs its confirmation run designed in from the
   start, as G12 was here.
7. Live retrieval is not a reproducible instrument at a one-day
   lag (mean Jaccard 0.2161 on the pilot re-retrieval audit).
   Frozen, hashed snapshots are the experiment; that methodological
   claim is supported directly by measurement.

**Claims that died.**

1. The Stage B evidence headline. +0.2467 under headline
   accounting is an abstention collapse; including-uncertain
   accuracy is flat and falsified detection under the registered
   accounting is zero. Evidence training, as run here, did not
   make the model more accurate.
2. The cross-stage improvement story. The stored +0.4367 was a
   scorer defect; the corrected +0.0500 crosses zero, and the
   pair-only cross-stage comparison reverses sign.
3. The drill-down deployments on NewsCLIPpings and VERITE. Under
   the corrected registered rule, W0 stands on both; the VERITE
   winner does not transfer (Phase 3 AUC 0.4764) and the
   NewsCLIPpings exploratory arm is null (+0.0067, interval across
   zero).
4. The MMFakeBench battery as a settled deployment. It stands on
   its tune record under the corrected rule, and its confirmation
   failed: not admissible on untouched items, membership changed.
5. Wikipedia evidence as a headline improvement. Both threshold
   views cross zero with opposite signs. Arm W's value is
   diagnostic (the mirror abstention artifact, and a pair-only arm
   free of the pristine collapse), not a gain.
6. The EvidenceGate trigger as a routing device, at its
   registered threshold: it fired on every pilot item. Per-item
   routing on this trigger remains untested as a selective device.
7. The expectation that in-benchmark adaptation would lift VERITE
   accuracy (the registered prediction of the low-to-mid 0.40s
   missed at 0.330), and with it any claim that the v1 recipe plus
   evidence closes the VERITE gap. The published multiclass best
   (54.9) remains far above every arm run here.

**Open items, stated honestly.**

- The full-split NewsCLIPpings run (Amendment 17, 70,635
  train items as built) was authorised and fully prepared on
  2026-11-23, and is registered with its verdict rule in
  advance. It has not started: its funding gate (a balance
  covering the priced range of about $20 to $40 all-in) is not
  met, and no number in this record depends on it.
- Board item G10 is resolved (v2_probe/G10_RESOLUTION.md). Arms
  P1A and P2A are numerically identical in both Stage A and
  Stage B because the inputs were identical: P1A judged the
  fact-check-excluded evidence block and P2A the
  fact-check-included block, but the assembled evidence for the
  300 probe items contains zero fact-check-domain passages in
  every one of the 193 non-empty sets, so no fact-check material
  ever survived retrieval into the probe evidence. The wiring
  was correct in every judge script; deterministic judging of
  the same input returned the same output. The honest
  consequence is that the fact-check-inclusion question is
  untested by this probe, not answered negatively, and P2A is
  reported as identical to P1A wherever it appears.
- The identity of the library's `rlcd` objective against the
  published methods that share the name is unverified; the
  objective comparison is claimed only for the library objective
  as implemented.
- The LoRA rank-32 collapse mechanism is unverified.
- One competitor figure used in section 2.4 (0.5866) carries an
  unverified split; its ranking position is conditional.

---

## 8. Costs and the artifact map

### 8.1 Costs

**V1 main run.** One secure RTX 4090 pod, about 7.6 hours at
$0.90 per hour all-in (compute $0.89 plus container storage
$0.007). Total pod spend about $6.83: start balance $9.7725, a
mid-run credit of about $10.05 (bracketed estimate from balance
reads), final balance $12.9967. Metered training time across all
29 trainings: $2.14. Pre-run sunk costs: $0.17 rehearsal, $0.72
pre-grid burn. Hosted writing-model spend for the run: $0.

**V2 probe.** Retrieval and repair were compute-free apart from
the triage calls (repair $0.35, VERITE resume segment $0.10,
assembly $0.05). Pod costs across the probe: the first probe pod
burned about $3.05 across its sessions before termination at a
$9.94 balance; one replacement pod was terminated unreachable at
$1.20 of idle burn; one driver-wedged pod cost about $0.14. The
closing phase (pilot judging through Arm W) ran on one secure RTX
4090 pod for $3.3391 against a $5 phase hard stop, ending at a
final RunPod balance of $5.3483 from a pre-phase baseline of
$8.6874, pod terminated with spend rate verified at $0 per hour.

**Uplift session (Amendments 14 to 16).** One secure RTX 4090
pod at $0.897 per hour, deployed against a starting balance of
$5.3188. Session spend was $2.0483 (about 2.3 pod-hours),
ending at a final RunPod balance of $3.2705. All outputs were
pulled to the VM and both pulled checkpoint tensors verified
complete against their safetensors headers before the pod was
terminated; the spend rate after termination was confirmed at
$0 per hour. No top-up was needed.

**Ledger note (final review, 2026-11-23).** The closing balance
above, $3.2705, is the uplift session's own final read. A live
read taken during the final review, with the spend rate at $0
per hour and no pod running, returned $3.2084: $0.0621 settled
after termination. Two further small amounts are identified by
the balance chain but not itemised above: a $0.0295 drop
between the probe phase close ($5.3483) and the uplift deploy
($5.3188), and about $0.08 of high rounding in the early-pod
itemisation in the V2 paragraph, whose approximate burns sum
above the true balance drop for that span and cancel against
the balance reads. Total unitemised drift is about $0.09
against $19.83 funded in total; the balance chain closes from
the reads, and no result or claim is affected.

### 8.2 Artifact map

All paths are relative to `~/workspace/misinfo_run/` unless a repo
path is named.

**V1.** Run log and deviations record: `mainrun_log.md`. Pulled
artifact tree (134 files, count-verified before pod termination):
`mainrun_artifacts/`, including `data/reports/final_results_bundle.json`
(grid receipts, winner, test-once, calibration section with all
three measurements and both temperature gates, verdicts,
supplementary table, cost and operations ledger),
`data/reports/money_ledger_final.json`, both stream accountings
and skip ledgers, the preserved 709-row serial partial (never
mixed with the parallel pass), and the executed notebook. Baseline
detail computations: `BASELINE_DETAILS_2026-11-23.md`. Competitive
landscape and its open verification list: repo
`finals/results/COMPETITIVE_LANDSCAPE_2026-11-22.md` with the four
scout reports beside it. Published: model repositories
`RafiulHaiderbro/laya-vision-fullft-mmfakebench` and
`RafiulHaiderbro/laya-vision-fullft-newsclippings`, and the demo
Space `RafiulHaiderbro/laya-misinfo-demo`, both packs serving
T = 1.0.

**V2 probe.** Design of record: `v2_probe/DESIGN.md` (base
registration plus Amendments 1 to 17; Amendment 17 is
registered and prepared, not run) and
`v2_probe/EVIDENCEGATE_DESIGN.md`. Full probe report:
`v2_probe/REPORT.md`. Closing-phase notes:
`v2_probe/EXPERIMENT_NOTES.md`. Canonical artifacts and hashes
(the n = 300 generation; the n = 298 generation is superseded):
`v2_probe/CANONICAL_ARTIFACTS.md`, with `stagea_results.json`,
`stageb_results.json`, `preds_stageA_300.jsonl`,
`preds_stageB_300.jsonl`, `stageb_calib_fit.json`. Scorer audit
and rescoring: `v2_probe/SCORER_AUDIT.md` and
`v2_probe/audit_scorer.py`. Noul AUC read: `v2_probe/noul_report.json`.
VERITE track: `v2_probe/verite_sidearm_results.json` (accuracy
and per-class recalls) and `v2_probe/verite_out/`; the macro-F1
column of section 3.8 is computed from the prediction files
there (`preds_*.jsonl`). Pilot: `v2_probe/pilot_results.json`.
Analysis completions from stored predictions (per-class Stage A
and B tables, VERITE confusion matrices, MMFakeBench error
analysis, split provenance in one place):
`v2_probe/ANALYSIS_GAPS.md` and `v2_probe/analysis_completions.py`;
its section 4b carries the Phase 3 noul provenance note for the
stored values cited in section 5.1.

**Uplift session.** Results of record for section 5.4:
`v2_probe/uplift/verite_fullset_results.json` (Amendment 14,
including the ADAPTED reproduction check),
`v2_probe/uplift/scale_probe_results.json` (Amendment 15), and
`v2_probe/uplift/stageb_tune_read.json` (Amendment 16). Session
notes, including the truncated-checkpoint incident and the
phase close-out with balances: `v2_probe/EXPERIMENT_NOTES.md`
(entries of 2026-11-23 from 15:29 ET). The near-tie label
differences behind the full-set reconciliation (21 BASE and 24
TRANSFER of 1,001) were computed in the defense pass and are
recorded in `PAPER_DEFENSE_AUDIT.md`, section 3 (item P5).
Amendment 17 preparation: `v2_probe/fullsplit_run/` (item
build, price, and run plan).

**Drill-down.** Wordings, design rationale, and full screen
tables: `v2_probe/NOULS_SECTION.md`. Corrected-rule repairs,
split-half refits, and threshold sweeps:
`v2_probe/DRILLDOWN_REPAIRS.md` and
`v2_probe/drilldown_repairs.py`. Screen artifacts:
`v2_probe/runs/noul_drilldown/{ncp,verite,mmf}/screen_result.json`,
Phase 2 in `p2_results.json`, Phase 3 in the per-dataset
`phase3_noul_eval.json` files. Closing runs: MMF Phase 3 in
`v2_probe/runs/noul_drilldown/mmf/` (`frozen_phase3.json`,
`preds_val_S.jsonl`, `phase3_noul_eval.json`); G12 in
`g12_screen_result.json` and `capture_val_base_G12.jsonl` in the
same directory. Grouped split of record:
`data/processed/protocol/mmfakebench_val_grouped_split_v1/rows.csv`
(development 700, confirmation 300).

**Wikipedia arm.** Corpus source record: `wiki_arm/SOURCE.md`
(capture, hashes, index build). Coverage test:
`wiki_arm/COVERAGE.md` and `wiki_arm/coverage_detail.json`. Arm W
run artifacts: `v2_probe/preds_wiki_300.jsonl`,
`v2_probe/wiki_results.json`, `v2_probe/wiki_calib_fit.json`,
training receipt at `v2_probe/runs/wiki_stageb_245/result.json`,
checkpoint at `v2_probe/pulled/wiki_stageb_245_model.safetensors`.

**Review trail.** Board review of record:
`v2_probe/BOARD_V1_FINAL_REVIEW.md` (18 findings, 14 gap items).
Fix plan and statuses: `v2_probe/FIX_PLAN.md`. This record:
`LAYA_FINAL_RECORD.md`.

---

*End of record. Written 2026-11-23, after the close-out of all
registered and owner-added experiments, including the uplift
session of Amendments 14 to 16. The full-split NewsCLIPpings
run (Amendment 17) is authorised, registered, and prepared,
and remains unrun at its funding gate; the MMFakeBench test
split remains closed, scored exactly once.*

---

## Errata, 2026-11-29 (internal review, swarm/consult/REVIEW_FINDINGS_2026-11-29.md)

Appended; the text above is not edited.

1. CAL-1 held-out raw ECE. Sections 2.3 and 7 (claim 3) carry
   0.1056. The stored winner validation file gives 0.1060 under
   both of the study's equal-width binnings and in the run's own
   metrics file (math audit 1, Flag 3; exp_b_computation_order_out.json;
   fix ledger 5.4, where the audited scorer re-issues 0.1060).
   0.1060 is the value to claim from stored files. The CAL-1
   verdict does not move: tempered ECE 0.3955 is stable under every
   binning tried.
2. Winner tune read. The section 2.1 tune macro-F1 0.7389 (78 of
   105) is a receipt from runs/full_soft_ce_735/result.json with no
   per-item file behind it. The paired-branch pass over the same
   105 tune items reads 0.6261 (67 of 105) for the same checkpoint
   (MMFB_RESIMULATION_2026-11-29.md, tune note). The gap is 11
   items (10.5 accuracy points), against a re-judging floor of 2.1
   to 2.4 points (about 2 to 3 items at n = 105). Winner selection is cited as receipt-only
   until the training run's per-item tune predictions are pulled.
3. MMFakeBench test, abstention accounting. The section 2.2 read
   scores the choice label on every item, no arbitration. Under the
   study's own verdict rule at 0.5 (math_audits/mmfb_resim_out.json)
   the same closed read decides 6,373 of 9,999 items (winner)
   against 8,387 (baseline), lost-correct 2,059 (winner), headline
   0.4070 under convention 2. This is a re-scoring of the single
   closed read, not a test read. It is to be printed beside 0.6020
   wherever the abstention-accounting standard is claimed.
