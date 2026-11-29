# Final review of the whole LAYA situation, 2026-11-23

Closing review of the entire case, v1 through the uplift
session. Every item below was verified against artifacts on
disk or a live read taken during this review. Summaries in
the reviewed files were not trusted; the numbers were
recomputed or re-read.

## Verdict

**Yes, with exceptions.**

The situation is as reported to the owner in every material
particular. The study results, the final record, the final
paper, and the review trail all check out against their
artifacts. The exceptions are small and none of them touches
a result or a claim: about nine cents of balance drift that
the record does not itemise, two documents whose figures went
stale after they were written (the full-split price note and
the funding email draft), and status lag on two open-list
items. Each exception is named in section 7.

## 1. The study

**V1.** The grid, the winner (full arm, soft_ce, 735 steps,
tune macro-F1 0.7389), the test scored exactly once
(macro-F1 0.6020 against a 0.2037 baseline), and the verdicts
H1 met, H4 met, H5 met as registered with the CAL-1
qualification, H2 and H3 not met, all stand as the record
states. The leakage ceiling of 0.9150 and the metadata ban
are carried in the record and the paper.

**V2 probe.** Stage A and Stage B stand as audited: the
scorer defect was real, the audit reproduced both tables
through one code path, and the corrected cross-stage delta
is +0.0500 with its interval across zero. The Stage B
headline is a pristine collapse under abstention accounting.
The drill-down verdicts under the corrected registered rule
stand: W0 on NewsCLIPpings and on VERITE, the battery not
admissible on MMFakeBench confirmation items. G12's
corrected verdict (raw gain leg fails for every variant,
W1 at -0.1533) matches g12_screen_result.json. Arm W shows
no reliable headline effect under either threshold view.
G10 is resolved honestly: the fact-check-inclusion question
is untested, because zero fact-check passages reached the
probe evidence, and the record says so.

**Uplift session (Amendments 14 to 16).** All three result
files exist in v2_probe/uplift/ and the record's section 5.4
reproduces them faithfully.

- VERITE full set: BASE 0.3526, TRANSFER 0.3586, ADAPTED
  0.4725 with the inflated-by-construction caveat printed
  wherever the table is used, EVIDENCE held-out only at
  0.325 with coverage 200 of 1,001 and no silent mixing.
  Held-out subsets reproduce the registered track exactly.
- Scale probe: 10,040 train items, headline 0.0467 against
  Stage A P0 at 0.4300, paired delta -0.3833 with interval
  [-0.4433, -0.3267], accuracy including uncertain at chance
  (0.5000 against 0.5133), 274 of 300 items uncertain. The
  verdict stands: the NewsCLIPpings null is not a data-size
  artifact, and it hardens at five times the v1 scale.
- Stage B tune read: P1A labels all 100 tune items pristine;
  including uncertain, P0 is ahead (0.55 against 0.50). The
  last analysis gap is closed.
- The truncated ADAPTED checkpoint incident and its exact
  reproduction by retraining (200 of 200 held-out labels,
  training receipt to full float precision) are recorded as
  a provenance entry in section 5.4.

**Amendment 17 (full split).** Verified as claimed:
registered in DESIGN.md before any training, prepared in
v2_probe/fullsplit_run/ (item build of 70,635 train items,
train and score scripts, price, run plan), and unrun. The
directory holds no checkpoint, no prediction file, and no
training log. Its funding status is stated precisely in
section 4 below.

## 2. The record

LAYA_FINAL_RECORD.md (1,295 lines, section 5.4 present) is
internally consistent with the artifacts at every point
checked. The claims list still reads 7 survive and 7 died,
and the uplift results were absorbed correctly: claim 2 now
carries the scale-probe hardening, and no surviving claim
depends on a number the uplift session contradicted. The
open-items list names only genuinely open items: Amendment
17 at its funding gate, the untested fact-check question,
the unverified rlcd identity, the rank-32 collapse
mechanism, and one competitor figure with an unverified
split. No resolved item still sits in the gaps accounting.

## 3. The paper

Paper v0.5.0 is final, and the finality is real.

- Tag paper-v0.5.0 exists locally and on the remote
  (commit dbf3199); the working tree is clean and the
  notebook commit on top of it (3892ebb) is also pushed.
- The PDF at finals/paper/versions/v0.5.0/paper.pdf has
  36 pages.
- verify_draft.py was re-run in this review: GATE PASS,
  0 warnings, 49 cited keys resolve, 1,368 numeric literals
  traced to 561 sourced allowlist entries.
- The scale-probe passage carries the Amendment 15 numbers
  exactly as in scale_probe_results.json (0.0467, -0.3833,
  interval [-0.4433, -0.3267], 274 of 300, 0.5000 against
  0.5133, 10,040 items). No SLOT marker and no pending
  language remain in the text.
