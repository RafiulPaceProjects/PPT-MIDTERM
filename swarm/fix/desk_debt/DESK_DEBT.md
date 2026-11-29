# Desk debt cleared: six dream items at first-step scope

FIX E, 2026-11-29. Stored outputs only, this machine, $0.
Named by the dream debt sweep (swarm_tests/fix/dream_debt/
DREAM_DEBT.md) as the six remaining $0 desk items from deep
dreams 1 to 4. Each item is done at the scope the sweep named,
no larger. Computation: desk_debt.py beside this file, through
the audited code path (v2_probe/audit_scorer.py); the gated
mode rebuild is the one verified field by field in the
stratified reads, and the pooled read below reproduces it
exactly (204 decided, 93 wrong, 0.4559) before any scoped
count was taken. Every cell prints its n. A selective-risk
cell whose decided base is under 30 items is marked
descriptive only and carries no claim.

## 1. X2, context-scoped guarantee read (avenue 0570c22b): DONE

The Stage A gated mode's delivered selective risk, pooled
0.4559 (93 wrong of 204 decided, 300 items), read again scoped
by the two context fields the stored outputs carry: the
evidence stratum of the item's frozen set (binding,
corroboration only, or none) and the item's outlet.

By evidence stratum:

| Stratum | Items (n) | Decided (n) | Wrong (n) | Delivered selective risk |
|---|---|---|---|---|
| Binding evidence present | 73 | 48 | 18 | 0.3750 |
| Corroboration only | 120 | 68 | 32 | 0.4706 |
| No evidence set | 107 | 88 | 43 | 0.4886 |
| Pooled | 300 | 204 | 93 | 0.4559 |

By outlet:

| Outlet | Items (n) | Decided (n) | Wrong (n) | Delivered selective risk |
|---|---|---|---|---|
| BBC | 49 | 35 | 20 | 0.5714 |
| Guardian | 140 | 93 | 39 | 0.4194 |
| USA Today | 69 | 50 | 23 | 0.4600 |
| Washington Post | 42 | 26 | 11 | 0.4231 (descriptive only: decided base 26, under the floor) |

Headline: the pooled number hides a real spread. Delivery is
best exactly where the gate had binding evidence to work with
(0.3750) and worst where the item carried no evidence at all
(0.4886), a spread of 0.114 across evidence strata, and 0.152
across outlets (BBC highest at 0.5714, Guardian lowest at
0.4194). The guarantee, such as it is, is context-scoped in
fact: the same mode, the same day, the same thresholds, and
the delivered risk moves by context. This is the zero-time
half of what X2 was designed to show; the avenue's larger
form, fitting the temperature in one context and reading
delivery in the other, remains open and is not claimed here.

## 2. X3, coherence census on stored per-question outputs (avenue a568fc2b): DONE

For every stored arm, two counts over the frozen 300 probe:
items where the choice form's implied probability of fake
(the falsified entry of its probability vector) and the
screen's P(Fake) sit on opposite sides of 0.5, and items
where either form's probability vector fails to sum to 1
within a tolerance of 0.001. Items with a form exactly on
0.5 are counted separately as on the line.

| File and arm | n | Opposite sides | Share | On the line | Sum violations |
|---|---|---|---|---|---|
| Stage A P0 | 300 | 40 | 0.1333 | 7 | 0 |
| Stage A P1A | 300 | 54 | 0.1800 | 9 | 0 |
| Stage A P2A | 300 | 54 | 0.1800 | 9 | 0 |
| Stage A P1B | 300 | 79 | 0.2633 | 12 | 0 |
| Stage B P0 | 300 | 133 | 0.4433 | 10 | 0 |
| Stage B P1A | 300 | 238 | 0.7933 | 16 | 0 |
| Stage B P2A | 300 | 238 | 0.7933 | 16 | 0 |
| Stage B P1B | 300 | 230 | 0.7667 | 20 | 0 |
| Arm W P0 | 300 | 16 | 0.0533 | 1 | 0 |
| Arm W P1A | 300 | 29 | 0.0967 | 1 | 0 |
| Scale probe P0 | 300 | 272 | 0.9067 | 11 | 0 |

