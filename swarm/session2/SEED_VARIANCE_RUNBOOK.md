# Session 2: Seed Variance Runbook

Step by step instructions for whoever runs the seed variance
run in the JupyterHub pod. The registration governs:
`swarm/session2/SEED_VARIANCE_REGISTRATION.md`. If this
runbook and the registration differ, the registration wins
and the difference is written in the runlog. Cost $0. The
MMFakeBench test set is closed: no step in this runbook
reads it, and no outcome of any step makes reading it
allowed.

## Step 0. Spawn the pod

Pick the same configuration Session 1 ran with:

- 1 GPU, type A100 (Session 1 verified an A100-SXM4-80GB).
- 4 cores.
- 32 GB memory.
- The PyTorch image.

Note on sources: the A100 pick and the Session 1 stack are
verified in `swarm/pod_capture_2026-11-29/POD_CAPTURE_2026-11-29.md`
and `swarm/mistakes.md`. The 4-core pick is the configuration
handed to this runbook; it was not found stated in the files
checked, so the runlog records the picks actually made at
spawn, and any difference from the list above is a named
deviation, not a silent one.

Health gate, before any setup work: list the device and run
one real CUDA tensor operation. A pod whose GPU is wedged at
the driver level is terminated and respawned, never worked
around. This is the standing lesson from the v2 judging phase
(`LAYA_FINAL_RECORD.md` section 6).

Note the pod limit stated at spawn and write it in the
runlog. Plan the whole session inside it, with the capture
(Step 7) starting no later than 30 minutes before that limit.

## Step 1. Install the stack, exact versions

Install and then verify by printing the versions in the pod:

- torch 2.14.1+cu130
- transformers 5.19.0
- torchvision 0.29.1+cu130
- torchaudio 2.11.0+cu130

The torch and transformers pair is the study's recorded
stack (`swarm/reviewer_response_2026-11-29/reviewer_m4/BUNDLE_MANIFEST.md`;
`swarm/pod_capture_2026-11-29/POD_CAPTURE_2026-11-29.md`).
The matching torchvision and torchaudio versions are
recorded with it in
`swarm/math_audits/PIPELINE_PHYSICS_FAILURES_AND_FIXES_2026-11-29.md`.
Do not let any version float. A version that will not install
at the exact value above stops the session; report it, do
not substitute a near version. The study has already lost a
pod cycle to a floated version (see `swarm/mistakes.md`).

Write the four printed versions into the runlog before
anything trains. They also go into each run's receipt
(Step 5).

## Step 2. Checkpoint identity prerequisite, fail closed

Before any training or judging, stage the pulled winner
checkpoint file and check its identity against the expected
hash on record:

- Expected file size: 804,696,880 bytes.
- Expected sha256, full value:
  9009d385f2fbc37f5309b71367be57aff008435fb381dcd66e64de88cce0146c
- The hash begins 9009d385 and its recorded prefix in the
  gate report is 9009d385f2fbc37f.

Compute the sha256 from the staged file itself. Never trust
a hash string printed in a report; the study has recorded
digit transpositions in report-printed hashes, while file
sizes and hashes computed from files verified
(`swarm/pod_capture_2026-11-29/POD_CAPTURE_2026-11-29.md`).

What this hash is, stated plainly so nobody over-reads the
check: on file, this is the hash of stagea_winner, the v1
NewsCLIPpings winner checkpoint, kept in
`swarm/loss-masking-audit/STEP0_GATE_REPORT.md` and
`swarm/colab/INPUTS_MANIFEST.md`. The study's E1 addendum
uses it as the expected hash for a pulled winner file
(`swarm/REVISION_RESOLUTION_PLAN_2026-11-29.md`, reviewer
requirement 2). So:

- On a match: identity is established for that file as the
  recorded stagea_winner copy, and the E1-style winner file
  check passes. Write the computed hash in the runlog.
- On a mismatch, or if no comparison can be made: do not
  train on it, do not judge it as the winner. Report the
  file as a candidate reconstruction and stop this step.
  The repository name alone establishes nothing.
- Restoration needs more than a match: the checkpoint must
  also load cleanly, with its configuration confirmed,
  before anything is read from it.

Separately, stage the training base and check it: the base
is thaitea/laya-vision at revision
f2fe3c12cb6d04c59d8a190250bf3fb40fc828dc
(`LAYA_FINAL_RECORD.md` section 1). After the full arm is
set trainable, the trainable parameter count must equal
114,728,323 exactly. Any mismatch stops the run.

## Step 3. Roster and input gates, fail closed

Before training, verify and write in the runlog:

- The training roster holds 490 items and builds 980
  records, both question forms per item. Write the roster
  file name and its sha256, computed from the file.
  Named ambiguity, from the registration section 8: no file
  checked names the winner's own roster file directly, so
  this gate verifies counts and hash, and the result is
  reported as counts-verified, name not verified in files.
- The tune roster holds 105 items, 210 records.
- The calibration split is present but untouched by this
  run. The test split is not staged, not opened, not read.
- The sha256 of every input file the runs will consume.
  These hashes go into each receipt in Step 5.

## Step 4. Runlog decision lines, written first

Open the runlog and write these decision lines BEFORE the
first training step. A line written after its event does
not count.