- The defense audit's two OPEN items are genuinely closed.
  O1 (the empty probe slot) is closed by the filled passage
  above. O2 (the near-tie counts missing from the record)
  is closed: the 21 BASE and 24 TRANSFER label disagreements
  of 1,001, with their margin bounds, now sit in record
  section 5.4.

## 4. The money, end to end

Live read during this review (pod.py whoami, spend rate
$0 per hour, no pod running): **final balance $3.2084.**

| Phase | Start | Spend | End | Check |
| --- | --- | --- | --- | --- |
| Funded in total | | | $19.83 in | two tranches, see below |
| V1 main run | $9.7725 | about $6.83 | $12.9967 | closes within the bracketed mid-run credit of about $10.05 |
| V2 early pods | $12.9967 | $4.3093 by balance drop | $8.6874 | itemised approximations sum to about $4.39, see exceptions |
| V2 probe phase | $8.6874 | $3.3391 | $5.3483 | exact |
| Gap to uplift deploy | $5.3483 | $0.0295 | $5.3188 | not itemised, see exceptions |
| Uplift session | $5.3188 | $2.0483 | $3.2705 | exact |
| After termination | $3.2705 | $0.0621 | $3.2084 live | drift, see exceptions |

Total spent against the $19.83 funded: $16.6216 by the live
balance. The phase table accounts for all of it to within
$0.0033 of rounding in the v1 bracketed credit. No dollar is
missing. Three small amounts are identified by the balance
chain but not itemised in the record: the $0.0295 drop
between the probe close and the uplift deploy, the $0.0621
drop after the uplift pod terminated, and about $0.08 of
rounding inside the early-pod itemisation, which overstates
that phase's drop and cancels against the balance reads.

**Full-split funding position, stated exactly.** The
registered gate (Amendment 17) is a balance of $40.00, the
top of the priced all-in range of $20 to $40 (expected case
about $28). The live balance is $3.2084. **The exact top-up
to the gate is $36.79.** A lesser point exists in the price
note: a $28.00 balance (top-up $24.79) funds the expected
case under the smoke rule, as a reported funding decision,
not as the gate as registered.

## 5. The review trail and the final rating

The trail is consistent with the final state. BOARD_RATING
gave 6.5 on the record alone. The corrected
BOARD_RATING_UPLIFT no longer contains the three defects the
critical check found: change 5 is reframed to about five
times scale with reduced null credit, change 6 is fenced
behind a registered replication amendment that has not been
sought, and change 7 is priced on the records basis.
BOARD_CRITICAL_CHECK (yes with fixes, 0 blockers) had all
its fixes applied and verified. BOARD_RERATING gave 6.6,
with the paper and the GPU outcomes still outstanding at
its writing. PAPER_DEFENSE_AUDIT graded 39 attacks: 34
defended, 5 thin and fixed in v0.4.1, 2 open and now closed
(section 3 above).

**Final rating of the whole case, same six axes, same mean
rule:**

| Axis | Score | Basis |
| --- | --- | --- |
| Soundness | 8 | The record survives hostile recomputation; the full-set reads landed with their construction caveats, so the conditional 8.5 is not earned. The two original deductions stand. |
| Novelty | 7 | The two contributions, the abstention-accounting standard and the warnings section, are now named in a real paper, in its abstract, introduction, and body. |
| Results | 5 | The probe landed null. Under the corrected plan's own rule, a null at this scale earns no Results credit. The one win keeps its constraint profile. |
| Honesty | 9 | Held. The self-correction pattern repeated through the uplift session, including a checkpoint incident disclosed in the record itself. The recurrence still caps the axis. |
| Clarity | 7.5 | The merged paper exists, is final, carries the figures, and passed a 39-attack defense audit. This is the credit the uplift plan itself assigned to the built paper. |
| Significance | 6.5 | The paper-built step in the corrected plan. The null probe holds significance here rather than raising it, as the corrected change 5 states. |

**Overall: 7.2 out of 10** (43 / 6), up from 6.6 at the
re-rating and 6.5 at the first rating. The earlier
projection for this branch said about 7.0; the extra two
tenths are the Clarity credit the plan assigned to the
finished paper, now that the paper is in fact finished.

**Venue reads.** Capstone and SARD: strong accept, now
backed by a final, defense-audited 36-page paper instead of
a record alone. IEEE and Scopus tier: a credible submission
to an evaluation or limitations workshop, or a mid-tier
conference in the same area, once an 8 to 10 page version is
cut in the venue's format. That cut version does not exist
yet. A main-track methods venue remains a weak reject on
the same grounds as before: two of three benchmarks null,
and the evidence programme null under strict scoring.

## 6. The open list, verified one by one