No probability vector in any stored file breaks the sum
rule (the largest deviation from 1 is 0.0 at stored
precision), and no stored probability sits outside 0 to 1.
The incoherence in this study is not malformed vectors; it
is the two forms disagreeing about which side of the line
the item is on. That disagreement is mild on Arm W (0.05 to
0.10), moderate on Stage A (0.13 to 0.26), heavy on Stage B
(0.44 to 0.79), and near total on the scale probe checkpoint
(0.9067), which is the same fact the audited verdict reads
as abstention: the scale probe leaves 274 of 300 items
uncertain because its two forms contradict each other on
272. The census grade for LAYA's own arms, in the dream 4
pattern, is therefore a disagreement grade, and it orders
the checkpoints exactly as their known behaviour does.

## 3. X4, independence under drift (avenue 792b1f9d): REGISTRATION DRAFTED

Draft only, filed in research-brain marked DRAFT. Nothing
run. Text:

PRD draft: Independence under drift. Slug:
independence-drift. Status: DRAFT registration, written
2026-11-29 before any drifted output exists. Not
board-passed. Avenue 792b1f9d (deep dream 4, X4).

Question. G2's L0 read reports the effective independent
vote count of LAYA's per-question panel on frozen snapshot
evidence. Does that count fall when the same items are
re-judged on evidence re-retrieved one day later, while the
panel's headline agreement rate holds?

Baselines, from the snapshot read (CENSUS_INDEPENDENCE.md,
finding e9460a1d). Two nominal votes carry 1.20 to 1.95
effective votes across the stored arms (Arm W about 1.2,
Stage A evidence arms 1.448, scale probe 1.953). The
re-judging noise floor is 2.1 to 2.4 percent (the record's
figure for repeat judging of identical inputs).

Split. The frozen 300-item NewsCLIPpings probe (validation
split, probe_items.jsonl), identical items in both halves.
Snapshot half: the stored outputs in preds_stageA_300.jsonl,
preds_stageB_300.jsonl, preds_wiki_300.jsonl and
uplift/preds_scale_probe_300.jsonl. Drift half: the same
items re-judged once, on evidence re-retrieved one day after
the snapshot retrieval, inside the one network window H-C
and S1 already need. HARD RULE: the MMFakeBench test set is
closed; nothing here touches it.

Protocol. The effective-vote computation is G2's own code
(census_independence/analyze.py), unchanged. Thresholds
THR_A (0.5 / 0.5) for Stage A, Arm W and the scale probe;
THR_B for Stage B, labelled fitted wherever reported.
Paired per item: snapshot effective count, drifted effective
count, snapshot agreement, drifted agreement, per arm.

Success. On at least one arm, the effective count falls by
more than the noise floor while that arm's headline
agreement rate moves by no more than the floor. Reading:
agreement under drift is then evidence about the shared
evidence set, not about the claim, and every panel
restatement under the final hypothesis inherits the caveat.

Failure. The effective count holds inside the noise floor
under drift on every arm: the avenue's own kill condition,
the panel's independence is a property of the heads, and
G2's static read stands as the whole result. If the drift
half cannot be obtained inside the window, this registration
lapses back to open and the avenue is not scored either way.

Budget. $0 to register. The drift half rides the existing
window and asks for no new approval and no new spend beyond
the window's own cap.

## 4. X5, expiry ledger (avenue 29c8a8ac): REGISTRATION DRAFTED

Draft only, filed in research-brain marked DRAFT. Nothing
run. The draft has two parts: the fitted-number inventory
the ledger is built over, and the joint registration text.

### The fitted numbers that exist, their fit folds, their read distributions

