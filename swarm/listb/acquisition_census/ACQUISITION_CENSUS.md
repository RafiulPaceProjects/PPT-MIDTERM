# Acquisition census for the final hypothesis, 2026-11-29

List B desk test 2 of 4. Desk work only, $0, from the study's own
files. Nothing was fetched from the web in this pass.

## What this census is

The final hypothesis (FINAL_HYPOTHESIS_2026-11-26.md, revised form
v2) predicts that recoverability is partial: leg 1 recoverable for
under 100 percent of the frozen named-system list, and leg 2 for
under 50 percent, because almost no rival releases a no-abstention
read. This census freezes that list, records what each system
releases, and states the two rates against the frozen denominator
as a prediction check. It is not a result. The acquisition window
has not opened, and no system's per-item outputs are in hand.

The three legs, as registered: leg 1, the system's decided
fraction sits within 2 points of its comparator's on the same
split. Leg 2, its lost-correct count against its own
no-abstention read is under 1 percent of items. Leg 3, where it
states a target risk, its delivered selective risk meets that
target inside its paired resampling interval. Under rule R2 of
the hypothesis, a leg that cannot be computed from released
outputs is marked not recoverable; it counts toward the
recoverability rate only, never toward survival or failure.

Release type is a first-class field in this census (board finding
fad41f9e: release type bounds every restatement leg; per-class
splits need released per-item verdicts, firing-conditional
delivery needs released gate scores, reason splits need released
evidence sets).

## The frozen list

Frozen as of the hypothesis date, 2026-11-26, from the two
sources the hypothesis names: record section 2.4
(LAYA_FINAL_RECORD.md) plus the literature review's comparator
set, closed against the papers' own tables on 2026-11-24
(PAPER_RECHECK_2026-11-24.md, comparator section). Eight systems.
Any later change to this list voids the recoverability
prediction instead of editing it.

