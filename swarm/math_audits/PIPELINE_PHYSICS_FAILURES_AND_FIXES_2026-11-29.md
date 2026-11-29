# The physics of the pipeline: failures and fixes, 2026-11-29

Owner order 2026-11-29 17:36 ET, with the citations layer added
17:37 ET. Desk work, $0, stored files only. Every failure below is
grounded in a math check already on file today: the three math
audits, the deep math review board with its supplement, the
tempered rescoring, the model teardown, the autopsy, the knob
inventory, the re-simulation, the deep check, the mistakes log,
and the 17:30 swarm pass. Nothing is invented; where a number
lives only in a capture, the entry says so.

## How to read this map

The pipeline is traced as nine stages, in the order data moves:
staging and bundle assembly; environment and versions; training;
judging and probability production; scoring and accounting;
fitting of temperatures and thresholds; gates and decision rules;
capture and provenance; recording and reporting.

A failure means: at that stage, the movement, checking, or
manipulation of data breaks, or silently changes the quantity the
data was supposed to carry. Each entry gives the mechanism in
plain mathematical terms (what transformation the data underwent,
and what it should have undergone), the concrete instance from
today with its finding id or file, and the blast radius (which
verdicts or numbers it touched).

Fixes are given by type where the type genuinely applies:
(a) fix in code, the exact change; (b) fix in convention or
registration, the rule that prevents recurrence; (c) fix in
capture or provenance, what must be stored so the failure is
detectable; (d) fix by removal or redesign, where the component
itself is the problem. Each fix carries a state: APPLIED (with
the date and artifact), REGISTERED not yet run, PROPOSED by the
board not adopted, or OPEN needing the owner's decision.

Citations sit inline at the failures whose mechanism a paper
actually establishes, and are collected in the references section
at the end. Corpus check, done first: none of the canonical works
named in the owner's addition is itself among the study's 152
extractions. The corpus holds RLCD, the one true pairwise
training paper, and the LAYA-Vision extraction, which records
the strictly proper scoring rule inside the model's own rlcd
objective. Canonical references are marked as such, details not
re-verified in this pass. A failure with no honest citation
carries none.

## Failure count by stage

| Stage | Failures |
| --- | --- |
| 1. Staging and bundle assembly | 9 |
| 2. Environment and versions | 4 |
| 3. Training | 4 |
| 4. Judging and probability production | 4 |
| 5. Scoring and accounting | 9 |
| 6. Fitting of temperatures and thresholds | 7 |
| 7. Gates and decision rules | 9 |
| 8. Capture and provenance | 7 |
| 9. Recording and reporting | 4 |
| **Total** | **57** |

---

## Stage 1. Staging and bundle assembly

### 1.1 Run 2's tune files never entered the bundle

Mechanism: a bundle is a function of a manifest; the manifest was
built from Run 1's and Run 3's input lists, so the two files only
Run 2 needs were outside the function's domain and their absence
was silent. Instance: scale_tune_items.jsonl and
scale_tune_records.jsonl existed nowhere in the pod; Run 2 never
ran (mistakes log, 2026-11-29; finding a7f5e613). Blast radius:
the sufficiency race has no read at all; the N5 question stays
untested on GPU.
Fixes: (b) APPLIED as a rule in the mistakes log: every future
manifest is checked against every registered run's setup inputs,
not only the first run's, and the check is read back before the
bundle is called complete. (c) APPLIED: the repair pack was built
and verified on this VM (204 items, 104 falsified and 100
pristine; 408 records covering every item; referenced images
match the pod set 169 of 169; run2_items.tar.gz, 30,925 bytes;
commit 333749d). Delivery into a live pod is still owed.

### 1.2 A load-bearing fit file existed only as prose

Mechanism: audit_scorer.py reads stageb_calib_fit.json at import;
the artifact existed only as values inside that file's own
docstring, so the data the scorer needed had no file form.
Instance: the file was in no bundle folder, checkpoint folder, or
repository; it was recreated from the docstring values
{"pair_only": 0.5456, "evidence": 0.52} (mistakes log, 2026-11-27;
finding 036afc91, low). Blast radius: the hub Run 1 import was
blocked until recreation; THR_B's provenance is a docstring, not
the fit's own output, which matters again at failure 6.1.
Fixes: (c) APPLIED: the recreated file carries a fitted
provenance header and is packed into the hub bundle; the recreate
step is written into the bundle manifest. (b) the standing rule
the incident bought: a fitted artifact is stored beside its code
at fit time, never reconstructed from prose.

### 1.3 The calibration file sat in the wrong folder at the hub gate

Mechanism: the scorer resolves the fit file relative to its own
code folder; the bundle copy sat in the work folder, so the
import-time read missed. Instance: hub Run 1 gate failed its
scorer import check, 2026-11-29 (mistakes log). Blast radius: one
gate cycle; no numbers.
Fixes: (a) APPLIED: the file was copied beside the scorer, and
the gate now tests the import directly, so this class of miss is
caught before any judging.

### 1.4 The checkpoint was never assembled in the pod

Mechanism: a checkpoint split into nine parts is not a checkpoint
until the join runs; eight parts had downloaded when the start
order arrived, and assembly was a separate manual step nobody had
run. Instance: the gate's integrity check found no
model.safetensors; part-ai was missing (mistakes log, 2026-11-29).
Blast radius: one gate cycle; no numbers.
Fixes: (a) APPLIED: part-ai downloaded, parts joined, and the
assembly verified before the gate (size 804,696,880 bytes, sha256
prefix 7f2566dcff5d02f0, 416 tensors). (b) the lint and gate kit
now checks checkpoint integrity as a named gate line.

### 1.5 The destination map carried this VM's absolute paths

Mechanism: dest_map.json was built with destinations rooted at
/home/hatch, this VM's home; the pod's filesystem has no such
root with write access, so extraction died on its first member.
Instance: mistakes log, 2026-11-29. Blast radius: the first pod
extraction attempt; no numbers.
Fixes: (a) APPLIED: extractor v2 re-roots every destination under
the pod inputs folder by its probe_images or scale_tune_images
marker before writing.

### 1.6 The destination map was flattened to basenames

Mechanism: rebuilding destinations by file name alone is a
many-to-one map: distinct folders collapse onto one name, so
files overwrite and items point at the wrong image. Instance: the
first Colab extraction pass left 265 flat files, hit 33 name
collisions, and put only 16 of 300 probe items at their correct
image_path (mistakes log, 2026-11-27). Blast radius: the inputs
gate could not pass until the map was rebuilt.
Fixes: (a) APPLIED: the map was rebuilt preserving the relative
path from the folder name onward (297 distinct probe
destinations, 169 distinct scale destinations); the re-extraction
verified probe 300 of 300 and scale tune 204 of 204 at their
image_path, none missing.

### 1.7 Checkpoint processor folders shipped in the old save format

Mechanism: the bundled processor folders carry the old library's
format in three places: no preprocessor_config.json at all,
tokenizer_config.json storing extra_special_tokens as a list
where the current library expects a dictionary, and
processor_config.json nesting the image_processor block. A loader
reading the new format fails on files whose values are all
correct. Instance: Run 1 stopped at the stage 2 smoke test in the
pod (mistakes log, processor entry, closed 2026-11-29; research
brain lesson 69929527). Blast radius: the whole pod environment
saga; no judged numbers were produced under the broken format.
Fixes: (a) APPLIED, then superseded in the right direction: a
format-only repair (values never changed, originals kept as
.orig, token level identity proven, ids 49190, 49279, 49189) made
the folders load under the older library; the final aligned stack
(torch 2.14.1+cu130, transformers 5.19.0) loads the folders
pristine, no repairs in place, and that is the state the day
ended in. (b) the lesson filed the same day: verify a checkpoint
folder against the loading library's expected layout before the
session, not inside it.

### 1.8 The archive stream moved data slower than the session

Mechanism: the VisualNews origin.tar is consumed as one
sequential stream of about 98 GB; at the pod route's roughly
4.7 MB per second, one pass outlasts the pod, and the wanted
images sit spread across the whole archive, so a slow stream
starves the run at its start. Instance: after an hour the pod
held 15 of 466 wanted images (mistakes log, 2026-11-29). Blast
radius: time only; the failure was routed around, not absorbed.
Fixes: (d) APPLIED: the stream was bypassed for data that already
existed in extracted form. The Colab session's verified
extraction was pulled from Drive, packed as exactly the 466
destination files (pod_images.tar.gz, 15,807,338 bytes), and
verified in place in the pod (probe 297 files, scale tune 169
files, zero missing); the tar extractor was then killed.

### 1.9 The upload route refused the checkpoint as one file

Mechanism: the storage route's per-file limit sits well under
805 MB; the whole 804,696,880 byte checkpoint file failed with
HTTP 413. Instance: mistakes log, 2026-11-29. Blast radius: none
on numbers; the transfer design changed.
Fixes: (a) APPLIED: the file travelled as the same nine parts
used for Drive staging, was reassembled in the pod, and was
verified against its known fingerprint before any run could use
it. The measured practical limit, at most about 90 MB per file,
is now recorded for future transfers.

---

## Stage 2. Environment and versions

### 2.1 The study stack was verified as a floating pair, not a pinned pair

Mechanism: transformers 5.19.0 imports a torch path
(torch.accelerator) that torch 2.5.1 does not provide. The
machine-side verification let torch float to a newer version, so
the pair passed here and failed in the pod: a check of A with B
unpinned verifies a different system than the one that runs.
Instance: mistakes log, processor entry, third layer; research
brain lesson 9ba55a8f, which names the miss as its own. Blast
radius: one full pod cycle.
Fixes: (b) APPLIED as a filed lesson: an environment is verified
as a pair with every version pinned at the target's value.
(c) APPLIED: the working combinations are recorded in the same
lesson, and the final aligned stack is logged as a decision line
in the pod runlog (env_study_stack).

