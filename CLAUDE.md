# CLAUDE.md: routing for this repository

Read this file first. It routes a fresh reader or agent to the right document for any question about this study. Every path named here was walked and confirmed present on 2026-11-29.

## What this repository is

The LAYA / PaperOrchestra study: Pace Analytics Capstone (Fall 2026, CRN 72369), CS 668 Team 3, multimodal misinformation detection with the LAYA-Vision model on three datasets (MMFakeBench, NewsCLIPpings, VERITE). Paper one (the systems paper) is final and closed. Paper two (the methods paper, an abstention-accounting audit) is in preparation for SARD, December 11, 2026. The `swarm/` tree holds the ongoing audit, dream, and fix work that paper two is built from.

## Map of the tree

- `finals/paper/versions/` : every paper version; the final is `finals/paper/versions/v0.5.0/paper.pdf`.
- `finals/notebook/LAYA_MainRun_Executed.ipynb` : the executed main-run notebook, the capstone final exhibit.
- `finals/code/` : study code as frozen for the finals, including `finals/code/laya_trainer.py`.
- `finals/status/mistakes.md` : the finals-era mistake log; the living copy is `swarm/mistakes.md`.
- `swarm/` : all post-finals work. The rest of this map is inside it.
- `swarm/LAYA_FINAL_RECORD.md` : the master record of the study, 7 claims standing and 7 dead, all headline numbers.
- `swarm/AGGREGATED_RESULTS_2026-11-29.md` : every result verified against the final record on 2026-11-29, no disagreements.
- `swarm/FINAL_REVIEW_2026-11-23.md` : independent final review, rating 7.2 of 10, verdict yes with exceptions.
- `swarm/FINAL_HYPOTHESIS_2026-11-26.md` and `swarm/FINAL_HYPOTHESIS_AMENDMENT_1_2026-11-29.md` : the audit hypothesis and its one amendment (leg 1 graded band, design-pass precondition, clean-by-construction control rule; legs 2 and 3 unchanged).
- `swarm/math_audits/` : the three math audits, the review board with its supplement, the tempered rescoring, the model teardown, the pipeline failure map, and the recompute scripts.
- `swarm/provenance/PATH_MANIFEST.md` : the path and score variable for all 53 stored prediction files (52,135 rows).
- `swarm/prds/` : the run designs (PRDs) for the loop test, the sufficiency race, the W1 retrain, and the blocked audits.
- `swarm/loop-test/COMPANION_REGISTRATION_2026-11-29.md` : the loop mechanism companion registration (arbitration against re-reading).
- `swarm/sufficiency-race/AMENDMENT_204_2026-11-29.md` : the Run 2 fit-set amendment; the governing refit set is the second clarification (items 69749, 69971, 70063, 70549); the first clarification is banner-marked superseded.
- `swarm/ranking-fix/RANKING_FIX_REGISTRATION.md` : the ranking fix registration, with its Gate 2 errata appended.
- `swarm/listb/` : the desk restatement work: L0 restatement, acquisition census, stratified reads, reason census and independence.
- `swarm/fix/` : the fix swarm: leg 2 bake-off, compression and fitting-cost work, gate knob sweep, dream debt.
- `swarm/fix_execution/` : the executed fix ledger and the adopted conventions file.
- `swarm/s1_test/S1_TEST_2026-11-29.md` : the S1 calibration-expiry test, verdict untestable as registered.
- `swarm/DEEP_IDEA_MATH_PHYSICS_2026-11-29.md` : the deep idea (a name that outlived its quantity) with six hypotheses and five desk experiments; its scripts are `swarm/exp_a_tolerance_audit.py` through `swarm/exp_e_fitted_numbers.py` with outputs beside them.
- `swarm/DEEP_DREAM_2026-11-26.md` through `swarm/DEEP_DREAM_5_2026-11-29.md` : the five deep dreams and their surviving avenues, all proposed unless adopted in the amendment above.
- `swarm/DEEP_CHECK_2026-11-29.md` : the deep check of the whole 2026-11-29 record, digit-verified, with its weakenings.
- `swarm/BOARD_NOTE_GATE_TOLERANCE_2026-11-29.md` : the gate tolerance board note and the owner decision recorded in it.
- `swarm/DECISION_CONTROL_2026-11-29.md` : the owner control decision of 2026-11-29 (the arm is the problem).
- `swarm/run_logs/` and `swarm/run-logs/` : the hourly swarm run logs, both directories, oldest naming first.
- `swarm/extractions/` and the per-paper files at the `swarm/` root : the systematic review extractions (37-field form); the protocol is `swarm/SYSTEMATIC_REVIEW_PROTOCOL.md`.
- `swarm/ontology/ONTOLOGY.md` with `swarm/ontology/graph.json` : the literature ontology, 63 nodes; `swarm/dream_graph/graph.json` is the dream graph, 80 nodes.
- `swarm/closeout/MAINRUN_CLOSEOUT.md` : the money and main-run close-out, ledger reconciled.
- `swarm/colab/LAYA_Colab_Runs.ipynb` : the three-run notebook (loop test, sufficiency race, W1 retrain) with the 30-minute checkpoint Keeper.
- `swarm/similarity-audit/BLOCKED_REPORT.md` : the similarity audit, blocked, with its unblock condition.
- `swarm/loss-masking-audit/STEP0_GATE_REPORT.md` : the loss-masking audit gate report and the checkpoint provenance proofs.
- `swarm/mistakes.md` : the living mistake log; every issue lands here the day it is found, with its fix.
- `swarm/consult/REVIEW_FINDINGS_2026-11-29.md` : internal programme-committee review of the whole record (recomputations, instrument repairs, claims against files, grades).
- `swarm/consult/RESEARCH_COMPLETION_ROUTE_2026-11-29.md` : the route to one IEEE-format methods paper: desk fixes F1 to F10, GPU sessions in run order, owner decisions, the agent working model, calendar to SARD.
- `reviews/2026-11-29/` : the external reviews now on file: `REVIEW_AND_REPAIR_PLAN.md` (items R01 to R25), `VERIFICATION_AND_GRADING.md`, `CODE_AND_DATA_FINDINGS.md`. Major-revision verdict; the checklist is M1 to M8 plus five minors.
- `swarm/REVISION_RESOLUTION_PLAN_2026-11-29.md` : the resolution document of record for that checklist: how each M item and minor closes, with what work, in what order, and what evidence.
- `swarm/registrations/` : the E1 tune re-judge registration and the E3 frozen-feature probe registration, both adopted 2026-11-29; the E3 registration carries a dated correction (commit 43cd01e) withdrawing its representation-cap reading.