| # | System | Benchmark | Inclusion reason |
| --- | --- | --- | --- |
| 1 | GPT-4V, standard prompting | MMFakeBench | Record 2.4: the 0.488 test row on the fully specified protocol. Comparator set: mismatch 1 closed, 0.510 is validation, 0.488 is test. |
| 2 | MMD-Agent (GPT-4V inside the benchmark paper's agent framework) | MMFakeBench | Record 2.4: 0.615 test, the only fully specified protocol system above this study. Comparator set: its 0.616 and 0.621 are validation values, test 0.615 and 0.610. |
| 3 | SCPO | MMFakeBench | Record 2.4: 0.573 under Top-1 extraction. Comparator set: mismatch 2 closed, 0.661 is the Recall extraction row, a different decision rule. |
| 4 | DeceptionDecoded (Seeing Through Deception) | MMFakeBench | Record 2.4: the system reporting 0.5866 with its split then unverified. Comparator set: mismatch 3 closed, 0.5866 is the validation split on a binary task. |
| 5 | REFORM | MMFakeBench | Comparator set: closed in the 2026-11-24 recheck, 74.9 F1 on validation and 74.1 on test, zero-shot binary detection F1. |
| 6 | MERIT | MMFakeBench | Comparator set: closed in the 2026-11-24 recheck, 81.65 is binary F1 on validation; its test figure uses a 5,000 item subsample. |
| 7 | Fine-tuned CLIP (the NewsCLIPpings benchmark paper's own reference) | NewsCLIPpings | Record 2.4: 66.1, the published fine-tuned reference, trained on the full 71,072 item train split. |
| 8 | LAMAR | VERITE | Record 2.4: 54.9, the published best on VERITE multiclass, trained for the task. |

Outside the frozen list, by the freezing rule and not by merit:
MM-VeriAgent, T2Agent, AgentM3D, SNIFFER, LRQ-FACT, and the
system in "Fact or Fake?" all appear in the competitive landscape
synthesis (COMPETITIVE_LANDSCAPE_2026-11-22.md) but in neither
frozen source, so they are not in the denominator. LAYA itself is
not in the list: this study's own arms are the L0 instrument
check, not part of the outward census.

## The census table

Release facts come only from the study's 37-field extractions
(~/workspace/misinfo_run/extractions/), field 32 (availability)
and fields 20 and 24 (decision rule and abstention) for each
system. Where the files record no per-item release, the release
type is marked unknown rather than guessed. "Obtainable in one
window" is marked not established for every system: code or data
repositories are channels the window would use, but no file in
the study records a released per-item output set for any system,
so obtainability is what the window itself would settle.

| # | System | Release type (per-item) | What the files record as released | Obtainable in one window | Leg 1 | Leg 2 | Leg 3 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | GPT-4V, standard prompting | Unknown; no per-item release recorded | Aggregate tables in the benchmark paper; benchmark and project page released (mmfakebench.md, field 32) | Not established | Not recoverable | Not recoverable | Not recoverable |
| 2 | MMD-Agent | Unknown; no per-item release recorded | Project page as the benchmark and code release channel (mmd-agent.md, field 32) | Not established | Not recoverable | Not recoverable | Not recoverable |
| 3 | SCPO | Unknown; no per-item release recorded | Nothing stated in the main paper: no code, data, or weights link printed (scpo.md, field 32) | Not established | Not recoverable | Not recoverable | Not recoverable |
| 4 | DeceptionDecoded | Unknown; no per-item release recorded | Data and code on GitHub for its own benchmark; final creation prompts withheld (deceptiondecoded.md, field 32) | Not established | Not recoverable | Not recoverable | Not recoverable |
| 5 | REFORM | Unknown; no per-item release recorded | Code on GitHub; its ROM data is controlled release only, DUA-gated, pipeline withheld (reform.md, fields 27 and 32) | Not established | Not recoverable | Not recoverable | Not recoverable |
| 6 | MERIT | Unknown; no per-item release recorded | Not stated: no availability statement and no repository link; module prompts printed in an appendix (merit.md, field 32) | Not established | Not recoverable | Not recoverable | Not recoverable |
| 7 | Fine-tuned CLIP | Unknown; no per-item release recorded | The NewsCLIPpings dataset is public on GitHub (newsclippings.md, field 32); the reference model is the benchmark paper's own | Not established | Not recoverable | Not recoverable | Not recoverable |
| 8 | LAMAR | Unknown; no per-item release recorded | Code public on GitHub; generative prompts available on request under a research licence (lamar.md, field 32) | Not established | Not recoverable | Not recoverable | Not recoverable |

## Why each leg reads as it does

Leg 1. A decided fraction can be computed only from per-item
verdicts, and no per-item verdicts are recorded as released for
any system on the list. Six of the eight systems do have their
decided fraction pinned at 1.0 by a stated protocol, recorded in
their extractions: no abstention in evaluation, every item
scored, and on the MMFakeBench paper's rows, unparseable answers
scored as a pseudo choice and counted incorrect, not dropped
(systems 1, 2, 4, 5, 7, 8). That is a design fact stated in
prose, not a computation from released outputs, so under rule
R2 the leg is still marked not recoverable for those six, with
the design fact standing beside the mark. Two systems are not
pinned even by prose: SCPO's paper does not state how
unparseable responses are scored under its LLM parsing, so its
dropped-item accounting cannot be verified (scpo.md, field 33);
MERIT's test read silently halves the test set to a 5,000 item
stratified subsample (merit.md, field 33), so a decided fraction
on the full split cannot be formed from what is released.

Leg 2. No system on the list is recorded as releasing a
no-abstention read, a pre-abstention verdict, or per-item
forced-choice scores, which are the only released forms the leg
can be computed from. For the six protocol-pinned systems the
lost-correct count is zero by construction, because the single
stated read is the only read; that, too, is a design fact, not a
computation from released outputs, and the leg is marked not
recoverable with the fact recorded. Stated plainly, as plan v2
requires: leg-2 recoverability is a claim about release
practice, not evidence about rivals' abstention.

Leg 3. Not recoverable for all eight, and the leg's premise is
absent: no system on the frozen list is recorded as stating a
target risk at all, so there is no stated target for a delivery
check to test, whatever outputs the window later obtains.

## The prediction check

Frozen denominator: 8 systems, 3 benchmarks.

- Leg 1 recoverable: 0 of 8, which is 0 percent. The hypothesis
  predicts under 100 percent. On documented releases, the
  prediction holds.
- Leg 2 recoverable: 0 of 8, which is 0 percent. The hypothesis
  predicts under 50 percent. On documented releases, the
  prediction holds.
- Leg 3 recoverable: 0 of 8, with no stated target risk anywhere
  on the list. The hypothesis makes no rate prediction for
  leg 3.

This is a prediction check on release practice as recorded in
the study's files on 2026-11-29, not a result. Three cautions
travel with it. First, the rates read at their floor because no
per-item release is documented for any system; a single system
whose per-item verdicts surface inside the window moves leg 1
off the floor, and the check would need restating against the
same frozen list. Second, on current files the frozen list
contains no system with a documented abstention mechanism at
all, so the low rates describe forced-choice release practice
across the list; they are not evidence that any rival hides
abstention. Third, the coverage floor inside the hypothesis
(at least three external systems across at least two benchmarks
obtainable in one window, kill condition K2) cannot be settled
by this desk pass: the list names eight systems across three
benchmarks, but obtainability of per-item outputs is
established for none of them. Whether the floor is reachable is
what the acquisition window itself settles.

## Sources inside the study

FINAL_HYPOTHESIS_2026-11-26.md (legs, rules R2 and R6, kill
condition K2); FINAL_PLAN_2026-11-29_v2.md (List B item 2 and
critique item 7); LAYA_FINAL_RECORD.md section 2.4;
PAPER_RECHECK_2026-11-24.md (comparator closures);
extractions/mmfakebench.md, extractions/mmd-agent.md,
extractions/scpo.md, extractions/deceptiondecoded.md,
extractions/reform.md, extractions/merit.md,
extractions/newsclippings.md, extractions/lamar.md (fields 20,
24, 32, 33); research-brain finding fad41f9e (release type as a
first-class field).