### 2.2 Two library versions each reject one call shape the code uses

Mechanism: the laya code was written against the 5.x line. Under
transformers 4.51.1, model construction passes dtype where that
version accepts only torch_dtype; under 4.57.6, construction
passes but Idefics3Model.get_image_features rejects
return_dict=True, a call shape that exists only in the 5.x line.
Each version fails at a different layer, and each layer is only
visible after the previous one is fixed. Instance: mistakes log,
processor entry; the dev copy line is vlm.py line 581. Blast
radius: four environment layers consumed most of the pod day
before any judging; patching study code in the pod was considered
and rejected, correctly, because a patched library path would
make every later read a read of different code.
Fixes: (d) APPLIED: align the runtime to the code, not the code
to the runtime. The pod ended on the study's recorded stack
(torch 2.14.1+cu130, transformers 5.19.0, with the matching
torchvision 0.29.1 and torchaudio 2.11.0), processor folders
pristine. (b) the alignment order is filed as lesson c27ca327:
reproduce locally under exact versions, check the official
family layout before inventing values, align the runtime before
touching files, touch files last and only in format.

### 2.3 The pod home filled during the base copy

Mechanism: the home volume is 5.0 GB; copying the base checkpoint
into it during Run 3 staging took it to 100 percent full, and a
full home stops every write the run needs. Instance: pod session
2026-11-29, recorded in the Run 3 capture. Blast radius: Run 3
paused mid-staging; nothing was lost.
Fixes: (a) APPLIED: the pip cache was purged (1,084.6 MB) and 17
verified-redundant download artifacts (1.6 GB) were moved to the
overlay's /tmp; nothing was deleted. (b) the disk gate is now a
named pre-install check (site-packages overlay and home headroom
printed before installs).

### 2.4 The package install used a hash written from memory

Mechanism: the first install of the pinned laya package used a
wrong 40-character commit hash and failed (git exit 128). The pin
existed in the notebook; the install command was written from
memory instead of from it. Instance: mistakes log, 2026-11-29.
Blast radius: one failed install; nothing scored.
Fixes: (a) APPLIED: the retry used the notebook's pin (9e1e2419);
import laya and load_vlm were verified in the pod before any run
step used them. (b) identifiers are copied from the artifact that
carries them, never recalled; the same rule caught a 65-character
corruption of the base checkpoint's sha256 in task text the same
day, corrected by hashing the staged file directly.

---

## Stage 3. Training

### 3.1 The loss never asks the scores to order the items

Mechanism: soft_ce is a plain mean of per-item cross-entropies.
Each item's term is a function of that item's logits and target
alone, so the gradient of the loss with respect to any difference
between two items' scores is zero: the loss cannot distinguish a
model that orders a pair correctly from one that orders it
backwards, except through each item's separate fit. A
near-constant score is a strong local solution (balanced NLL
floor ln 2 = 0.6931). Cross-entropy is strictly proper, so this is
not a wrong objective; properness is a per-forecast property, and
it constrains each item's distribution, not the ordering across
items (Gneiting and Raftery 2007, canonical reference). AUC, the
quantity the autopsy measures, is a pairwise statistic: the
probability that a randomly drawn positive outranks a randomly
drawn negative (Hanley and McNeil 1982, canonical reference). A
per-item loss and a pairwise statistic measure different things,
and the study trained one while reporting the other. Instance:
LAYA_VISION_MATH_AND_RANKING_STAGE_2026-11-29.md sections 1.4
and 1.6; the autopsy, WHY_MMF_WON_2026-11-29.md section 7;
finding 112689b9 (high). The corpus's one pairwise training
paper, RLCD (extraction rlcd.md), is also the corpus's evidence
that pair construction by construction is available natively on
this dataset. Blast radius: the study's central scientific
result. NewsCLIPpings macro one-vs-rest AUC sits at 0.4723 to
0.5437 in every read at every scale (10,040 items of
classification training, AUC still 0.5164); VERITE's ordering is
at or under chance in all four arms; every downstream stage in
this map inherits a score distribution with almost no ranking in
it, and the decision layer can only redistribute that absence.
Fixes: (a) and (b) REGISTERED, not yet run: the ranking fix
(swarm_tests/ranking-fix/RANKING_FIX_REGISTRATION.md, commit
ba15ff3; research brain avenue 378c4f51) trains a pairwise
logistic loss, softplus of the negative score difference over
cross-class pairs, on the contrast s(i) = z_falsified minus
z_pristine from the choice head's own logits, with no
classification term, against a soft_ce control matched item for
item and step for step. The pairwise form is the Bradley and
Terry (1952) paired-comparison model trained as RankNet trains
it (Burges et al. 2005), both canonical references: at a tied
pair its gradient on the score difference is the largest it ever
takes, exactly where soft_ce is blind. Pass conditions are fixed
in advance (AUC at or over the registered 0.70 line, both paired
intervals excluding their nulls), and the kill condition routes
to the frozen vision tower. (d) the insertion stage design
(teardown Part 3) adds zero parameters as registered: the ranking
is trained into the existing stack through the loss, one
subtraction per item at inference, pairs only in training.

### 3.2 The W1 retrain ran on a base its own PRD bans

Mechanism: the retrain's step 0 requires the recorded base and
bans substitutes, naming the public thaitea/laya-vision repo as
an example. The retrain ran from that repo at revision f2fe3c1
under the owner's written acceptance. An owner override can
authorize the substitution; it cannot make the substituted
weights identical to the recorded ones, and no stored file proves
bit identity: the one settling test, a per-tensor sha256 diff
against the staged pod-local base, is not in the record.
Instance: MATH_AUDIT_TRAINING_RACE.md Flag 1; finding e5c0e977
(high). Blast radius: every sentence of the form "W1 recovered"
must carry the weaker statement (recipe-recovered from the
recorded base, owner-accepted provenance, unproven weight
identity); the loss-masking audit's re-gate inherits the weaker
statement.
Fixes: (c) OPEN, named and priced: the per-tensor hash diff,
both files, diff printed (audit 3, should-be-tested item 1).
(b) APPLIED: the output is named recipe-recovered in the run
record, and the owner's decision is filed beside it (changes row
69ee9c8d; finding f014ad3e resolved on those terms).

### 3.3 The step-0 fingerprint disagrees where it should agree most

Mechanism: the first-step loss is computed before any parameter
update, so it depends only on the starting weights and the first
batch of 8. Same seed, same stream, same base should give
agreement to hardware noise. The recovered run's loss_first is
1.8537 against the original's 1.7355, a gap of 0.1182. The
endpoint gap (loss_last 0.0546 against 0.0966) is weak evidence
either way, because the original's own last-10 mean is 0.329 with
a single-draw range of 0.041 to 2.121. Instance:
MATH_AUDIT_TRAINING_RACE.md Flag 2. Blast radius: the
fingerprints argue mildly against base identity, compounding
failure 3.2; any future gate that treats endpoint losses as an
identity check would repeat the error in the wrong place.
Fixes: (c) OPEN, named test: rerun step 0 only on the retrain
stack, printing the 8 item ids of the first batch and its loss;
if the batch matches and the loss still differs, the gap is in
the weights; if the batch differs, it is in the stream. (b) the
recovery claim rests on the recipe, the config, the exact
parameter partition (114,728,323 trainable, recomputed exactly),
and the owner's acceptance, and the record now says exactly that.

### 3.4 The recipe's ranking over rivals was never stress-tested

Mechanism: a selection made on a 105-item tune split, at one
seed, at the grid's edge, carries three unmeasured directions of
movement. The winner's margin over the runner-up is 0.0202 tune
macro-F1; the one observed seed gap (seed 0 against seed
20261123) is 0.0069, under a third of the margin, from a sample
of two. The winner's steps curve is still rising at 735, faster
in the last interval (+0.0791) than the one before (+0.0644), and
nothing above 735 exists. Both learning rates are notebook
defaults carried into every run, never varied. The vision tower
is frozen in every run and cannot be unfrozen in the current
code at all. A LoRA rank 32 collapse (0.1168) sits in the record
with its mechanism unverified. Instance:
KNOB_INVENTORY_MMFB_2026-11-29.md Parts 1 and 2; finding
ee1ed567 (medium, seed as top missing knob). Blast radius: the
claim "this recipe is the winner" is not shown to survive seed
movement; the test point itself is safe (one closed read), but
the selection claim rests on two seed points and a grid edge.
Fixes: (b) PROPOSED in the knob inventory with full designs, not
yet registered as runs: six seeds for the winner recipe; 980 and
1,470 steps; four one-axis learning-rate runs; each validation
and tune only, each with its deciding read and the exact claim
it would let the SARD paper print. The seed question also has a
registered-shaped route drafted earlier (Amendment 18, one extra
seed with one test read, or validation-only seeds), which is an
OPEN owner decision, unanswered since 2026-11-24.

---

## Stage 4. Judging and probability production

### 4.1 Five different computations produce "the probability", and no file names its own