## Current state

Paper one is FINAL at v0.5.0 (2026-11-23), closed. Its headline: MMFakeBench test macro-F1 0.6020 against a 0.2037 baseline, one test read, test set closed. Full record: `swarm/LAYA_FINAL_RECORD.md`.

Solved ledger, in brief (each item is carried in full in `swarm/LAYA_FINAL_RECORD.md` and `swarm/AGGREGATED_RESULTS_2026-11-29.md`): the MMFakeBench result with verified delta intervals; the Phase 3 score-variable settlement; the fitted-threshold affair, rescored under the specified rule in `swarm/math_audits/TEMPERED_RESCORING_2026-11-29.md`; the validation AUC computation-order question (0.9302 governs claims from stored files, the recorded 0.9303 carries an errata in `swarm/math_audits/WHY_MMF_WON_2026-11-29.md`); the gate tolerance diagnosis (the registered tolerance was 0.99 of one item); the information ledger locating the largest single-stage loss; the provenance census (0 of 53 files named their own path, now remedied by the manifest); the W1 recipe-recovered retrain inside its band; the money ledger.

Unsolved ledger, in brief: NewsCLIPpings ranking is absent (choice-score AUC at chance) with a registered fix not yet run; the loop test (H-H) is resolved, NOT SUPPORTED in both arms, verdict filed in the 2026-11-29 pod capture; the sufficiency race is incomplete (judging pulled, readout unfinished, no verdict) and its rerun waits for the M2 code check in `swarm/REVISION_RESOLUTION_PLAN_2026-11-29.md`; VERITE ranking is absent by misdirection and unmoved; the outward audit stands at 0 of 8 systems recoverable on every leg because no frozen system released per-item outputs. Pointers: `swarm/ranking-fix/RANKING_FIX_REGISTRATION.md`, `swarm/prds/`, `swarm/listb/acquisition_census/ACQUISITION_CENSUS.md`.

