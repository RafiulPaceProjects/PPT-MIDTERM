# Final plan for today, 2026-11-29 (v2, refined)

Swarm review and the running order for Rafiul's last research
day. Plain words. This v2 folds in the critical check filed
beside it (FINAL_PLAN_CRITIQUE_2026-11-29.md); every change
is marked (refined: critique item N). The window: about
1:00 PM to 6:52 PM ET.
One A100 on the NRP hub, one operator, about 5.5 working
hours. The server dies at about 6:52 PM; everything below is
ordered so the most valuable work lands first and nothing
half-done is load-bearing. Cost: $0. The MMFakeBench test set
is closed forever; today reads validation, tune, held-out,
and frozen stored predictions only.

## Part 1. The swarm review: where the study stands

What is solid, IEEE-grade:

- Registered protocols were followed and the registrations
  survive, with three amendments filed today before any
  affected output exists, listed here so the claim is
  checkable: the Run 2 fit-set amendment (item 2 of the
  critique), the W1 base-provenance amendment (item 3),
  and the stageb_calib_fit.json recreation, which is a
  fitted artifact and is labelled as one (item 6).
  (refined: critique item 11) The three Colab PRDs (loop
  test, sufficiency race, W1 retrain) are board-passed
  with their legs, wordings, and fit sets fixed before
  any output exists.
- Every headline number in the aggregate traces to the final
  record. The money closes exactly: funded $19.83, spent
  $16.6216, balance $3.2084.
- Negatives are reported in the open: H2 and H3 not met;
  H5: the registered calibration claim held on its own
  split and failed on transfer (the fitted temperature
  worsened held-out ECE from 0.1056 to 0.3955), and both
  halves are reported, with the split-half repair always
  stated as fitted and read inside one distribution
  (refined: critique items 12 and 6); the corrected V2
  evidence delta is +0.0500 with an interval crossing zero,
  and the inflated VERITE full-set 0.4725 always carries its
  inflation note.
- The study caught its own errors and recorded them: the
  scorer audit overturned the large evidence win, the
  truncated checkpoint was repaired by exact retrain, the
  Amendment 15 scale probe hardened the NewsCLIPpings null
  instead of hiding it.
- Reproducibility is real: checkpoints carry hashes, weights
  travel in verified chunks, every research-brain write is
  read back, the paper verifies clean at v0.5.0, 36 pages.
- The final review stands at 7.2 of 10, YES WITH EXCEPTIONS.
  SARD read: strong accept. Paper two has a registered lead
  hypothesis (H-A) that survived a board review in revised
  form, with margins, a coverage floor, and two named deaths.

What is not yet IEEE-grade, named plainly:

- Three registered tests have never run: the loop test
  (H-H), the sufficiency race (N5), the W1 retrain. A
  registered test left unrun is the largest open gap.
- The MMFakeBench Phase 3 AUC is DISPUTED: stored 0.8730,
  recomputed 0.8775, mechanism unidentified. It stays
  flagged, never cited as settled.
- Two figures are UNVERIFIABLE and must never be cited: the
  winner validation macro-F1 0.7571 and the Phase 3 ECE
  0.0421.
- The dual human check of extraction fields 16 to 25 and
  33 to 36 is still owed. It needs human eyes, not a model.
- Fact-check inclusion in probe evidence is UNTESTED: the
  probe evidence holds zero fact-check passages.
- Two amendments gate Runs 2 and 3 (see Part 2).
  (refined: critique items 2 and 3)