| Fitted number | Value | Fitted on | Read on |
|---|---|---|---|
| Stage B screen threshold, pair-only | 0.5456 | Stage B calib slice, 100 items, official train split carve (fit_calib.py on preds_calib_stageb.jsonl) | Frozen 300 probe, Stage B arms (THR_B, labelled fitted) |
| Stage B screen threshold, evidence | 0.52 | Same slice, evidence form, 100 items | Same |
| Stage B screen temperature, pair-only | 0.0328 | Same slice | Same |
| Stage B screen temperature, evidence | 0.03 | Same slice | Same |
| Arm W screen threshold, pair-only | 0.5849 | Arm W calib slice, 100 items (fit_wiki_calib.py, same algorithm) | Frozen 300 probe, wiki arms |
| Arm W screen threshold, evidence | 0.2981 | Same slice, evidence form, 100 items | Same |
| Arm W screen temperature, both forms | 5.02 | Same slices | Same |
| V1 winner choice temperature (CAL-1) | 8.4214 | Reserved MMFakeBench calib split | MMFakeBench validation: ECE 0.1056 raw, 0.3955 with the fitted temperature |
| CAL-1 split-half refit temperature | 1.65 | First half of the seed-20261122 validation shuffle | Second half: ECE 0.0994 raw, 0.021 refitted |

Controls that are not fitted and enter the ledger as such:
THR_A (0.5 / 0.5, registered defaults), the EvidenceGate
knob 0.20 (registered), and the v1 non-choice temperatures
of 1.0. Artifact files: v2_probe/stageb_calib_fit.json and
v2_probe/wiki_calib_fit.json, each carrying its fit counts
and fit quality beside the values.

### Joint registration text

PRD draft: The expiry ledger, four layers, one window.
Slug: expiry-ledger. Status: DRAFT registration, written
2026-11-29 before the window opens. Not board-passed.
Avenue 29c8a8ac (deep dream 4, X5), gathering S1, E4
(avenue c585fb03), D4 (avenue fd744bd3) and S2 into one
protocol.

Claim. The four layers of the stack expire independently:
the verdict temperature (layer 1, S1), the evidence set's
stated inclusion coverage (layer 2, E4), the postdating
state of the evidence (layer 3, D4), and the sufficiency
trigger ranking per insufficiency slice (layer 4, S2). A
repair at one layer does not restore the others, and any
single-layer expiry claim overstates the health of the
stack.

Shared design. One item set: the frozen 300-item
NewsCLIPpings probe plus the VERITE held-out 200. One
window: the one-day drift window S1 and H-C already need;
frozen snapshot evidence against evidence re-retrieved one
day later, identical items. HARD RULE: the MMFakeBench test
set is closed; nothing here touches it.

Re-read schedule. At window open, every fitted number in
the inventory above is re-read on the drifted form of its
own read distribution, beside its frozen read, and each
layer reports: frozen read, drifted read, gap against the
2.1 to 2.4 percent re-judging noise floor, and the result of
its registered repair where one exists (the split-half
refit for layer 1, read on the held half only). Layer 3
enters the window already flagged: today's D4 census (item
5 below) finds publication dates on only 23 of the 512
frozen probe passages, so layer 3's drift read is bounded
by what the frozen sets carry.

Success. At least two layers expire at different rates,
each beyond the noise floor: the layers are separate
phenomena and the separate avenues were the wrong grain.

Failure, either of two. The layers expire in lockstep
inside the floor of each other (one shared cause; the
separate avenues were the right grain after all), or fewer
than two layers are readable on identical items, in which
case each unreadable layer closes as a recoverability note
under its own avenue's kill condition and the ledger is not
scored.

Budget. $0 to register. The run rides the S1 and H-C
window; no new approval, no new spend beyond the window's
own cap.

## 5. D4, temporal validity census (avenue fd744bd3): DONE

Step 1 of the avenue, the census on held snapshots. The
question it answers: what would a temporal audit have to
work with?

Item side, complete. All 300 frozen probe items carry an
item date (assembled_probe_repaired.jsonl, item_date),
spanning 2008-11-26 to 2016-10-18: 2008: 3, 2009: 5, 2010:
9, 2011: 13, 2012: 27, 2013: 42, 2014: 68, 2015: 91, 2016:
42. The claim side of the audit is fully dated.