- **Notebook fold-in: DONE.** Commit 3892ebb (2026-11-23
  18:10 ET) appended Part II to the executed notebook: 28
  cells, 63 to 91, covering the probe and Amendments 14 to
  16, each cell tracing to the record. The standing todo
  still listed this as pending when this review began; the
  work itself is done and pushed.
- **Presenter walkthrough: DONE.** The file was refreshed
  2026-11-23. Its two remaining bracketed PENDING mentions
  are retrospective prose stating that the slots were
  filled; no live marker remains.
- **Drive sync of the notebook: OPEN, unverified.** No sync
  receipt exists on disk. The repo notebook is current and
  pushed; whether the Drive Research file carries Part II
  cannot be confirmed from local artifacts.
- **Professor Krishna email: OPEN, draft only.** The draft
  exists at Email-Draft-Professor-Krishna-GPU-Funding.md,
  addressed to the professor, unsent. Two figures in it went
  stale after writing (section 7) and it must be corrected
  before any send. Its ask of about $37 still matches the
  true top-up of $36.79.
- **V1 close-out formal report (agent 5dad2d8b): OPEN.** No
  standalone report file exists anywhere in the workspace.
  The underlying evidence does: final_results_bundle.json
  and the money ledger sit in mainrun_artifacts, and the
  record's sections 2 and 8 carry the substance. The formal
  report document itself was never produced.
- **Fusion chain: BLOCKED, as reported.** No prediction
  file from Harika or Ananya exists anywhere in the project
  trees. Nothing has landed.
- **SARD, December 11, 2026: PARTLY READY.** The accepted
  abstract and the final paper are in hand. No poster file
  exists anywhere in the workspace: the poster is not
  started. The demo Space exists and is public
  (RafiulHaiderbro/laya-misinfo-demo, last modified
  2026-11-23 04:04 UTC) and serves the v1 packs as the
  record claims; it carries nothing from Part II.
- **Hugging Face repos: DONE.** Both winner repositories
  exist and are public (laya-vision-fullft-mmfakebench and
  laya-vision-fullft-newsclippings), verified through the
  Hugging Face API during this review.
- **Full-split run (Amendment 17): BLOCKED on funding, as
  reported.** Registered, prepared, unrun. Top-up to the
  gate: $36.79 against the live balance.
- **Change 6 (second-seed replication): NOT SOUGHT.** It
  remains fenced behind a registered amendment requiring
  the owner's explicit approval as a registration change.
  The test set remains closed, scored exactly once.

## 7. Exceptions and small inconsistencies

1. **Balance drift after termination, $0.0621.** The record
   closes the uplift session at $3.2705 with the spend rate
   confirmed at $0 per hour. The rate is indeed $0 now, and
   no pod is running, but the live balance is $3.2084. A
   small charge settled after the final read. The record's
   final balance is the session's own closing read, not the
   account's current state.
2. **Inter-session drop, $0.0295.** The probe phase closed
   at $5.3483; the uplift session deployed at $5.3188. The
   record reports both figures without naming the difference.
3. **Early-pod itemisation rounds high, about $0.08.** The
   three approximate burns (about $3.05, $1.20, about $0.14)
   sum to more than the true balance drop of $4.3093 for
   that span. The chain closes from the balance reads; the
   itemisation is approximate in the direction of
   overstatement.
4. **PRICE.md is stale.** The full-split price note still
   describes the uplift session as running and quotes an
   expected top-up of $38.96 from a projected settled
   balance of about $1.04. The session settled far higher.
   The exact top-up today is $36.79 (section 4). Anyone
   reading PRICE.md alone would overstate the ask by about
   $2.17.
5. **The funding email draft is stale in two figures.** It
   says the paper is 35 pages; the final paper is 36. It
   says $3.27 remains and about $16.56 is spent; against the
   live balance, $3.21 remains and $16.62 is spent. Both
   errors trace to the same post-termination drift as
   exception 1, plus the page added by the probe fold-in.
   The draft is unsent, so nothing wrong has left the
   building, but it cannot be sent as written.
6. **Status lag on the notebook item.** The standing todo
   reported the notebook fold-in as pending after the work
   had already landed and been pushed. Reporting lag, not
   missing work, and the same pattern this study has flagged
   in itself before.
7. **The demo Space predates Part II.** Its last
   modification is 2026-11-23 04:04 UTC, before the probe
   closed. Nothing in the record overstates this; the
   record claims only the v1 packs for the Space, and that
   claim is accurate. It is listed here because SARD
   preparation will have to touch the Space, and its
   current state could be misread as current.

Nothing else inconsistent, overstated, or quietly
unfinished was found. In particular: no number in the
paper or the record failed to trace to its artifact at any
point checked, the test set was scored exactly once, and
every verdict in the record rests on its own run's reads.

*End of final review. Written 2026-11-23. Reviewed files
were not edited; the only live actions taken were the
RunPod balance read and the verify_draft.py re-run, both
read-only.*