Mechanism: the study's files contain five distinct maps from
logits to probabilities (teardown Part 1.3): P1 the predict path
at per-type temperatures (forced to 1.0 in registered probe
judging); P2 the training-side tempered path (likelihood-fitted
temperatures); P3 the captured-gap path (sigmoid of gap over T
on pre-temperature logits captured outside predict); P4
re-tempering a stored P1 probability for AUC and ECE reports; P5
the fit-space threshold path, which is a space mismatch between
two of the others (failure 6.1). Two quantities with the same
name and different definitions were read as one quantity, twice,
in two of the day's largest disputes. Instance:
LAYA_VISION_MATH_AND_RANKING_STAGE_2026-11-29.md section 1.3;
finding c6ccc90d (medium, open). Blast radius: the Phase 3
dispute (failure 9.1) and the fitted-threshold misapplication
(failure 6.1) are both, at root, this failure; every quoted
probability in paper two is exposed until its path is named.
Fixes: (b) PROPOSED as a citation rule by math audit 1 and
generalized by the teardown: every quoted probability names its
path and, where a threshold is involved, its score variable.
(c) the teardown's inventory itself is the capture fix's first
half: the five paths are now enumerated with the files each one
produced; what remains is stamping the path into each stored
file's provenance, which is OPEN as a work item.

### 4.2 Option order was recorded on every row and never used

Mechanism: judging ran at n_permutations = 1 in every run, so
each verdict is a single draw from a distribution over option
orders; position bias is unmeasured by construction, because the
variable that would measure it (option_order, stored on every
row) was never varied. Instance: board must-check row 2;
KNOB_INVENTORY_MMFB_2026-11-29.md, judging knobs. Blast radius:
an unknown share of the probe's jitter (failure 7.1's three
flipped verdicts) may be order noise; no stored read can price
it.
Fixes: (a) PROPOSED by the board (Change 3) and queued as a
measurement in the pod chain: raise n_permutations to 4 and read
the averaged probability; verdicts from the average. The
registration's diagnostic D0 carries the same test on the frozen
probe with the Stage A baseline fixed at 0.5160. Not yet run;
the pod chain's outcome was unreported at the time of writing.
(c) the precondition half of the same change: no margin or
disagreement stratification is registered as confirmatory on a
checkpoint whose compression index is at the ceiling (failure
5.7).

### 4.3 The temperature override was provenance-checked on the first result only

Mechanism: judging forces all per-type temperatures to 1.0,
overriding the checkpoint's published temperatures. The override
is asserted in code and verified in the output provenance of the
first result (judge_pilot.py lines 137 to 142); the remaining
results of a run inherit the assertion unchecked. Instance:
board must-check row 2, status partial. Blast radius: small but
real; a mid-run state change would be invisible, and temperature
is the one alpha in the stack the board calls clean precisely
because it is stated, registered, and checked (board section
A7a). The check is what makes it clean, and the check covers one
row.
Fixes: (c) PROPOSED by the board's must-check table: the override
provenance check applies to every result, or the run's provenance
record carries the forced values once, verified at load, beside
the checkpoint hash.

### 4.4 The produced scores carry almost no information per item

Mechanism: on the scale probe checkpoint, all 300 top-2 choice
margins sit under 0.002 (median 0.0006, max 0.0018) and the
screen's fake probability sits within 0.01 of 0.5 on all 300
items. A margin is the probability mass between the two labels;
at a split of 0.5009 against 0.4991, the Shannon entropy of the
item's distribution is within 0.00001 of the 1-bit maximum
(Shannon 1948, canonical reference; the board's computation in
charge 4), so the per-item information about the item's own
label is near zero, and the headline rests on 14 decided-correct
items while 286 items contribute variance and no signal.
Instance: board charge 4; deep check claim 6 (margins verified);
autopsy section 1. Blast radius: every gate, bar, and leg stated
on this checkpoint inherits the flip zone; the board's bound is
that any tolerance tighter than about 7 items of headline
movement measures session weather, and the measured re-judging
noise floor (2.1 to 2.4 points) sits inside that bound.
Fixes: (a) the ranking fix at failure 3.1 is the training-side
answer, REGISTERED. (a) permutation averaging (failure 4.2) is
the judging-side answer, PROPOSED and queued. (b) the board's
precision statement, PROPOSED: on a ceiling-compressed
checkpoint, margins first, then items; no n available to this
study buys a 1-point headline width while the flip zone binds.

---

## Stage 5. Scoring and accounting

### 5.1 A mutated global rescored one stage under another stage's thresholds

Mechanism: the Stage B scorer kept its thresholds in a
module-level structure its main routine overwrote with Stage B's
fitted pair; the verdict function read the global, so the
cross-stage block silently scored Stage A rows under Stage B
thresholds. The stored cross-stage P1A delta read +0.4367; the
corrected read, each stage under its own thresholds, is +0.0500
with interval [-0.0533, +0.1533]. An earlier generation of the
same defect had already circulated as a "+24.8 evidence win".
Instance: mistakes log, scorer fitted-read defect (2026-11-23);
MATH_AUDIT_SCORING.md, good list (both numbers reproduced from
their own code paths). Blast radius: a headline claim retracted;
the corrected read reads ABSTAIN under the board's delta rule,
not gain.
Fixes: (a) APPLIED 2026-11-23: one code path recomputes every
read, thresholds passed explicitly, never a mutated global; the
n = 300 generation is frozen with SHA-256 hashes in a manifest.
(b) the board's must-check row 3 now names this exact check
(one code path, thresholds explicit per stage) as required, and
it is done.

### 5.2 The word headline hides its denominator

Mechanism: headline accuracy counts an item only when it is
decided and correct, over all items, with uncertain scored
wrong. A reader assuming the common decided-only meaning gets a
different number: Stage A P0 headline 0.4300 against decided-only
0.5039 (129 of 256); scale probe 0.0467 against 0.5385 (14 of
26). The math is consistent in every scorer; only the name is
ambiguous. Instance: MATH_AUDIT_SCORING.md Flag 4 (low). Blast
radius: any reader, reviewer, or later pass can misread the
probe by up to 49 points on the scale probe. In selective
prediction terms, headline and decided-only are two points of
one risk-coverage accounting (El-Yaniv and Wiener 2010; Geifman
and El-Yaniv 2017, canonical references): the coverage and the
risk must travel together or neither means anything.
Fixes: (b) PROPOSED for paper two by math audit 1: print the
denominator beside the word headline at first use, and carry the
decided-only column with it. The study's own accounting already
computes both; the fix is naming, at zero compute cost.

### 5.3 Two resampling conventions share one name

Mechanism: probe deltas use 10,000 resamples from one continuing
seeded stream; drill deltas (G12, the Phase 3 family) use 2,000
resamples with a fresh Random(20261122) inside every call, so
every variant's interval is built from identical index sequences
under a different instrument. Interval widths are not comparable
across the two families at face value. A second instance of the
same species: the re-simulation's test macro-F1 delta interval
recomputes to [0.3853, 0.4109] against the recorded [0.3853,
0.4108], one interval position under a different draw stream
(numpy PCG64 against the stdlib stream), named in the
re-simulation file itself. Instance: MATH_AUDIT_SCORING.md Flag
5 (low); MMFB_RESIMULATION_2026-11-29.md Task 1. Blast radius:
any table placing a probe delta beside a drill delta invites a
width comparison neither instrument supports. This is also the
data processing inequality at the accounting layer (Cover and
Thomas, Elements of Information Theory, canonical reference):
resampling stored items re-expresses the information the stored
read contains; it cannot add information about the labels, so an
interval cannot honestly narrow by re-drawing the same items.
Fixes: (a) named test, not yet run (math audit 1, should-be-
tested item 4): rerun the drill intervals at 10,000 resamples
from the stored captures and confirm no registered verdict
changes side; minutes of compute, no judging. (b) or footnote
the resample counts wherever the two families share a table.

### 5.4 The ECE values enter through a path nobody can re-run

Mechanism: audit_scorer.py contains no ECE implementation, so
the study's calibration numbers (final record section 2.3) were
produced by code outside the one audited scoring path. A number
whose producing code cannot be re-run cannot be checked, only
believed. Instance: board must-check row 7, status: done for the
accuracy family, missing for ECE. Blast radius: the CAL-1
finding and every ECE comparison in the record rest on that
path; failure 5.5's fourth-decimal break lives exactly here.
Fixes: (a) PROPOSED by the board's must-check table: one ECE
implementation inside the audited scorer, with its binning named
(see 5.5), and every stored ECE re-issued through it or marked
as produced elsewhere.

### 5.5 ECE moves with its binning, and one recorded value matches neither binning

Mechanism: ECE is a binned estimate; the estimate depends on the
binning scheme, which is why the binning literature treats the
scheme as part of the estimator (Naeini, Cooper and Hauskrecht
2015, canonical reference, on binning and calibration
estimation). The study carries two implementations (int(p*10)
binning and [low, high) range binning) that agree to 4 decimals
on every stored read, while equal-mass binning does not. The
recorded CAL-1 held-out raw ECE, 0.1056, matches neither: both
binnings and the study's own metrics file give 0.1060. Instance:
MATH_AUDIT_SCORING.md Flag 3 (low). Blast radius: no verdict
moves (both values sit far on the same side of the 0.15 bar, and
the damage figure 0.3955 is exact), but the finding's fourth
decimal is unreproducible from stored files, and the board's
CAL-1 cost figure inherited the uncorrected value (failure 9.2).
Fixes: (a) named test, not yet run (math audit 1, should-be-
tested item 3): recompute from the winner run's full-precision
probabilities before 4-decimal rounding; if it returns 0.1056,
footnote 0.1060 as the rounded-file read; if 0.1060, correct the
finding. (b) APPLIED in the board file: the board's two in-text
uses were corrected to 0.1060 by the supplement's errata.

### 5.6 The leakage ceiling is mislabelled in the final record