- The outward half of H-A (rivals' per-item outputs) has not
  been acquired. The acquisition window has not opened.

## Part 2. List A: run today on the A100, in order

### 1:00 to 1:15 PM. Desk, before any GPU step

- Register the loop mechanism companion (dream 3, G4, avenue
  0c6f4097) in research-brain: pass-2 lift split by whether
  pass 1's two forms disagreed or agreed but stayed
  uncertain. It only counts if registered before Run 1 runs.
  After 1:15 this item expires worthless, so it goes first.
  The registration carries a disclosure line: the grouping
  was designed after pass-1 outputs existed inside the
  study and before any pass-2 output existed, so the split
  is a registered mechanism read, not a confirmatory test
  of the grouping. (refined: critique item 5)

### 1:00 to 1:40 PM. Move the bundle into the hub

- Copy the Colab inputs into the hub home: code files, the
  five data files, the three built jsonl files, checkpoint
  companion files, and the scale_probe and stageb weights
  from their verified Drive chunks. Stagea winner comes
  from its Hugging Face repo.
- Recreate stageb_calib_fit.json in the work folder with the
  docstring values (pair_only 0.5456, evidence 0.52). It
  exists nowhere in the bundle; Run 1's import needs it.
  The recreated file carries a provenance header inside
  it: fitted values, their source, today's date, and the
  words "not a registered artifact." Every read that
  depends on THR_B is labelled fitted wherever it is
  reported. (refined: critique item 6)
- Run the notebook Setup cells and the inputs gate: all 12
  items must pass, and the probe and tune images must be at
  their image_path locations (300 probe, 204 tune).
- Gate: if the inputs gate fails, fix the bundle, do not
  improvise a run. The 5 GB home is the tight edge; keep
  only what Run 1 needs resident first.

### 1:40 to 3:10 PM. Run 1, the loop test (H-H)

- Inputs: ready, pending the bundle move above. Primary
  model: scale_probe checkpoint. Frozen 300 probe items.
- First the pass-1 reproduction gate: headline 0.0467,
  including-uncertain 0.5000, uncertain 274, falsified
  headline 0.0811, inside the PRD tolerances. Outside
  tolerance, the run stops; nothing proceeds on a
  mismatched pass 1. The runtime is the NRP hub A100,
  not the PRD's registered Colab; that change is recorded
  in the run log as an environment amendment before the
  run starts. The gate gets one attempt per runtime per
  day: a failed gate is reported as a failed gate, with
  the runtime named as a suspect, and a second attempt on
  a different runtime needs a board note filed before it
  runs. Retrying runtimes until pass 1 matches is
  gate-shopping, and it is banned by name.
  (refined: critique item 4)
- Then pass 2, loop-all arm (the primary read), then the
  disagreement-gated arm, then the secondary checkpoint
  reads, descriptive only.
- Registered legs, all four must pass: uncertain below 137;
  headline above 0.0467 with its paired resampling interval
  above pass 1; including-uncertain at or above 0.5000;
  falsified headline at or above 0.0811. Strong form:
  pass-2 headline at or above Stage A P0's 0.4300.
- What changes the claims: SUPPORTED gives paper two a
  performance result on this checkpoint and this probe;
  the mechanism reading belongs to the G4 companion alone
  and is reported as its split, not assumed from the
  verdict. (refined: critique item 5) GATED-ONLY narrows the
  claim to a gated loop and hands the gate choice to
  Run 2. NOT SUPPORTED is reported in the PRD's own
  falsifier words, and no paper number changes.
- Checkpoints: keeper saves every 30 minutes, verified by
  size and hash. A dead session resumes, never restarts.

### 3:10 to 3:50 PM. Run 3, the W1 retrain

- Gate, the base-provenance amendment: the PRD bans
  substitute bases, and the study log records the original
  base as the public thaitea laya-vision repo at the
  recorded commit, hash matching. The gate rests on that
  recorded evidence alone: the log line, the sha256 match
  to the repo revision, the config match, and the exact
  trainable count below. Rafiul's word is recorded as the
  decision to accept that evidence, not as part of the
  evidence. The PRD's ban is amended in writing before
  the run to say what it meant: no base other than the
  recorded one. The output is called "recipe-recovered
  from the recorded base" everywhere downstream, and the
  loss-masking audit's re-gate carries the caveat that
  base identity rests on one log line and a hash.
  (refined: critique item 3) Without the amendment filed,
  Run 3 does not start and this block goes to List B desk
  work.
- Run: base identity gate first (config match, trainable
  count exactly 114,728,323, exactly 980 train records),
  30-step timing projection, then the 245-step train on
  the study's own train_mmf.py, unmodified.
- Verify: finished checkpoint 804,696,880 bytes, 416
  tensors, header-checked, copied out and hash-verified.
  Tune smoke read inside the registered band (macro-F1
  within 0.05 of 0.6533) or the checkpoint is labelled
  SUSPECT and the audit does not proceed on it.
- What it changes: nothing in the paper. It unblocks the
  loss-masking audit, whose W1 checkpoint exists nowhere.

### 3:50 to 5:20 PM. Run 2, the sufficiency race (N5)

- Hard dependency: Run 1 must be complete. The race reads
  the loop run's pass-1 verdicts. No loop outputs, no race.
- Gate, the fit-set amendment: the built tune carve holds 204
  items; the PRD registers 200. Picking a 200 subset would
  invent a selection rule. The honest options: register
  all 204 as the carve (an amendment, recorded before the
  run), or the race waits. The recommendation stands: all
  204, amended in the open. The amendment is filed in
  research-brain before any race output exists and states
  what existed when: carve built 2026-11-27, mismatch
  found in bundle assembly, no race output yet. The race
  also reports a sensitivity read: trigger 3 refit on
  the 204 minus the last 4 items by item-ID order, a
  mechanical rule named in the amendment, labelled
  descriptive; if the win flips under that refit, the
  verdict is reported as fit-set-sensitive.
  (refined: critique item 2)
- Run: sufficiency question asked verbatim as registered,
  tune pass-1 read, representation extraction, logistic
  probe fit on the carve only and frozen before any probe
  score, then race scoring on the 300 probe items.
  Stated in advance: trigger 3 is the only fitted
  contestant in the race, so a fitted win is the expected
  direction; its tune-set AUC is reported beside its
  probe AUC so the fit's optimism is visible in the same
  table. (refined: critique item 6)
- Registered reads: sufficiency wins the typed race only
  if its AUC beats disagreement with the paired resampling
  interval clear of zero and matched-coverage accuracy at
  or above the disagreement trigger across the 0.25 to
  0.75 band. The probe winning makes the claim geometric,
  not typed. A tie leaves the disagreement trigger
  standing and the sufficiency claim not supported.
- What changes the claims: a sufficiency win plus a loop
  result composes into paper two's mechanism claim
  (sufficiency gates the loop). Any other outcome is
  reported as the negative it is.

### 5:20 to 6:00 PM. Loss-masking audit, if W1 landed

- Only if Run 3 delivered a verified, in-band checkpoint:
  re-run the audit's step 0 gate, then step 1 under its
  own PRD. If W1 is SUSPECT or missing, this block is
  desk work from List B instead, and the audit stays
  blocked with its reason recorded.

## Part 3. List B: check today at the desk, no GPU

These run in parallel with List A, on stored predictions
and released outputs. Each is $0. One rule binds every
stratified read below, fixed before any counts are seen:
every cell prints its n, and no cell under 30 items
carries a claim; such cells are descriptive only and are
marked as such. (refined: critique item 8) Every read
filed today carries the line "registered after X existed,
before Y existed," naming both. (refined: critique item 10)

1. **L0, LAYA's own three legs. Now a gate, not a
   parallel check.** Restate the study's own
   arms in the three-leg format on all three benchmarks
   from stored predictions. First step: assemble the
   per-item verdicts already on disk. What it settles:
   whether the H-A instrument detects the two known
   collapses (Stage B pristine, Arm W mirror) where the
   pattern is known to exist. It also runs a negative
   control named in advance: at least one arm known not
   to have collapsed (Stage A P0), on which the
   instrument must not fire; an instrument that fires on
   everything detects nothing. Part 7's outward wording
   stays provisional until L0 passes both directions.
   If it cannot, the instrument
   is repaired before any outward claim.
   (refined: critique item 1)
2. **Acquisition census for H-A.** Freeze the named-system
   list as of the hypothesis date, 2026-11-26 (record
   section 2.4 plus the review's comparator set), with a
   one-line inclusion reason per system published inside
   the census itself, and record, per system, what is
   released: verdicts only, scores, votes, evidence. Any
   later change to the list voids the recoverability
   prediction instead of editing it. Stated plainly in
   the census: leg-2 recoverability is a claim about
   release practice, not evidence about rivals'
   abstention. (refined: critique item 7) First step: the census
   table itself. What it settles: the recoverability
   denominator, and whether the coverage floor (three
   systems, two benchmarks) is reachable at all.
3. **Per-class restatement, own-systems read (dream 3,
   G1).** Leg 1 read per verdict class on LAYA's own
   stored outputs, against a randomized-score baseline.
   First step: per-class decided fractions from the probe
   and held-out prediction files. What it settles: whether
   the aggregate 2-point margin hides class-concentrated
   abstention in the one system fully in hand. Labelled
   descriptive; the classes are thin.
4. **Abstention reason census, first step (dream 3, G5).**
   Split LAYA's own abstentions by evidence state: absent,
   wrong-entity, fluent but misleading, other. The
   labeller is named in advance; if the labels are
   model-made, a hand-checked subsample of at least 30
   items reports agreement beside the census, or the
   census is published as unvalidated.
   (refined: critique item 8) First step:
   the reason counts beside the decided fraction on the
   probe arms. What it settles: whether the split reports
   anything the decided fraction does not, or comes out
   degenerate and closes.
5. **Independence discount, L0 read (dream 3, G2).**
   Effective independent vote count for LAYA's own
   per-question outputs. First step: the count from the
   stored per-question reads. What it settles: whether
   the discount measures anything on the system in hand
   before it is proposed for rivals.
6. **Scorer provenance checklist (dream 3, G8 residue).**
   Every load-bearing threshold in the scoring path exists
   as a versioned artifact, not prose. First step: the
   stageb_calib_fit.json gap, closed by the List A bundle
   move, checked off the list. What it settles: no future
   run imports a number that lives only in a docstring.
7. **Firing-conditional delivery, own read (dream 3, G3).**
   Leg 3 delivery read in bands of firing rate beside the
   unconditional read, on LAYA's own gate scores. First
   step: the banded table from stored scores. What it
   settles: whether the two reads ever disagree on the
   system in hand.

## Part 4. List C: cannot run today, with the reason

Grouped; nothing here is dropped, each waits on its named
blocker.

- Similarity audit (both shortlisted legs, NewsCLIPpings
  and VERITE): needs the one approved network window. The
  CLIP encoder download is incomplete and the probe
  images were streamed, never stored. If the hub's
  internet egress tests open, this reason must be
  re-checked in the open, not silently retired.
- Full-split NewsCLIPpings run (Amendment 17): needs days
  of compute or the hub Jobs route with namespace access
  that does not exist yet. Registered and unrun; the
  record says so.
- S1, calibration expiry under drift: calendar-bound. It
  needs one-day-drifted evidence and the same network
  window. Today cannot supply a day of drift.
- H-A outward legs L1 and L2: the acquisition window has
  not opened. No rival per-item outputs are in hand, and
  author requests carry a logged deadline that today
  cannot meet. List B item 2 is today's honest share.
- The sliced trigger race (D2, and dream 2's four-arm E1):
  separate registrations that ride on Run 2's verdict.
  They do not run on the pooled race's day.
- Seed variance, routes A and B: Rafiul has not chosen.
  Route A needs a registration before any run; route B is
  validation-only. Neither is assumed.
- The two flagged hypothesis changes (escalation leg,
  leg 3 provenance condition): unmerged until Rafiul
  orders a board review of the changes themselves.
- Dual human check of extraction fields: needs Rafiul's
  or a teammate's eyes. Not delegable to a model.
- Fusion chain (Harika text, Ananya image, Rafiul paired):
  no teammate prediction files exist.
- CRAVE confusion-matrix verification: owed before any N1
  provenance PRD. Desk-sized, but it queues behind List B.
- REFORM and From Laya to Vega re-fetches; SIEVES
  full-text read: owed clean-up reads, queued behind
  List B, none load-bearing today.
- MAD-Sherlock direct table read; AgentM3D split: owed
  before any comparison; their numbers stay quarantined.
- avenues.dataset normalisation: housekeeping. Per-dataset
  counts need text parsing until it is fixed.

## Part 5. What today closes, and what it cannot

Closes, if List A lands: the largest IEEE gap. The loop
test and the sufficiency race stop being registered-but-
unrun and become results, positive or negative. The W1
checkpoint exists again, verified, and the loss-masking
audit's gate can be honestly re-run. The mechanism
companion (G4) is registered before its run, which is the
only day it ever could be. List B gives H-A its instrument
check and its frozen denominator.

Cannot close today: the disputed Phase 3 AUC (its
mechanism is unidentified, and no run today touches it);
the two unverifiable figures (they stay flagged, by
design); the human dual check; the outward acquisition;
the full-split run; the drift study. The plan does not
pretend otherwise, and the close-out records each as
still open, with its reason. Two more disclosures belong
here. A second-seed or second-checkpoint replication of
the loop result is still owed, not optional; today's
loop read is single-checkpoint and single-pass, and is
labelled that way wherever it is reported.
(refined: critique item 5) And the H-A instrument's
validation today is inward (L0 with its negative
control); a true outward validation waits on the
acquisition window, and Part 7's claim is worded to
match that. (refined: critique item 1)

## Part 6. Close-out, 6:00 to 6:52 PM

1. Every result from Runs 1 to 3 written into
   research-brain and read back: run rows, findings,
   numbers_registry entries, the G4 registration, the
   List B reads. A write without read-back is reported
   as failed, not assumed.
2. Run outputs pulled off the hub before it dies:
   results JSONs, pass-2 predictions, the W1 checkpoint
   verified by size and hash at its destination. Nothing
   of value may exist only inside the dying session.
3. Commits under swarm/ pushed: run logs, results, this
   plan's outcome notes. Git clean and in sync is the
   checked end state.
4. The aggregate file updated with today's numbers, each
   traced to its results file, the open list shortened
   only where a run actually landed.
5. Final summary to Rafiul in this chat, plain words:
   what ran, what each result was, what stays open and
   why, and the money line ($0 spent today).

## Part 7. The novelty statement

After today, run or not, this study holds one thing none
of the 152 papers read in this study's review has
published (the review's extractions are model-drafted,
with the dual human check still owed, and the claim is
scoped to that read): a registered, board-reviewed
inside the study accounting that reads any system's headline
gain in three numbers, decided fraction, lost-correct
count, and delivered risk, and marks what cannot be
recovered instead of estimating it. The outward half of
that claim stays provisional until L0, its inward
validation with a negative control, has passed.
(refined: critique items 9 and 1) If the loop test
lands, it adds the mechanism, read by the G4 companion's
split and no wider: one typed second pass that
carries its own first-pass probabilities as state, tested
under that same accounting, on one checkpoint and one
probe where the first
pass decides almost nothing. (refined: critique item 5)
Together they say the thing
paper two exists to say: in this field, a gain is not a
number, it is a number plus what the system refused to
decide, and both halves can be measured. The programme
is two papers: this systems paper, final at v0.5.0, and
the methods paper, H-A with H-H as its mechanism test.
The avenue shelf behind them is that programme's audit
trail, not a submission list. (refined: critique item 10)