1. spawn: the picks actually made (GPU, cores, memory,
   image), the pod limit stated at spawn, and the capture
   deadline set 30 minutes before it.
2. stack: the four printed versions from Step 1.
3. identity: the Step 2 computed hash, the expected hash,
   and the words match or mismatch, plus the base revision
   and the trainable count from Step 2.
4. roster: the Step 3 counts, file names, and hashes.
5. recipe: one line restating the frozen recipe: full arm,
   soft_ce, vision tower frozen, 735 steps, batch 8,
   lr_encoder 1e-5, lr_head 1e-3, temperature 1.0, and the
   words: only the seed changes.
6. reads: the exact item files for the allowed reads
   (tune; validation; and the probe item file for the
   choice-score AUC read, named with its sha256, or the
   words: probe read skipped, roster not named, per the
   registration section 8 item 3).
7. closed: one line stating the MMFakeBench test set is
   closed and will not be read under any outcome.

Then one line per checkpoint, per finished run, and per
read, as they happen.

## Step 5. The two seed runs, in order

Run seed 1 first, then seed 2. Do not run them in parallel
and do not change the order based on how seed 1 lands.

For each seed, in order:

1. Train the frozen recipe of Step 4 line 5 with that seed
   and no other change: 735 steps at batch 8, 5,880 samples
   seen, from the Step 2 base.
2. Keeper step, straight after training: save the
   checkpoint, copy it out of the training folder, and
   verify the copy where it sits: size (expected
   804,696,880 bytes, 416 tensors) and sha256 computed from
   the file. Write both in the runlog. A checkpoint that
   fails this check is reported as not kept, and the copy
   is retried once; a second failure is reported as a
   failure, never as success.
3. Judge the tune split only (Step 6) before starting the
   next seed, so a pod cut still leaves one complete seed
   behind it.
4. Write the receipt, result.json, beside the checkpoint,
   recording: steps 735, batch_size 8, samples_seen 5880,
   the seed, the library commit, the torch and
   transformers versions from Step 1, and the sha256 of
   every input file consumed (Step 3). A receipt missing
   any of these is incomplete, and the run is reported as
   receipt-incomplete wherever it is cited.

Timing guide, estimate only: the ranking registration
priced 245 steps at about 8 minutes in this pod class, so
plan roughly 25 to 40 minutes of training per seed, plus
judging. The estimate does not change any rule above; the
capture deadline in Step 4 line 1 governs.

## Step 6. The validation reads

For each seed checkpoint, and only from written per-item
files:

1. Judge the 105 tune items. Write every per-item
   prediction to a durable file. Score tune macro-F1 from
   that file, and only from it. Write the value and the
   file name in the runlog.
2. Choice-score AUC reads: compute the macro one-vs-rest
   AUC of the choice probabilities by the autopsy code
   path (`swarm/math_audits/why_mmf_won_compute.py`
   definitions), on the validation set, and on the probe
   item file named in Step 4 line 6 if one was named.
   Each AUC is computed from a written per-item score
   file, named in the runlog beside its value and its
   item count.
3. No other read. No calibration read, no test read, no
   re-judge under changed settings. A settings dispute is
   a new registration, not a rerun.

When both seeds are read, compute the spread exactly as
the registration section 6 defines it: the three tune
macro-F1 values (seed 0 recorded at 0.7389, seed 1, seed
2), the range, and the sample standard deviation, and the
plain statement of whether the winner margin of 0.0202 is
larger than, comparable to, or smaller than the spread,
with the one observed seed gap of 0.0069 stated beside it.

## Step 7. Capture list, pulled before the pod ends

Start the capture no later than the deadline in Step 4
line 1. Nothing this run produces may exist only on the
pod. Pull each item by name, and for each one record its
size and a sha256 computed from the pulled file on this
machine after the pull. Report any item that does not
come off; do not report the capture as complete while an
item is missing.

Capture list:

- runlog (the runlog file written from Step 4 on)
- seed 1 checkpoint: model.safetensors (expected
  804,696,880 bytes) plus its companion files (config and
  processor files as saved with it)
- seed 1 receipt: result.json
- seed 1 tune per-item predictions file
- seed 1 per-item score files for each AUC read, with the
  AUC table
- seed 2 checkpoint: model.safetensors (expected
  804,696,880 bytes) plus its companion files
- seed 2 receipt: result.json
- seed 2 tune per-item predictions file
- seed 2 per-item score files for each AUC read, with the
  AUC table
- the spread summary: one file holding the three tune
  macro-F1 values, the range, the sample standard
  deviation, and the plain comparison statement of Step 6
- the runner scripts, exactly as executed
- the training and judging logs for both seeds

If a seed checkpoint is too large to pull in one file,
split it into parts, hash the whole file before splitting
and each part after, and record the part sizes in the
runlog, as was done for the W1 checkpoint in Session 1
(`swarm/pod_capture_2026-11-29/POD_CAPTURE_2026-11-29.md`).
Concatenation must reproduce the recorded whole-file hash;
verify that on this machine after the pull, not in the pod
alone.

## Step 8. Close out

Write the final runlog lines: which seeds completed, which
reads were taken, the spread values, the capture result
item by item, and every deviation named during the session.
Report the outcome to the paper exactly as the
registration section 9 provides: the spread goes into the
short paper's selection section whichever way it lands,
including a partial or failed run, reported as such.