Mechanism: the final record states that a source-metadata rule
scores 0.9150 macro-F1 on the tune split. Rebuilt from the stored
annotations, no variant produces 0.9150 as a macro-F1 (all-val
0.8974, development 0.9405, confirmation 0.9059, tune partition
0.9692); the all-val rule accuracy 0.9500 does reproduce the
repo's ceiling figure exactly, and the reconciliation file
records a different claim for the same digits (accuracy 0.9150,
macro-F1 0.8510, on the test split, repo-claimed). The probable
chain is a metric and a split swapped in transcription. Instance:
MATH_AUDIT_SCORING.md Flag 2 (medium). Blast radius: the sentence
must not be cited as written. The conclusion it supports stands
on verified ground (13 of 14 source pairs label-pure), so no
verdict falls.
Fixes: (a) named test, not yet run (math audit 1, should-be-
tested item 2): run the rule on the official test annotations
and the 105-item tune partition, publish whichever pair of
numbers the run supports, and correct the record's sentence to
match. (c) the stored annotations' per-item source fields for
the test split are not on this VM; the test needs them pulled.

### 5.7 The compression index repeats one fact three times

Mechanism: the index's two halves are not two measurements. The
choice half (top probability under 0.60) is algebraically the
gate knob condition restated, and component C1 alone reproduces
the headline split exactly, as does C2; on a checkpoint whose
probabilities sit near their lines, both conjuncts are
near-automatic and the index pins at its ceiling carrying one
bit. Its screen half is also measured against a different line
per checkpoint (plain 0.5, fitted 0.5456, fitted 0.5849), mixing
each checkpoint's threshold choice with its spread. Instance:
MATH_AUDIT_TRAINING_RACE.md Flag 6; Fix B (finding 0a5f00f4).
Blast radius: the screen verdict stands at the strength its own
file claims (a screen, not a ranking: Stage A, Stage B, scale
probe 1.000; Arm W 0.043); the risk is downstream, a reader
grading three agreeing components as triangulation.
Fixes: (b) APPLIED in the source file's own wording, to be kept:
the index is cited as a one-bit screen whose components coincide
on this data. (d) the board's Change 3 precondition (failure
4.2) promotes the screen to a gate on other reads, which is its
honest use.

### 5.8 Effective votes read marginal imbalance as independence

Mechanism: the discount 2/(1+phi) is the variance discount for
two equally weighted, equally variable correlated votes. Binary
calls with very different firing rates are not equally variable,
and phi between them mixes firing rates with co-firing. On the
scale probe the choice form calls fake on 298 of 300 and the
screen on 24 of 300; phi has a low ceiling under those marginals
whatever the pairing, so the 1.953 effective votes sit near 2
partly by construction. Instance: MATH_AUDIT_TRAINING_RACE.md
Flag 7; census finding e9460a1d. Blast radius: the direction of
the read is safe, and the file's sharper claim does not use the
formula (changing only the checkpoint drops choice-form
agreement to 0.110, 33 of 300, a direct count); printed alone,
the effective-vote numbers overstate independence.
Fixes: (b) APPLIED in the source file and to be kept: effective
votes print with their cells beside them, never as a standalone
count. (a) named test, not yet run: recompute phi after permuting
one form's calls within its own marginal, and print the effective
count under that null beside 1.953; the gap is the part of the
discount that is pairing, not marginals.

### 5.9 The VERITE full-set read mixes fitted rows into a transfer read

Mechanism: the full-set ADAPTED read (0.4725) is computed over
1,001 rows of which 801 are the arm's own train and tune side, so
the number measures memory and transfer in one average. The
clean read is the held-out 200: 0.330. Instance: mistakes log
(2026-11-23); autopsy section 4. Blast radius: any quotation of
0.4725 as transfer inflates the study's weakest dataset result by
14 points.
Fixes: (b) APPLIED as a standing reporting rule in the mistakes
log: the full-set figure is never quoted without its inflation
note, and the held-out 200 is the read of record. Closed as a
rule; the number itself stays in the files with its note.

---

## Stage 6. Fitting of temperatures and thresholds

### 6.1 The fitted thresholds were fitted in tempered space and applied in raw space

Mechanism: fit_calib.py chooses each threshold over tempered
scores, apply_temp(p, T) = sigmoid(logit(p) / T), and its
reported balanced accuracies are the tempered rule's. Every
scorer then applied the stored numbers to the raw fake
probabilities, and no probe read applies the fitted temperatures
anywhere. A threshold is a point in a score space; moving it
between spaces without the transform moves the operating point.
Converted to raw units, the fitted rules are Stage B 0.5015 and
0.5006 (not 0.5456, 0.52) and Arm W 0.8483 and 0.0134 (not
0.5849, 0.2981). Temperature scaling is exactly this transform
(Guo et al. 2017, canonical reference): one parameter re-scales
the logits, and any cutoff chosen in the scaled space is a
different cutoff in the raw space. Instance: MATH_AUDIT_GATES.md
Flag 3 (material); finding e1332992 (high); teardown path P5.
Blast radius: the largest in this map. Every fitted-arm read in
the record describes the applied rule while the fit files
describe the specified one: Stage B P1A headline 0.5000 recorded
against 0.3200 specified, uncertain 6 against 128, leg 1 gap
49.67 points (zone D) against 7.33 (zone B); Arm W P1A gap 15.67
(zone D) against 15.33 (zone C, below the collapse edge its own
applied read set); Stage B P1B's leg 2 pass, the study's only
one among fitted arms, flips to fail; the Amendment 16 tune
delta restates from +0.29 [0.20, 0.38] to +0.06 [-0.05, +0.17],
an ABSTAIN under the delta rule; the fitting-cost ledger's row 4
priced the applied rule (its silencing cost disappears under the
specified rule, its favourable delta halves to +0.2133, its leg
1 cost flips sign); the reason census Stage B counts (155, 6, 6,
0) are applied-rule counts (150, 128, 128, 107 specified); the
bake-off's verdicts survive but two of its evidence notes
reverse. The Stage B choice-side collapse itself is
threshold-independent and survives both rules (falsified
headline 4 of 148 specified, 0 of 148 applied).
Fixes: (a) APPLIED as measurement: the tempered rescoring
(TEMPERED_RESCORING_2026-11-29.md, commit 3100886; finding
6e2309da, high, open) scored the specified rule beside the
recorded rows, control first, and edited nothing recorded.
(b) OPEN, the owner's or board's decision, named by the audit
and not made by the rescoring: pick one convention. Either
temper the probe scores in the scorers (the specified rule), or
convert the thresholds to the raw equivalents above and keep
the scorers as they are. Until the choice is made, every
fitted-arm number carries its convention with it. (c) the
rescoring's marking discipline is the provenance fix in force:
restated numbers are marked RESCORED-UNDER-SPECIFIED-RULE, and
recorded rows stand as the applied-rule record.

### 6.2 Three of the four fitted temperatures are search walls, not optima

Mechanism: the temperature search is a grid from 0.05 to 5.00
plus a refinement bracket reaching 0.02 past the grid best. When
the objective is still improving at the boundary, the procedure
reports the wall's coordinate as the fit. Arm W returns exactly
5.02 for both forms, the bracket's upper edge, while its NLL
keeps falling past it (0.6984 at T = 50; pair minimum about
0.6862 near T = 10). Stage B evidence returns exactly 0.03, the
bracket's lower edge, with NLL at 0.02 lower than the fitted
value. Only Stage B pair (0.0328) is an interior optimum.
Instance: MATH_AUDIT_GATES.md Flag 4. Blast radius: any sentence
of the form "the fitted temperature is 5.02" overstates the fit;
the Arm W thresholds were chosen at a temperature the objective
had already left behind, compounding failure 6.1.
Fixes: (a) named test, not yet run (math audit 2, should-be-
tested item 2): refit both calib files on a log-spaced grid from
0.005 to 50 and report whether interior optima exist, and where.
(b) until then, the honest record is: temperature not identified
inside the searched range for three of four forms.

### 6.3 The Stage B fit sits on a chance-level surface

Mechanism: temperature fitting redistributes probability mass;
it cannot create signal. On the Stage B calib slice the raw NLL
is 0.6929 and 0.6930 against the constant predictor's ln 2 =
0.6931; the whole fitted gain is 0.0032 to 0.0041 nats per item
on n = 100, and across T from 0.02 to 50 the evidence form's NLL
moves by less than 0.005 in total. An argmin on a flat surface is
a noise coordinate, and a threshold search on those scores picks
its operating point on the same noise. This is the data
processing inequality in its working form (Cover and Thomas,
canonical reference): no processing of the slice, fitting
included, increases the information the scores carry about the
labels; where that information is at chance, every fitted point
on it is arbitrary. Instance: MATH_AUDIT_GATES.md Flag 5. Blast
radius: THR_B's specific values carry no statistical support
from their own slice; their large probe effects (failure 6.1)
are the effects of an essentially arbitrary point, including a
threshold that sits above the probe's entire raw range
[0.4934, 0.5031] and so silences the screen on all four arms
under the applied rule.
Fixes: (a) named test, not yet run (math audit 2, should-be-
tested item 3): split-half threshold transfer, fit on one half
of the slice, score balanced accuracy on the held half, both
directions; a fitted threshold that cannot beat the plain 0.5
rule on held data has no operating point. (b) PROPOSED by the
board (Change 2, fit discipline): no fitted value headlines
without beating plain under the decide rule on its governed
quantity, a no-silencing count check, and its fitting-cost
ledger row computed in the same run.

### 6.4 The Arm W evidence threshold is the end of a flat ridge

