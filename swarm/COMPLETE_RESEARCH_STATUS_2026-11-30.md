# LAYA: complete research status, morning of 2026-11-30

## The honest headline

Most of the programme completed tonight. Both external review
rounds are answered. MJ1, MJ5 and MJ6 are computed and in the
paper. Session 1 ran on the hub pod and returned two of its four
registered verdicts: E1 and D0 are done, and both are unfavourable
in the open, the winner's selection read does not survive
re-execution (E1), and permutation averaging lifts the Stage A
ranking read without reaching the line (D0). The lost W1
checkpoint is restored and load-verified, with one record defect
found and filed (below). Both SARD posters are print-ready for
the December 2 deadline with the E1 and D0 slots filled and the
E3 and E4 slots carrying the print-safe fallback.

Three things did NOT complete. E3 and E4 did not run: the browser
file-upload route chosen to carry the frozen membership file into
the pod failed twice, about two hours per attempt, and the file
never arrived. The session capture did not run either: the pod
has no Drive tooling, so no session file was pulled; every output
is safe on the persistent pod home volume, and the verdicts above
are pod-reported until the pull. One further defect: the W1
restoration target recorded on 2026-11-29 is a 61-character
truncated hash string, so byte-identity to the original
checkpoint is unprovable from the surviving record; the
pod-computed hash is the hash of record now, and the verdict
wording is "restored and load-verified", nothing stronger.

## Programme rows