Passage side, thin. The frozen evidence sets (A_headline,
512 passages over 193 non-empty sets) carry a usable
publication date on 23 passages (4.5 percent), in only 15
of the 193 sets; 489 passages are undated. The A_fc block
is identical on this point (23 dated, 489 undated), and the
wider B_headline block is the same shape (54 dated of 793).
Postdated passages in the frozen sets: zero. That zero is
by construction, not by nature: assembly classifies any
passage published after its item's date as hindsight and
excludes it from the frozen blocks. The excluded pool is
visible in the A_audit block, which holds all 34 hindsight
passages the retrieval produced (with 20 dated clean and
487 undated). So the frozen probe evidence was published
after the claim it judges in 0 of its 512 passages, the raw
retrieval had produced 34 such passages, and 95.5 percent
of the frozen passages cannot be placed in time at all.

Reads split by date: none. No stored read in this study
splits any result by item date. The item date is used in
exactly one place, assembly (assemble.py, the hindsight
exclusion); the scoring code and the stored result files
carry no date split.

Consequence for the avenue, stated at census scope only:
step 2 (remove post-claim evidence and re-judge) has
nothing to remove from the frozen sets, and the dated share
(23 of 512) is far under the stated-majority condition the
avenue itself set for step 2. On the frozen probe sets the
temporal audit closes as this census plus a recoverability
note: the postdating leak was excluded upstream, at
assembly, and the remaining temporal question, the undated
95.5 percent, is not answerable from stored outputs.

## 6. E3, evidence hygiene grading (avenue 2aeb4fa5): DONE

The frozen probe evidence sets graded on the hygiene fields
the avenue names, as counts over the 193 non-empty
A_headline sets (512 passages). The outward form of the
gate, grading rival systems from their papers, is not this
step and is not claimed here.

| Hygiene field | Count | Reading |
|---|---|---|
| Passages by source class | primary reporting 407, commentary 78, other 24, repetition 3 (of 512) | Sets with at least one primary-reporting passage: 172 of 193; 21 sets rest on commentary or other alone |
| Fact-check presence | 0 of 512 passages (fact-check domain 0, fact-check of this claim 0, verdict content 0) | The G10 result, restated as a grade: the fact-check leg of the hygiene gate is empty in this study's own evidence |
| Publication date present | 23 of 512 passages (sources: page metadata 17, URL slug 4, time tag 2); 15 of 193 sets hold any dated passage; 178 sets are entirely undated | The temporal hygiene grade is unassignable for most sets, the same thinness item 5 counts |
| Retrieval date present | In the raw retrieval log (evidence_probe.jsonl) every one of the 5,721 rows carries its retrieval timestamp (all 2026-11-23); the frozen assembled passages carry no retrieval date field | Retrieval provenance exists one step upstream of the frozen sets and is dropped at assembly |
| Self-echo | Article echo 0 of 512, same-source exact 0 of 512 | No passage in the frozen sets is the claim's own article coming back as its own evidence |
| Evidence class | Binding 129, corroboration 383 (of 512) | A quarter of the passages carry the binding class the gate's flip policy leans on |

Headline: this study's own evidence passes the hygiene
gate on contamination and self-echo (zero fact-check
passages is a gap of coverage, not of cleanliness; zero
echo), and fails it on dates: a hygiene grade that needs a
publication or retrieval date cannot be assigned to 178 of
193 sets from the frozen artifacts. If the outward gate is
ever run on rivals, the same standard applied to this
study's own sets says the date fields have to be carried
into the frozen evidence, not left in the retrieval log.

## Files

- desk_debt.py: the computation for items 1, 2, 5 and 6.
- desk_debt_results.json: every count behind those items.
- Items 3 and 4 are drafts in this file and in
  research-brain, marked DRAFT; they register designs and
  run nothing.