Mechanism: the slice's maximum balanced accuracy, 0.51, is
achieved by tempered thresholds spanning [0.2981, 0.7424], which
in raw units at T = 5.02 spans [0.0134, 0.9951], nearly the whole
range. The procedure's tie-break (strict greater-than over
ascending candidates) keeps the smallest maximiser, the ridge's
extreme end, the point most sensitive to any later change of
scale or slice. And 0.51 on n = 100 sits within noise of the 0.50
chance value (standard error about 0.07). Instance:
MATH_AUDIT_GATES.md Flag 7. Blast radius: the Arm W evidence
threshold has no identifiable fitted value; the fitted Arm W
read, and through it the leg 1 band's collapse edge (failure
7.4), inherit the arbitrariness on top of failure 6.1.
Fixes: (b) stated by the audit as the reporting rule: a ridge is
reported as a ridge, the interval of maximisers, not as a point.
(a) the extended-range refit of failure 6.2 would show whether
the ridge survives a wider temperature search; not yet run.

### 6.5 The stored fit files do not reproduce their own reported accuracies

Mechanism: the fit files store T and threshold rounded to 4
decimals. Balanced accuracy on n = 100 is a step function with
steps of 0.01, and the maximising candidate is by construction
an observed score, with one item sitting exactly on the step
edge. Rounding the candidate, or the temperature that positions
the scores, moves the edge off that item and the item flips
side: decimal storage of a quantity whose meaning lives at a
discontinuity loses the quantity (Goldberg 1991, canonical
reference, on rounding and representation). Instance:
MATH_AUDIT_GATES.md Flag 6: scoring from the stored artifacts
gives Stage B evidence 0.55 (reported 0.58), wiki evidence 0.50
(reported 0.51), wiki pair 0.60 (reported 0.61), and Stage B
pair 0.63 at the stored rounded T but 0.59 at the unrounded
fitted T, so its reported value belongs to the rounded artifact,
not to the computed fit. Blast radius: the probe reads are
untouched (they consumed the stored thresholds directly); what
fails is the fit files' self-consistency as a record of the fit.
Anyone re-deriving the fitted rule from the files gets
accuracies 0.01 to 0.03 below the reported ones.
Fixes: (a) named test, not yet run (math audit 2, should-be-
tested item 6): store fit values unrounded, or add a standing
assertion to the fit procedure, the balanced accuracy recomputed
from the stored file must equal the reported one; run it on both
existing fit files and record the deltas found here.

### 6.6 CAL-1: a temperature fitted and reported on one split, then read on another

Mechanism: the CAL-1 choice temperature (8.4214) was fitted by
ECE minimisation on a calibration split drawn from the training
distribution, and its improvement was reported on that same
split (0.2664 to 0.0865). On held-out data the fitted value
worsens ECE from 0.1060 to 0.3955, a cost of 0.2899 as recorded
(0.2895 against the stored-file raw value, failure 9.2). A
temperature is a property of model and distribution together;
temperature scaling's own protocol fits the parameter on data
held out from the reported read (Guo et al. 2017, canonical
reference). The split-half repair shows the correct shape on
this study's own numbers: T = 1.65 fitted on one 500-row half
improves the disjoint half from 0.0994 to 0.0210. Instance:
MATH_AUDIT_SCORING.md, CAL-1 table; board section A7b; mistakes
log CAL-1 entry. Blast radius: H5 stands only with its CAL-1
qualification; the two largest measured distortions in the study
are both fits (this one, and THR_B under the applied rule).
Fixes: (d) APPLIED as disposition: both packs ship at T = 1.0,
the plain value governing because the fitted value could not
prove itself on unseen data. (b) PROPOSED by the board as the
general rule (Change 2): the fit discipline of failure 6.3,
which is this incident promoted to a gate at fit time instead of
a ledger after the fact.

### 6.7 The fits were optimized on a proxy, not on the quantity they govern

Mechanism: THR_B and THR_W were selected by balanced accuracy on
100-item slices: the mean of two class recalls, a quantity no
delivered read reports, weighting the classes equally whatever
the delivered mix is. What the thresholds govern is the panel's
abstention boundary and its delivered selective risk (wrong
among decided, over decided). A threshold chosen on a proxy
moves the governed quantity without pricing the move: at THR_B
as applied, the panel became one form plus a constant, which is
why phi is undefined on every Stage B arm. Instance: board
section A2, as restated by its supplement S2 (the demotion of
THR_B stands, but under the specified rule its ground is the
decide rule and this criterion mismatch, not silencing); board
inventory row A9 for THR_W. The governed quantities are the
risk-coverage pair of selective prediction (El-Yaniv and Wiener
2010; Geifman and El-Yaniv 2017, canonical references): a
selective rule is its delivered risk at its delivered coverage,
and a fit that does not state those has not stated its error
rate. Blast radius: the study audits rivals for a stated target
risk under leg 3 while no LAYA arm states one (the stated-target
registration exists as a draft, finding 9ffb4398, target 0.40,
not adopted).
Fixes: (b) PROPOSED by the board (charge 3d): THR_B demoted to a
sensitivity read that may headline only if its delta against
plain passes the decide rule on the governed quantity and the
no-silencing count check passes; under the supplement's
restatement the silencing condition passes under the specified
rule, so the demotion rests on the decide rule and the criterion
mismatch. (b) OPEN: adopt or drop the drafted stated-target
registration for the gated mode, so the study's own selective
risk (0.4559 Stage A, 0.4798 Stage B as applied) has a target to
be judged against.

---

## Stage 7. Gates and decision rules

### 7.1 The reproduction tolerance was smaller than one item

Mechanism: the loop-test PRD registered the pass-1 reproduction
gate as headline within 0.0033, written as "one item (0.0033)".
One item on 300 is 1/300 = 0.003333 repeating; 0.0033 is 0.99 of
an item. A tolerance rounded down below the quantity's own
quantum fails every reproduction that differs by a single net
item, on any runtime (Goldberg 1991, canonical reference, on
what decimal rounding does to a quantity's meaning). The session
read differed by exactly one item (13 against 14 of 300) and
failed; the uncertain leg passed. Instance: MATH_AUDIT_GATES.md
Flag 1; board section A6; finding e74cd7da (high, open). Blast
radius: Run 1's gate failure is a measurement of the rounding,
not of the runtime; pass 2 never ran, H-H is untested on GPU,
and Run 2's dependency gate closed behind it. No sentence in the
study may cite the failure as evidence about checkpoint
reproducibility; the three deviating items are coin flips in the
stored read itself (0.4998/0.5002, 0.4991/0.5009, 0.4996/0.5004).
Fixes: (b) REGISTERED: the board note's corrected gate (headline
within exactly 1/300, verdict agreement at least 297 of 300,
every other leg unchanged), written after the failed attempt and
binding only a fresh attempt; the failed attempt stands
permanently. The owner authorized one re-attempt under it
(2026-11-29 16:44 ET) and then ordered it run in the live
session (16:50 ET); its outcome was unreported at the time of
writing. (b) the board's quantum rule, PROPOSED as a standing
rule (charge 3b): every tolerance is an integer multiple of 1/n
stated in items, decimals rounded up, never down.

### 7.2 The corrected gate's legs sit exactly on the failed session's values

Mechanism: the corrected legs were set from the one observed
deviation: headline difference exactly 1/300 (passes, at
equality), agreement exactly 297 of 300 (passes, at equality),
uncertain difference 1 (inside the kept leg of 2). A line drawn
at the extreme of the case it will judge cannot afterwards be
cited as an independent check on that case. Instance:
MATH_AUDIT_GATES.md Flag 2. Blast radius: bounded by the note's
own discipline, which is correct: a pass on the fresh attempt
shows a new runtime reproduces the stored read within the
deviation already observed once, and cannot show more; the
study's wording after a pass must say exactly that.
Fixes: (b) APPLIED as disclosure: the board note states the
construction openly, keeps the failed attempt on the record, and
binds the corrected gate to a fresh runtime only. (a) the
distribution the gate actually needs is named as a test, not yet
run (math audit 2, should-be-tested item 4): judge pass 1 on two
fresh runtimes and measure the agreement and headline-difference
distribution, so any future gate is set from measured jitter,
not from one observation.

### 7.3 The leg bars sit at or under the study's own noise floor

Mechanism: a proportion over n items moves in quanta of 1/n and
jitters under re-judging by the measured floor of 2.1 to 2.4
points. Leg 1's survival line is 2.00 points, under the floor.
Leg 2's bar (lost-correct under 1 percent of items) admits at
most 2 items at n = 300, while the one observed session
deviation is 3 items: a leg 2 count anywhere in the bar's own
range on a fresh-judged read sits inside a single session's
deviation of the line. The board file originally loosened the
bar to "3 items" in four places; the supplement corrected all
four in place (at most 2) and restated the two comparisons that
used the loosened figure. Instance: board sections A5 and S3;
swarm pass item 3. Blast radius: Stage A P0's leg 2 firing (25
of 300, 8.33 percent) is far outside any jitter and stands; any
future leg read within 3 items or 2.4 points of a bar is
undecidable as registered, and the instrument has no word for
that except pass and fail.
Fixes: (b) PROPOSED by the board (charge 3a and 3c), not
adopted: promote boot_delta to the decision rule (decide only
when the paired interval excludes the comparator, otherwise
ABSTAIN with the interval and discordant count printed), and
replace leg 1's fitted band with the gap in items plus the flip
distance, a read within flip distance of the line reported as AT
THE LINE. The delta layer's implicit alpha, boot_delta's 95
percent interval, is now at least stated (board supplement S4).