## State update 2026-12-01 evening (supersedes stale lines below where they conflict)

GPU Session 1 is COMPLETE (ended 2026-11-30 00:36 ET). Verdicts: E-F done (0 disagreements against the stored loop pass); E1 DONE, tune macro-F1 0.5013, FAILS both recorded numbers (0.7389 claimed, 0.6261 resimulated), accuracy 0.6381 matches the ledger exactly; D0 DONE, Stage A k=4 AUC 0.5857 against a 0.5160 single-pass baseline, below the 0.70 line; E3 and E4 NOT RUN (the frozen membership file never reached the pod; the browser upload route failed twice and is retired, see mistakes record). W1 checkpoint restored on the pod volume and load-verified; its recorded hash in the bundle manifest is a 61-character truncated string, so byte-identity is unprovable and the pod-computed hash is the hash of record. Session outputs sit on the persistent pod volume at /home/jovyan/laya/session1/; the capture to durable storage is still owed and runs through JupyterLab download at the next session. Full record: `swarm/session1/SESSION1_VERDICTS.md` and `~/workspace/misinfo_run/COMPLETE_RESEARCH_STATUS_2026-11-30.md` (repo copy under `swarm/`).

Round 2 referee response is COMPLETE at the desk (2026-11-29): MJ1 clean confirmation AUC 0.8387 [0.8044, 0.8731], the 0.9302 read retired as a held-out anchor; MJ5 PASS under its frozen condition (margin policy excess over random minus 18.51 [minus 26, minus 10]); MJ6 delivered risk 0.3614 [0.3498, 0.3734], printed as an arithmetic comparison only, never as a registered leg 3 verdict (the target was unregistered). The short paper compiles clean at 9 pages with the round-2 changes, the E1 and D0 sentences, and an AI-use disclosure PLACEHOLDER awaiting the owner's wording.

Posters: both SARD posters (text and visual) are rebuilt at the assumed 48 x 36 in with the E1 and D0 slots filled and labelled pod-reported, pull pending; the E-F, E3, and E4 slots carry the print-safe fallback. Print deadline December 2 stands. Size is still an assumption; the confirmation email to Prof. Cha is drafted and unsent.

PAPER DIRECTION, owner order 2026-12-01: the capstone work is now framed as ONE full review paper on multimodal misinformation detection, with the three team tracks as worked case studies and LAYA as the novel part. The novel part is the abstention accounting standard (decided fraction, lost-correct, delivered risk, printed together) plus its checking instrument, NOT a performance lead: MMD-Agent 0.615 stands above LAYA's 0.6020. The colleagues' parts were received 2026-12-01: Harika Etikela's text track (final numbers verified against her own Methods/Results document; Section IV-A of the team draft is drafted and corrected, including the LIAR exception to the agreement signal) and Ananya Ganni's image track (already written as Section IV-B of the team draft). The integration work is committed under `swarm/integration_2026-12-01/`: lane1_ontology_map.md (each track's ontology in one fixed shape, plus the word clashes: confidence, transfer, and evidence each mean three different things), lane2_rating_and_positioning.md (reviewer-style ratings: corpus 8/6/5, text 7/4/7, image 7/6/8, LAYA 6/8/5, with the must-not-carry list), lane3_architecture.md (the unified ontology of four axes: evidence kind, decision form, claim form, transfer kind; the nine-section architecture; the reference merge plan), INTEGRATION_SYNTHESIS_2026-12-01.md (the chair's reading), and poster_research_and_frame.md (evidence-based poster research, eight first principles, and a build FRAME for the team poster). The owner builds the poster himself; the frame is the deliverable, not a build. The paper's one claim: a misinformation score is only as strong as the axis it does not report, so the honest form of a claim is the ontology row printed beside the number.