| Item | Status | Proof or blocker |
|---|---|---|
| Round 1 review, revision resolution plan | DONE | Plan at swarm/REVISION_RESOLUTION_PLAN_2026-11-29.md, commits 2ef0975, 4991080, 868d30a; reviewer verdict of 19:58 ET recorded in it |
| M6 | DONE, closed | Plan and desk pass 1 |
| M7 controls (instrument) | DONE | Oracle loses 0; random fires leg 2 in 100% of 1,000 draws; Stage B discrimination fail recorded as a finding, not hidden |
| M2 race defects and repair | DONE at desk scope | Defects confirmed in the executed runner; repair demonstrated in copies, 21 of 21 tests pass; race readout still needs a GPU session and the feature file (see Run 2 row) |
| M1 exposure ledger | DONE | Rosters train 490, tune 105, calib 105, confirmation 300, overlaps 0; CAL-1 correction on the confirmation 300 |
| M4 bundle | DONE, v2 | reviewer_m4/BUNDLE_MANIFEST.json: 22 entries, 16 verified, 5 exception, 1 missing; E1 entry settled tonight |
| M8 claim scope | DONE at reduced scope | Draft carries the narrower Variant B claim; Variant A waits on the owner (decides list) |
| M5 claim map | DONE | Orphan retired by replacement (0.9500 cited, 0.9150 absent); pooled claim de-pooled with a dated erratum in the final record |
| Held-out wording sweep | DONE | 15 instances checked in the short paper, 2 fixed, 13 pass |
| Round 2 referee report filed | DONE | reviews/2026-11-30/REFEREE_REPORT_ROUND2_2026-11-29.md, commit d1d2437 |
| MJ1 clean AUC anchor | DONE | Confirmation 300 AUC 0.8387, DeLong interval [0.8044, 0.8731]; the whole interval is above the 0.70 line, so the line stands; 0.9302 retired as a held-out anchor |
| MJ2 rlcd identity | DONE | Identity resolved from the pinned library; equation in the paper; Yang citation dropped for the objective; 6 of 6 reframed as an ablation |
| MJ3 batch record | DONE | Errata filed: every run at batch 8; the arms' batch 4 is the arms' own; registrations corrected |
| MJ4 data-size axis | DONE | Relabelled as confounded (about 16, 8, 4 passes) in the paper and by record erratum; a matched-passes re-run is GPU work, not yet run |
| MJ5 controls on the winner | DONE, pass | Margin policy lost 53 correct, below the random 2.5th percentile of 63; excess over random -18.51, interval [-26, -10]; registration 7192f9c, run 338ab31 |
| MJ6 restatement and leg 3 | DONE | Winner restatement printed beside 0.6020 in the paper and both posters; delivered risk 0.3614 [0.3498, 0.3734] printed as an arithmetic comparison against the unregistered 0.40 draft target, not as a registered verdict |
| Round 2 minors | DONE | Strict verifier is the default; repaired code deduped to one canonical copy; receipt spec adopted; sign test p = 0.03125 printed; AUC intervals added; IEEE blocks in. One named gap: the paired tune interval between the top two configs is not computable, their per-item predictions do not survive, and the paper says so |
| Session 1, Step 1 (E-F) | DONE | Re-judged 300 probe reproduced the stored pass-1 read exactly (0 disagreements, headline 0.0433 both) |
| Session 1, winner identity | DONE | Pod file sha256 matches the recorded winner hash, 804,696,880 bytes, 416 tensors |
| Session 1, E1 | DONE | Macro-F1 0.5013 on the 105 tune items; fails the claimed 0.7389 and the resimulated 0.6261; accuracy 0.6381 reproduces the ledger accuracy exactly. Pod-reported; per-item file on the pod volume, sha256 8e5e497c... (full value in swarm/session1/SESSION1_VERDICTS.md) |
| Session 1, D0 | DONE | Stage A at k = 4, AUC 0.5857 vs the 0.5160 baseline (+0.0697), below the 0.70 line. Pod-reported; per-item file on the pod volume |
| Session 1, E3 | REMAINDER | Did not run. Blocker: the frozen membership file never reached the pod; the browser upload route failed twice. Resume recipe below |
| Session 1, E4 | REMAINDER | Did not run. Same blocker as E3 |
| Session 1, W1 restoration | DONE with a defect | Restored and load-verified (safetensors, 416 tensors, key set identical to the winner's). Defect: the recorded target hash is a 61-character truncated string, not a full sha256 and not a prefix of the pod-computed hash b7516e98..., which is the hash of record from today; byte-identity is unprovable. Erratum in bundle manifest v2 |
| Session 1, file capture | REMAINDER | No Drive tooling on the pod; outputs safe on the persistent pod home volume (runlog 22 lines, sha256 recorded in the verdicts file). Pull by JupyterLab download at the morning resume |
| Posters, print-ready Dec 2 | DONE as they stand | Both posters rebuilt at 48 x 36 in with E1 and D0 filled (pod-reported labels) and E-F, E3, E4 at the print-safe fallback; previews re-checked, no collisions. Final E3 and E4 fill lands the day they run. Size is still the 48 x 36 assumption (owner decides, below) |
| Short paper | DONE | E1 and D0 verdict sentences in; TinyTeX compile clean, 9 pages, new numbers verified in the PDF text. Full SARD draft still follows the Dec 5 to 9 slot, freeze Dec 10 |
| Numbers registry and findings | DONE | Registry rows added for MJ1 0.8387, MJ6 0.3614, MJ5 excess -18.51, E1 0.5013, D0 0.5857; findings filed for the E1 verdict, the D0 verdict, the W1 record defect, and the upload-route failure; every write read back |
| Session record in git | DONE | swarm/session1/SESSION1_VERDICTS.md and swarm_tests/ranking-fix/ (membership file hash verified from the file before commit) |
| Mistakes file | DONE | Two entries added with solutions: the browser upload route, and the 61-character hash record |
| Run 2 sufficiency race | REMAINDER | No verdict. Readout needs a GPU session and the feature file, which is not on this VM (claimed location is the owner's Mac folder); repaired code is ready |
| Full-split run, Amendment 17 | BLOCKED | Prepared and unrun (70,635 items). Route is NRP Jobs; needs the API token step or kubectl namespace access. Token packet prepared 2026-11-29, desk only, no token value anywhere |
| Seed variance, Session 2 | REGISTERED, not run | Validation-only registration written (seeds 1 and 2 against the recorded seed 0); no test reads. Running it is an owner decision (below) |
| K2 recording (F3) | REMAINDER | Owner decision pending: record K2 as met by construction under Amendment 1 and move the audit lead to N1 |
| Demo Space, Part II update | REMAINDER | The public demo is still v1-only; the Part II update is owed before SARD |
| Literature dual human check | REMAINDER | Fields 16-25 and 33-36 of the 152 extractions still need a human second reader (the owner or a teammate); no agent can close this |

## Morning resume recipe (exact)

1. Respawn the hub pod on the owner's Chrome.
2. In the pod, first look for scale_carve.json on the volume and
   reconstruct ranking_fix_items.json with Python
   random.Random(20261122).shuffle over its train list in file
   order, first 2,001, verifying sha256 equals
   3c3b11acf74d7b694f600d8bac59fe65c9897500ba2bca7cb02ae8fae2bb0016
   BEFORE any training. If the carve is absent, rebuild the carve
   from ncp_train_annotations.json per build_scale_carve.py, or
   stop and report. Never use the browser upload route for this
   file again.
3. Then E3, then E4 arms R1, C1, R2 under the ranking-fix
   registration as amended by F5.
4. Capture the small session files by JupyterLab download: the
   runlog, the E1 and D0 per-item files, and the E3 and E4
   outputs.
5. Fill the last two poster slots the same day. The print
   deadline, December 2, holds.

## What the owner still decides

1. The AI-use disclosure wording for the IEEE paper. A marked
   placeholder sits in the draft; the wording is his.
2. The poster-size email to Prof. Cha. The 48 x 36 size is an
   assumption; the draft email has been ready since 2026-11-26
   and the print deadline is December 2.
3. M8: the narrower claim (Variant B) stands in the draft unless
   he reopens it; Variant A is prepared for a one-pass swap.
4. Seed variance, Session 2: registered, validation only. Run
   it, or leave it closed.
5. The token packet for the full-split Jobs route: the corrected
   header spelling is on file; the submission itself is an
   owner-side step in his Chrome.
6. The literature dual human check: his read, or a teammate's,
   of fields 16-25 and 33-36; the SARD-critical part is the 8
   census systems under route F10.

Spend tonight: $0. The MMFakeBench test set was not touched.