### 7.4 The leg 1 band's edges are order statistics of the reads they grade

Mechanism: the band's edges were copied from the observed
extremes of the same 13 L0 reads the band grades: lower edge
12.00 points (largest ordinary gap, Stage A P1B), collapse edge
15.67 (smallest collapse gap, Arm W P1A fitted). Zone C is empty
in sample by construction, and no held-out collapse validates
the band. The tempered rescoring then moved the edge-setting arm
itself: rescored, Arm W P1A's gap is 15.33, below the 15.67 edge
it set, landing in zone C; and the band's supporting noise
sentence compares the 3.67-point stretch to the single-read
floor, while a difference of two reads carries up to twice that
(4.2 to 4.8 points). Instance: deep check claim 2, weakening 1;
MATH_AUDIT_GATES.md Flag 8; TEMPERED_RESCORING_2026-11-29.md,
the band's edges. Blast radius: the band grades the applied-rule
table exactly as Amendment 1 describes and grades the
specified-rule table differently on every fitted arm (no fitted
arm in zone D; two arms inside the "empty" stretch); "the band
detects collapses" must soften to "the band grades, on the arms
in hand" (deep check, soften list item 1).
Fixes: (b) ADOPTED by the owner (Amendment 1, 2026-11-29) with
the limits carried inside the amendment itself; the adoption
stands. (b) PROPOSED by the board (charge 3c), not adopted:
replace the fitted edges with the gap in items, the flip
distance, and a structural collapse test with no fitted edge
(decided fraction above the comparator's, and some gold class
with decided-correct 0 while its items are decided). The
supplement notes the structural test as written fires on Stage
B P1A under the applied rule only (specified rule: decides 172
of 300, falsified correct 4 of 148), so the replacement itself
waits on failure 6.1's convention choice.

### 7.5 The EvidenceGate knob controls nothing on any gated checkpoint

Mechanism: a cutoff can only control a quantity whose
distribution crosses it. The gate fires when the P0 top-2 margin
is under the knob (0.20 registered) or the forms disagree. Every
P0 margin on the probe sits under 0.013 (Stage A max 0.0064,
Stage B max 0.0128), an order of magnitude under the swept grid's
smallest point, so the fire rate is 1.0 at every knob from 0.05
to 0.50 in both stages, and delivered selective risk is flat
across the grid (0.4559 Stage A, 0.4798 Stage B as applied).
Instance: board section A3; Fix C (finding fa142f3e). Blast
radius: any sentence crediting the gate's selectivity to 0.20
credits a constant; the gated mode's routing is, in fact, the
disagreement leg alone.
Fixes: (d) PROPOSED by the board (charge 3d): remove the margin
as a decision input and restate routing as what it already is
(route when the two forms disagree at the governing thresholds);
the margin returns as a cutoff only when a checkable
precondition holds, the checkpoint's max margin above 0.05 on
the read in question. (a) named extension, not yet run (math
audit 2, should-be-tested item 7): the same sweep on Arm W, the
one uncompressed checkpoint (median margin 0.6566), to test
whether the knob has a working range where margins are not
compressed.

### 7.6 The arbitration layer carries three cutoffs nobody has swept

Mechanism: beneath the gate knob sits a second alpha layer, the
S2.3 arbitration scalars (passage clustering at token-set
Jaccard at least 0.5; a flip to falsified needs a binding
contradiction, or independent clusters at least 2 with
agree_scalar at most -0.5). These constants decide which routed
flips stand (Stage B: 122 blocked, 29 allowed; Stage A: 50
blocked, 3 allowed) and the Jaccard cutoff decides what counts
as one independent source, so it partly sets the effective-vote
counts the independence census later measures. None of the three
has ever been swept, priced, or registered. Instance: board
section A4; knob inventory, decision knobs. Blast radius: the
study's independence result (1.20 to 1.95 effective votes) is
partly a consequence of an unexamined clustering cutoff, and no
read separates the two.
Fixes: (b) PROPOSED by the board (charge 3d): promote the
cutoffs into the open, registered, swept once on the stored
reads the way the knob was swept, and reported with their flip
counts.

### 7.7 The ranking registration borrowed a bar the board had withdrawn

Mechanism: the ranking fix's Gate 2 fails an arm only on a leg 2
worsening of more than 3 of 300 items, citing the board's 3-item
figure, which the board's own supplement withdrew the same
afternoon; the registered leg 2 bar admits at most 2. A
registration may set its own bar, but it may not cite a withdrawn
authority for it, nor stay silent about being looser than the
standing bar. Instance: swarm pass 17:30, check item 3 and board
tension A; finding d0c1ea51 (medium). Blast radius: as written,
Gate 2's justification was void; a worsening of exactly 3 would
have passed Gate 2 while breaching the registered leg 2 bar.
Fixes: (a) APPLIED: a dated errata was appended to
RANKING_FIX_REGISTRATION.md tightening Gate 2's fail line to a
worsening of more than 2 of 300, striking the withdrawn citation,
and recording the correction as made before any run; the
original gate text stands unedited, with the errata carrying the
change. (b) the swarm pass's surviving rule: a bar looser than a
standing registered bar must be flagged as looser and justified
on its own ground (here, session jitter), never inherited
silently.

### 7.8 The race's win bar rests on 14 items

Mechanism: the sufficiency race defines failure as not decided
correct; on the probe, pass 1 decided correctly on 14 of 300
items, so the failure labels the AUCs are computed against split
286 to 14. Each member of the small class carries about 7
percent of its class's pair mass, and the interval for an AUC
difference inherits that coarseness; the matched-coverage
condition adds a second independent way not to win. Instance:
MATH_AUDIT_TRAINING_RACE.md Flag 5; board must-check row 10.
Blast radius: a tie (interval includes zero) is the likely
outcome across a wide range of true signal quality; read as
signal equality, it would overstate the result. The registration
names the tie honestly (the claim is then NOT SUPPORTED); the
paper must print the 14 beside any race verdict.
Fixes: (a) named test, not yet run (math audit 3, should-be-
tested): from the stored probe predictions, compute the
disagreement AUC and the interval width the 14 items impose, and
print the smallest AUC difference this probe could certify,
before the race runs, so its detection limit is on the record in
advance.

### 7.9 The design-pass precondition relabels six systems on a prose reading

Mechanism: the acquisition census marked all eight frozen
systems not recoverable, with the forced-choice design fact
standing beside the mark. Amendment 1's design-pass precondition
relabels six of the eight as design-pass on a reading of their
published protocol prose, under a reading protocol the amendment
itself calls untested, with no new evidence about the six
systems arriving between the census and the amendment. Instance:
deep check claim 2, weakening 2; finding e6fd33b3 (medium).
Blast radius: the outward result reads softer after the
amendment than the census left it, on prose reading alone; the
census itself (0 of 8 recoverable on every leg, finding
18ea4861) is unchanged as a census.
Fixes: (b) ADOPTED in Amendment 1 with the limit named inside
it; the deep check's instruction stands for reporting: the
census is reported as a release-practice census at a floor read,
not as a prediction success. (c) OPEN: the protocol reading
behind the relabelling has no second reader; the extraction
dual check at failure 8.7 is the same debt in another form.

---

## Stage 8. Capture and provenance

### 8.1 Three registered numbers are receipt-only on this VM

Mechanism: a number whose per-item file was never pulled from
the pod cannot be recomputed; it can only be believed at the
strength of its receipt. Three load-bearing numbers are in that
state. The winner's tune macro-F1 0.7389: result.json is
internally consistent (recalls sum to exactly 78 correct of
105), but no per-item tune prediction file exists here, and the
105 tune-partition items inside the paired validation files, a
different read with its own run id, give 0.6261, a gap recorded
as an open provenance fact, not smoothed over. The Run 1 session
headline 0.0433 exists only in the pod capture. The stored
noul_report.json carries ece_calib_temp null for both Stage B
cells, inviting a reader to believe a calibrated ECE was
computed for Stage B when none was. Instance:
MATH_AUDIT_SCORING.md Flag 6 (low); MMFB_RESIMULATION_2026-11-29.md,
the tune note. Blast radius: the winner-selection claim and the
gate-failure claim each rest on a single receipt. This is the
reproducibility failure in its plainest form (Peng 2011; Sandve
et al. 2013, canonical references): a result is reproducible
only when the code and the per-item outputs that produced it are
archived with it, and a summary pulled without its outputs is a
claim, not a record.
Fixes: (c) named pulls, not yet done (math audit 1, should-be-
tested items 5 and 6): pull the winner run's per-item tune
predictions (or re-judge the frozen winner checkpoint over the
105 tune items) and recompute macro-F1 against the receipt; pull
the session's pass-1 predictions from the pod volume and
recompute the session headline under the corrected gate, so the
gate-failure record rests on a file. (b) until then, both numbers
are cited as receipts, which the re-simulation file already does
for 0.7389 (RECEIPT-ONLY, named, not re-simulated).

### 8.2 A checkpoint existed only as the state of one pod, and the pod died

Mechanism: the W1-trained checkpoint (train_S) lived only on a
terminated drilldown pod and was never pulled. Information is
carried by a physical state (Landauer 1961, canonical reference,
used here only for that framing): a checkpoint that exists only
as one machine's state is gone when that state is destroyed, and
no argument about the recipe recovers the artifact, only a
retrain approximates it. Instance: mistakes log, W1 checkpoint
lost (found 2026-11-24). Blast radius: the loss-masking audit
was blocked at step 0 for days; its replacement is a retrain
carrying failure 3.2's weaker identity statement.
Fixes: (a) APPLIED in substance: Run 3's recipe-recovered
checkpoint was produced on the hub pod's persistent volume and
header-checked (804,696,880 bytes, 416 tensors), and finding
f3fbfae8 records that the audit's step-0 blocker is cleared in
substance. (c) OPEN: the checkpoint must still be pulled off the
pod volume to durable storage before the audit re-gates; the
deep check grades the in-band claim as a recorded capture until
then. (b) the standing rule bought by the earlier incident
(failure 8.3): every checkpoint save and pull is verified by
size and hash read-back.