Open decisions updated 2026-12-01: the AI-use disclosure wording (owner's text, oldest open item on the SARD path); the poster size confirmation email; M8 stays at the narrower Variant B unless the owner directs otherwise; the dual human check's cheapest route is the narrowed F10 pass over the 8 census systems in one teammate session; Session 2 seed variance stays Route B (validation only), run after December 11; the Amendment 17 full-split run stays blocked on the NRP Jobs token route, packet prepared.

## Standing rules

- The MMFakeBench test set is closed. It was scored exactly once. Any new test read needs a registered amendment first; the clean routes are drafted in `swarm/SEED_VARIANCE_ROUTES_DRAFT_2026-11-24.md`.
- Recorded values are never edited. A disagreement is carried as a dated errata appended to the file, with the original standing.
- A write counts only after a read-back confirms it landed. This applies to the research brain, to git, and to pod captures.
- Paired resampling is the decision device for deltas (decide only when its interval excludes the comparator); the method is never named by its common one-word name in study prose.
- Fitted-arm rows are cited at their tempered rescored values, never at the recorded applied-rule values. The adopted threshold convention (raw equivalents, full precision) is recorded in `swarm/fix_execution/ADOPTED_CONVENTIONS_2026-11-29.md`.
- Tolerances and bars are stated as integer item counts at their n, never as decimals under one item.
- Citation discipline: canonical references are marked as not re-verified in the pass that cites them; no invented page numbers, DOIs, or quotations. See the references section of `swarm/math_audits/PIPELINE_PHYSICS_FAILURES_AND_FIXES_2026-11-29.md`.
- Money: cumulative paid spend cap $3.00, existing balances only, no top-ups. Compute ladder: NRP JupyterHub GPU first; RunPod is never used for compute (its balance is read-only reporting).
- Every checkpoint save and pull is verified by size and hash read-back. A number with no per-item file behind it is cited as a receipt, not a record.

## The research brain

A Supabase project named research-brain, ref `ztiwwlmdqcbpvrmcswna`, holding this study's structured memory only: tables sources, runs, numbers_registry, findings, avenues, lessons, changes, extractions. Access route: `python3 ~/workspace/custom-connectors/custom.supabase-management/bin/mgmt.py sqlq --ref ztiwwlmdqcbpvrmcswna --query "<SQL>"`. Its plan is `swarm/RESEARCH_BRAIN_PLAN.md`. It is fully separate from any other brain or project; nothing is shared in either direction. Findings have no summary column; appends go to evidence or claim. Output truncates near 1200 characters, so read back in slices.

## Open decisions (as of 2026-11-29 evening)

- Seed variance: Route A (one registered extra seed, one further test read), Route B (validation only), or leave the test set closed. Draft: `swarm/SEED_VARIANCE_ROUTES_DRAFT_2026-11-24.md`.
- K2 declaration (route item F3): record K2 as met by construction under Amendment 1 and move the audit's lead as the hypothesis prescribes. Drafted in the route; the decision is the owner's.
- M8 closure path: validated instrument or narrowed reporting standard, chosen once the M7 constructed controls land. Stated in `swarm/REVISION_RESOLUTION_PLAN_2026-11-29.md`.
- Similarity audit: one approved network window (finish the encoder download, one tar stream pass, VERITE leg first). State: `swarm/similarity-audit/BLOCKED_REPORT.md`.
- The board's delta-layer package (promote the resampling decide rule everywhere, replace the leg 1 band with gap in items plus flip distance plus the structural collapse test, demote the fitted thresholds, fit discipline): proposed in `swarm/math_audits/DEEP_MATH_REVIEW_BOARD_2026-11-29.md`, not adopted.
- SARD poster: print deadline December 2, 2026 (owner order 2026-11-29; December 2 is the printing final date). The print-ready build at the assumed 48 x 36 in is `swarm/sard-poster/poster_2026-11-29.pdf` with its source and build notes beside it; five Session 1 slots in it fill from the session capture before printing (checklist in the build notes). Poster size is still an assumption: the confirmation email to the organiser is drafted, unsent, awaiting the owner's yes. No file in this repo carries the draft; it is named here as an open item only.
- The hub API token page: the corrected page was sent 2026-11-27 and is unsubmitted; the stored credential still fails. Until a first token call verifies, hub work runs through the browser session.
- The dual human check of extraction fields 16 to 25 and 33 to 36: owed to the owner or a teammate; it gates the outward census floor. Protocol: `swarm/SYSTEMATIC_REVIEW_PROTOCOL.md`.

## Next session queue

- GPU Session 1 is COMPLETE (see the 2026-12-01 state update above): E-F, E1, and D0 ran with verdicts filed; E3 and E4 did not run and wait for the resume session (reconstruct the membership file on-pod from scale_carve.json, verify sha256 3c3b11ac before training, run E3 then E4, capture by JupyterLab download). M6 is CLOSED: the E3 registration's representation-cap reading is withdrawn by dated correction (commit 43cd01e), before E3 ran.
- The reviewer-response desk pass is RUNNING (2026-11-29): M1 exposure ledger (`reviewer_m1/`), M2 executed-code check with synthetic regression tests (`reviewer_m2/`), M7 constructed controls (protocol at `swarm_tests/constructed_controls/`, registered then run on stored rows); copies land under `swarm/reviewer_response_2026-11-29/`. Resolution document of record: `swarm/REVISION_RESOLUTION_PLAN_2026-11-29.md`.
- DONE 2026-11-29: the pod chain capture is filed at `swarm/pod_capture_2026-11-29/` (record: `POD_CAPTURE_2026-11-29.md`). Corrected gate PASSED (agreement 297/300, headline difference exactly 1/300); pass 2 scored; H-H verdict NOT SUPPORTED in both arms; companion read supports arbitration over re-reading a shared prior. Run 2 INCOMPLETE (judging pulled, readout unfinished, no verdict). Permutation diagnostic skipped under its own condition. Session prediction files pulled to the VM.
- The ranking fix arms (R1, C1, R2) run as Session 1 Step 5 (E4), the permutation diagnostic ahead of them as Step 3 (D0): `swarm/ranking-fix/RANKING_FIX_REGISTRATION.md`. Their interpretation is held until the M2 executed-code check reports.
- Experiment E-F, the two-runtime jitter measurement that settles hypothesis P2 in full, runs as Session 1 Step 1: defined in `swarm/DEEP_IDEA_MATH_PHYSICS_2026-11-29.md`.
- Pull the W1 retrain checkpoint off the pod volume to durable storage, then re-gate the loss-masking audit: `swarm/loss-masking-audit/STEP0_GATE_REPORT.md`. State after the 2026-11-29 capture: the checkpoint was NOT pulled (browser downloads fail near 100 MB) but is preserved on the persistent volume as a verified 8-part split (~/laya/w1_model_part-aa through part-ah) reassembling to the checkpoint hash; the pull is owed at the next session, before the audit re-gates. Detail: `swarm/pod_capture_2026-11-29/POD_CAPTURE_2026-11-29.md`.
- DONE: the first-principles test sweep has landed (commit 68c2e6b) at `swarm/math_audits/FIRST_PRINCIPLES_TEST_SWEEP_2026-11-29.md` (26 verdicts: 17 HOLDS, 9 FAILS; 13 claims untestable at desk; 16-item next-session test queue).

## How to verify

- `swarm/math_audits/auc_recompute.py` : recomputes the macro one-vs-rest AUC values from the stored prediction files; proves Stage A 0.5160, scale probe 0.5164, winner test 0.8372, and winner validation 0.9302 exactly. Output: `swarm/math_audits/auc_recompute_out.txt`.
- `swarm/math_audits/tempered_rescoring.py` : reproduces every recorded fitted row under the applied rule, then restates each under the specified rule; proves the rescoring in `swarm/math_audits/TEMPERED_RESCORING_2026-11-29.md`. Output: `swarm/math_audits/tempered_rescoring_results.json`.
- `swarm/math_audits/recompute_scoring.py` : rebuilds the scoring audit's reads item by item from the stored files.
- `swarm/math_audits/mmfb_resim.py` : the MMFakeBench re-simulation on stored files only; proves both test delta intervals without any new judging.
- `swarm/exp_a_tolerance_audit.py` to `swarm/exp_e_fitted_numbers.py` : the deep idea's five desk experiments (tolerance audit, computation order, information ledger, path census, fitted numbers), outputs beside each script.
- `swarm/fix_execution/map_sweep_tests.py` and `swarm/fix_execution/arbitration_sweep.py` : the fix ledger's sweep tests, including the race detection limit and the arbitration cutoff sweep.
- `swarm/provenance/build_path_manifest.py` : rebuilds the path manifest from the stored files and asserts its counts.