### 8.3 A truncated checkpoint was pulled without a size or hash check

Mechanism: the pulled VERITE ADAPTED checkpoint held 76,247,040
bytes on disk against a safetensors header describing data
ending at 804,645,400 bytes; a partial transfer is byte-shaped
like a complete one until something reads the header against
the file. Instance: mistakes log, Amendment 14 (2026-11-23).
Blast radius: the ADAPTED arm had to be rebuilt; the registered
fallback (exact retrain, 245 steps, seed 0) reproduced the
original's held-out labels on 200 of 200 items, so the read
survived, but the incident is the direct ancestor of failures
8.1 and 8.2: unverified movement of the study's largest objects.
Fixes: (a) APPLIED 2026-11-23: the retrain fallback ran and
agreed 200 of 200. (b) APPLIED as a standing rule: every
checkpoint save and pull is verified by size and hash read-back;
today's gates apply it (failures 1.4 and 1.9 both closed by a
fingerprint check before use).

### 8.4 The study's new central quantity had no saved code path

Mechanism: the autopsy's named compute script contains no AUC
code and its output JSON no AUC fields, so the macro one-vs-rest
AUC values the study's argument now turns on were produced by a
pass that left no artifact. A quantity without a code path
cannot be recomputed by anyone else, including the next swarm
pass. Instance: swarm pass 17:30, check item 5; finding
1c7c7d6c (medium). Blast radius: bounded by verification, the
swarm pass recomputed both probe baselines independently and
they match (Stage A 0.5160, scale probe 0.5164); the gap was
provenance, not arithmetic (Peng 2011; Sandve et al. 2013,
canonical references, as at 8.1).
Fixes: (a) APPLIED: auc_recompute.py was written, run, and saved
beside the autopsy with its output (auc_recompute_out.txt),
giving the quantity a rerunnable path; it was that script which
surfaced failure 9.3.

### 8.5 Two different diagnostics carried one name into the pod

Mechanism: the ranking registration's diagnostic D0 is defined
on the Stage A checkpoint against its own baseline (0.5160); the
live pod instruction ran the same-named test on the scale probe
checkpoint while fixing the Stage A number as its baseline. A
scale-probe averaged AUC filed as D0 would compare against a
Stage A single-pass baseline, dressing a cross-checkpoint
difference as an order-noise effect. Instance: swarm pass 17:30,
board tension B; finding 5b210fb0 (low). Blast radius: numeric
risk nil (the baselines differ by 0.0004 and the step is a
diagnostic, not a gate); the labelling hazard is real, and it
touches the pod chain currently running.
Fixes: (b) APPLIED: a labelling correction was sent to the pod
the same evening: the step is reported under its own name (scale
probe at k = 4 against its own baseline 0.5164, Stage A's 0.5160
named separately), logged as a decision line, and not filed as
D0.

### 8.6 A superseded clarification still sits in force-looking language

Mechanism: Amendment 204's file carries its first clarification
(the lexicographic last-4 set: 8896, 9186, 9233, 9602) in
force-looking language above the superseding second
clarification (the numeric last-4 set: train:69749, 69971,
70063, 70549, all falsified). The original ambiguity that made
clarification necessary is recorded at MATH_AUDIT_TRAINING_RACE.md
Flag 4 (file order against sorted order naming two different
sets, only id 9186 in both). A skim read of the one file can stop
at the wrong set. Instance: swarm pass 17:30, check item 2,
PASS-WITH-NOTE; finding 0a6f5bdc (times_seen 2). Blast radius:
contained today (the governing text and the pod's corrected
instruction both name the right set, verified by the swarm pass),
but the file remains a trap for any future reader, including a
future run of Run 2.
Fixes: (a) OPEN, named by the swarm pass and cheap: strike the
first clarification or banner-mark it as superseded where it
sits. (b) APPLIED for the run itself: the governing clarification
(commit 0c04faa) names the four items as exact strings, so the
refit set no longer depends on anyone's reading of the word
sorted.

### 8.7 The census's release types rest on extractions nobody has second-read

Mechanism: the acquisition census records every system's release
type as unknown, drawn from extraction fields that are LLM-draft
under the systematic review protocol, with the dual human check
of the sensitive fields still pending. Absence of documentation
and documented absence are different findings, and the census's
denominator (8 systems, 3 benchmarks, frozen 2026-11-26) cannot
tell them apart until the check lands. Instance: deep check,
perspective (d); finding 18ea4861 for the census itself. Blast
radius: the outward hypothesis's coverage floor (K2) cannot be
settled by this desk pass, and failure 7.9's relabelling inherits
the same unchecked base.
Fixes: (c) OPEN: the dual human check of extraction fields 16 to
25 and 33 to 36, owed to Rafiul or a teammate; it is the same
debt the review protocol has carried since 2026-11-24. No desk
fix exists, and the census files already record the types as
unknown rather than guessed, which is the correct interim state.

---

## Stage 9. Recording and reporting

### 9.1 The Phase 3 dispute was two score variables read as one

Mechanism: two different stored scores exist for the same 300
items: the capture score sigmoid(gap / 2.4617) from the frozen
eval path, and the preds file's fake_probability column from a
separate judging pass. The stored eval's numbers reproduce
exactly on the first (AUC 0.8730, accuracy at tau 0.7967, alpha
0.2556, ECE 0.0713); a later recompute mixed the second score's
AUC (0.8775) with the first's 0.5-threshold accuracy (0.8033)
and compared the pair against the frozen-point registered pair,
producing a DISPUTED flag with no arithmetic error on either
side. At the same tau, alpha swings 0.2556 to 0.3889 across the
two scores. Instance: MATH_AUDIT_SCORING.md Flag 1 (medium),
settled; board supplement row A10. Blast radius: the verdict
resting on the read (the fine-tune carries the discrimination,
against base 0.4308) holds under both scores; what failed was
citation practice, and the dispute consumed a flag in the
registry until the settlement.
Fixes: (b) PROPOSED by math audit 1 as a citation rule: any
Phase 3 noul number quoted in paper two names its score variable
and threshold. (a) APPLIED as a test design (math audit 1,
should-be-tested item 1): quote the Phase 3 line twice in the
supplementary table, once per stored score, both sets of numbers
already computed; no new judging.

### 9.2 The board's synthesis repeated three errors its own audits had corrected

Mechanism: the deep math review board's synthesis named only
math audit 3 in its documents-read list, and so missed the day's
largest finding (audit 2 Flag 3, failure 6.1); it repeated CAL-1
raw ECE as 0.1056 against the stored 0.1060; it stated leg 2's
bar as 3 items in four places against the registered at most 2;
and its alpha inventory omitted THR_W and the Phase 3 tau. A
synthesis assembled from a subset of its sources inherits the
subset's blind spots, and its errors are the ones most likely to
be quoted, because the synthesis is the document written to be
quoted. Instance: finding faa6e1ad (medium); swarm run 17:20.
Blast radius: the board's proposals and traceable must-checks
survive; its verdict required a supplement before reliance, and
two of its sentences (the THR_B demotion's silencing ground, the
structural test's type case) turned out to rest on applied-rule
reads (failure 6.1 again).
Fixes: (a) APPLIED: the supplement (board file, sections S1 to
S5 with an 11-item errata list; commit d2a00db) added the missing
basis, corrected 0.1060 and at most 2 items in place, restated
the affected comparisons, and added inventory rows A9 and A10
with the stack's implicit alpha 0.05 stated. Two further errata
are flagged in S5 without verdicts moving: the CAL-1 fit split
reads 105 in the board against the 210-item calib split in math
audit 1, and the CAL-1 cost 0.2899 was computed from the
uncorrected ECE (0.2895 against the stored-file value).

### 9.3 A headline AUC differs from its stored files by one unit in the fourth decimal

Mechanism: the autopsy's MMFakeBench validation AUC is recorded
as 0.9303. Recomputed from the stored probabilities by two exact
methods, it is exactly 16279/17500 = 0.93022857, which rounds to
0.9302 under any standard rounding. The candidate provenance,
stated as candidate only: averaging the four per-class AUCs
after rounding each to 4 decimals gives 0.93025, which rounds
half-up to 0.9303; an unrounded-score pass could also land a unit
higher, and the two cannot be distinguished from this VM. This
is failure 6.5's species at the reporting layer: a quantity
passed through a rounding step that its last digit does not
survive (Goldberg 1991, canonical reference). Instance: autopsy
errata, 2026-11-29 (finding 1c7c7d6c's companion); the recompute
is math_audits/auc_recompute.py. Blast radius: none on verdicts;
the 0.70 line and the empty stretch (0.5437 to 0.8372) are
untouched by 0.0001, and the other three autopsy values
recompute exactly (0.5160, 0.5164, 0.8372).
Fixes: (a) APPLIED under the standing convention: recorded values
are never edited; the autopsy carries a dated errata naming the
exact recompute, and 0.9302 is the value to claim from the
stored files.

### 9.4 The same fit is recorded with two different split sizes

Mechanism: the board file gives the CAL-1 temperature fit as run
on 105 items in two places; math audit 1's variable table gives
the fit as run on the 210-item calibration split, from the run's
own calibration.json. The 105 figure is the tune partition size
used elsewhere in the record, carried into the wrong sentence.
Instance: board supplement S5, flagged, not edited in place.
Blast radius: no number derived from the split size moves, and
the board's CAL-1 argument does not rest on it; the failure is
that two of today's own files disagree about a checkable fact,
which is the kind of disagreement a hostile reader finds first.
Fixes: (a) APPLIED as a flag: the supplement records the
discrepancy with its source on each side. Correcting the board's
two sentences to 210 is OPEN only in the trivial sense that the
supplement chose flagging over editing; the fact itself is
settled by calibration.json.

---

## Priority order: the three failures whose fixes change the most downstream numbers

**1. Failure 6.1, the tempered-fit and raw-apply space mismatch.**
It restates every fitted-arm number in the study: six L0 fitted
reads, both collapse grades, the band's collapse edge, the
fitting-cost ledger's largest rows, the census's Stage B counts,
the Amendment 16 delta, and two of the bake-off's evidence notes.
The measurement half of the fix is already applied (the tempered
rescoring). The cheapest sufficient remaining fix is the
convention decision in its conversion form: adopt the raw
equivalents (Stage B 0.5015 and 0.5006; Arm W 0.8483 and 0.0134)
as the fitted thresholds in the two fit files, a four-number edit
with no re-judging and no scorer change, after which the stored
thresholds and the scorers agree by construction and every
fitted-arm read is the specified rule's read. The alternative
form (tempering inside the scorers) is the same rule at more
code cost. OPEN: the choice itself is the owner's or the board's.

**2. Failure 3.1, the loss that never trains ordering.** Every
NewsCLIPpings and VERITE number in the study is downstream of
this one: the AUC absence is what makes the margins compress
(4.4), the gate fire on everything (7.5), the fits sit on chance
surfaces (6.3), and the race's win bar rest on 14 items (7.8).
The cheapest sufficient fix is already registered and needs no
new design: run the ranking fix's arms at the next hub session
(pairwise logistic on the choice-logit contrast, matched soft_ce
control, AUC read first against the 0.70 line), with the queued
permutation test ahead of it as the cheap discriminator between
ranking masked and ranking absent. REGISTERED, not yet run.

**3. Failure 4.1, the five unnamed probability paths.** Both of
the day's largest disputes (6.1 and 9.1) are this failure
surfacing, and every probability quoted in paper two is exposed
until its path is named. The cheapest sufficient fix costs no
compute at all: stamp each stored prediction file's provenance
with its path (P1 to P5) and score variable, and enforce the
citation rule the audits already stated, no quoted probability
without its path named. The inventory half is APPLIED (the
teardown's Part 1.3); the stamping is OPEN as a work item and
should land before any paper-two drafting.

---

## References

Corpus-held items are marked [corpus]. Everything else is a
canonical reference: author, year, and venue as standardly
cited, with the specific claim it supports stated beside it;
details not re-verified in this pass, per the owner's citation
discipline. No page numbers, DOIs, or quotations are given for
any entry.

**Math side**

- Gneiting, T. and Raftery, A. E. (2007). Strictly proper
  scoring rules, prediction, and estimation. Journal of the
  American Statistical Association. Supports failure 3.1:
  strict properness means the expected score is uniquely
  optimized by the true distribution for the forecast at hand;
  it is a property of each item's forecast and imposes no
  constraint on the ordering of scores across items. Canonical
  reference, details not re-verified in this pass. The study's
  own model record touches the same machinery: the LAYA-Vision
  extraction records soft cross-entropy plus a strictly proper
  scoring rule as the library's native objective [corpus:
  extractions/laya-vision.md].
- Hanley, J. A. and McNeil, B. J. (1982). The meaning and use
  of the area under a receiver operating characteristic (ROC)
  curve. Radiology. Supports failures 3.1 and 7.8: the AUC
  equals the probability that a randomly chosen positive case
  is ranked above a randomly chosen negative case, which makes
  it a pairwise statistic over cross-class pairs and sets its
  sensitivity to the small class's size. Canonical reference,
  details not re-verified in this pass.
- Bradley, R. A. and Terry, M. E. (1952). Rank analysis of
  incomplete block designs: I. The method of paired
  comparisons. Biometrika. Supports failure 3.1's fix: the
  paired-comparison model in which the probability that one
  item outranks another is a logistic function of the
  difference of their strengths, the form the pairwise logistic
  loss trains. Canonical reference, details not re-verified in
  this pass.
- Burges, C. et al. (2005). Learning to rank using gradient
  descent. Proceedings of ICML. Supports failure 3.1's fix:
  RankNet, the pairwise cross-entropy over item pairs whose
  gradient acts directly on score differences between items,
  the term a per-item loss does not contain. Canonical
  reference, details not re-verified in this pass. The corpus's
  adjacent evidence is RLCD (ICLR 2024), the corpus's one true
  pairwise training paper, whose transferable lesson is pair
  construction by construction [corpus: extractions/rlcd.md].
- Guo, C., Pleiss, G., Sun, Y. and Weinberger, K. Q. (2017). On
  calibration of modern neural networks. Proceedings of ICML.
  Supports failures 6.1 and 6.6: temperature scaling divides
  the logits by a single positive parameter fitted on held-out
  data; it changes the probability scale (and therefore the
  meaning of any cutoff stated in that scale) while leaving
  each item's argmax and ordering unchanged. Canonical
  reference, details not re-verified in this pass.
- Naeini, M. P., Cooper, G. F. and Hauskrecht, M. (2015).
  Obtaining well calibrated probabilities using Bayesian
  binning. Proceedings of AAAI. Supports failure 5.5: estimates
  of calibration error depend on how probability bins are
  formed, so the binning scheme is part of the estimator and
  two schemes need not agree. Canonical reference, details not
  re-verified in this pass.
- El-Yaniv, R. and Wiener, Y. (2010). On the foundations of
  noise-free selective classification. Journal of Machine
  Learning Research. Supports failures 5.2, 6.7 and stage 7's
  framing: a selective classifier is characterized by its
  risk-coverage tradeoff, delivered risk at delivered coverage,
  and the two quantities are meaningless quoted apart.
  Canonical reference, details not re-verified in this pass.
- Geifman, Y. and El-Yaniv, R. (2017). Selective classification
  for deep neural networks. Advances in Neural Information
  Processing Systems. Supports failures 5.2 and 6.7: selective
  risk and coverage carried to deep networks, with a stated
  target risk as the quantity a selective rule is built and
  judged against, the leg 3 structure this study applies to
  rivals and has not yet adopted for itself. Canonical
  reference, details not re-verified in this pass.

**Physics side: information and numerical layers**

- Shannon, C. E. (1948). A mathematical theory of
  communication. Bell System Technical Journal. Supports
  failure 4.4: entropy as the measure of a distribution's
  uncertainty; a distribution within 0.00001 of the 1-bit
  maximum carries near-zero information about its own outcome,
  which is the produced probe scores' measured state.
  Canonical reference, details not re-verified in this pass.
- Cover, T. M. and Thomas, J. A. (2006). Elements of
  information theory, 2nd edition, Wiley. Supports failures
  5.3 and 6.3: the data processing inequality, that no
  processing of a signal can increase the information it
  carries about its source; fitting on a chance-level surface
  and resampling a stored read are both processing, and
  neither can add label information that the underlying scores
  do not contain. Canonical reference, details not
  re-verified in this pass.
- Landauer, R. (1961). Irreversibility and heat generation in
  the computing process. IBM Journal of Research and
  Development. Supports failure 8.2 in one narrow framing
  only: information is physical, borne by the state of a
  physical system, so a checkpoint existing only as one pod's
  state is destroyed with that state; the principle is cited
  for the physical-carrier point, not for any energy accounting
  of this pipeline. Canonical reference, details not
  re-verified in this pass.
- Goldberg, D. (1991). What every computer scientist should
  know about floating-point arithmetic. ACM Computing Surveys.
  Supports failures 6.5, 7.1 and 9.3: decimal rounding changes
  quantities, most sharply at discontinuities and at
  tolerances written below a quantity's own quantum; a stored
  4-decimal value is a different number from the computed one,
  and at a step edge or a sub-quantum tolerance the difference
  is the result. Canonical reference, details not re-verified
  in this pass.
- Peng, R. D. (2011). Reproducible research in computational
  science. Science. Supports failures 8.1 and 8.4: a
  computational result is reproducible when its code and data
  are available with it; a number archived without the outputs
  that produced it cannot be checked, only cited. Canonical
  reference, details not re-verified in this pass.
- Sandve, G. K., Nekrutenko, A., Taylor, J. and Hovig, E.
  (2013). Ten simple rules for reproducible computational
  research. PLOS Computational Biology. Supports failures 8.1
  and 8.4: track how every result was produced, archive the
  exact code and inputs behind each number, and keep the
  provenance with the result; the receipt-only numbers and the
  missing AUC code path are the two rules' local violations.
  Canonical reference, details not re-verified in this pass.

Failures carrying no citation, deliberately: the staging and
environment failures of stages 1 and 2 (their mechanisms are
operational, and no paper is needed to establish that a missing
file is missing), the search-wall and flat-ridge fits of
failures 6.2 and 6.4 (properties of this study's own search
procedure, established by recomputation), the band and gate
construction failures 7.2, 7.4, 7.5, 7.6, 7.7 and 7.9
(established by the study's own record and audits), and the
recording failures 9.2 and 9.4 (internal inconsistencies,
settled by the files themselves).
