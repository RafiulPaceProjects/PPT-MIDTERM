# Bundle manifest v1, 2026-11-29

Revision resolution plan, M4 piece two (external reviewer items
R11 and R12). For every headline metric in the final record,
this manifest names the exact executed script, the verification
script and its commit where one exists, the environment, the
checkpoint identity and hash, the population roster, and the
per-item file with its hash. Hashes are sha256 from
`swarm/provenance/PATH_MANIFEST.md`; full values are in
`BUNDLE_MANIFEST.json` beside this file (short forms below are
the first 16 characters). Where an artifact does not survive or
a licence limits release, the entry says so with its reason. No
gap is filled with a plausible value. Availability is not
reproduction, and a matching hash verifies a copy, not a
restoration (plan addendum, requirement 6).

Counts: 22 entries. Verified 16, exception 4, missing 2.

Environments, named once: MAIN is the RunPod RTX 4090 main run
(laya package r33drichards/laya-vision at 9e1e2419; torch
2.14.1, transformers 5.19.0, peft 0.22.0, as recorded in
laya_trainer.py). POD is the NRP JupyterHub A100 session stack
(torch 2.14.1+cu130, transformers 5.19.0). DESK is a recompute
on this VM from stored files, no new judging.

Checkpoints: base thaitea/laya-vision at f2fe3c1, sha256
31220803..., staging copy verified on this VM. Stage A winner,
9009d385... (HF repo RafiulHaiderbro/laya-vision-fullft-newsclippings).
Stage B, a598f41d.... Scale probe, 7f2566dc.... All three
staging copies hash-verified, 804,696,880 B, 416 tensors.

## Verified (16)

1. **MMFakeBench test macro-F1 0.6020** (baseline 0.2037).
   Executed: main run judging. Verified by
   `swarm/math_audits/mmfb_resim.py` at e0c0357 and
   `recompute_scoring.py` at 74e4ebc. MAIN. Winner checkpoint:
   weights not in the local staging set (see Missing and
   exception notes); identity rests on run receipts plus this
   file. Population: official test, 9,999 comparable of 10,000
   attempted. Per-item: trained test predictions 668b9ccd...,
   paired baseline (ablation file) be8de10e....
2. **Test paired delta +0.3983** [+0.3853, +0.4109], accuracy
   delta +0.3487. Same artifacts as 1; resampling 10,000,
   seed 20261122, numpy stream named in the resimulation. The
   recorded interval upper endpoint 0.4108 differs from the
   resimulated 0.4109 by one interval position under the draw
   stream; both are recorded.
3. **Test accuracy 0.6130** vs baseline 0.2642. Same artifacts;
   recompute gives 0.61296.
4. **Full-validation winner read: accuracy 0.7690, macro-F1
   0.7571.** Verified as values; population is MIXED by role
   (M1 ledger): 490 train, 105 tune, 105 calib, 300
   confirmation; per-partition accuracy 0.9306, 0.6381, 0.6095,
   0.6067. A mixed-population diagnostic, never a held-out
   headline. Per-item: winner validation 7f29e1c0..., baseline
   validation 33d2e530....
5. **Validation macro one-vs-rest AUC 0.9302.** Verified by
   `auc_recompute.py` at 20476a0, exact-fraction confirmed. The
   autopsy's recorded 0.9303 is a rounding-order artifact; the
   exact value governs claims and the recorded value stands
   with its errata. Same per-item file as 4.
6. **Probe Stage A reads** (P0 headline 0.4300, P1A 0.4500,
   delta +0.0200, interval crossing zero). Executed:
   v2_probe/audit_scorer.py. Verified by recompute_scoring.py
   at 74e4ebc. Stage A checkpoint. Frozen 300 probe. Per-item:
   preds_stageA_300 9551933d.... Probe images were streamed
   from the VisualNews origin and not stored, by design; the
   evidence sets are frozen and hashed.
7. **Probe Stage B P1A headline, two rows:** recorded 0.5000
   under the applied rule, 0.3200 under the specified rule.
   Verified by `tempered_rescoring.py` at 3100886. Stage B
   checkpoint. Per-item: preds_stageB_300 0305b3b0.... Only
   the specified-rule row may be cited as the fitted read.
8. **Scale probe pass 1: headline 0.0467**, including-uncertain
   0.5000, uncertain 274. Verified exactly by
   recompute_scoring.py in the 2026-11-29 strict run. Scale
   probe checkpoint. Per-item: preds_scale_probe_300
   9a775cac....
9. **CAL-1 fit-split ECE 0.2664 to 0.0865** at T = 8.4214.
   The calibration record's own fit read on the calib
   partition (105 items); a fit read, not an evaluation.
10. **CAL-1 full-validation ECE 0.1060 to 0.3955.** Verified
    by recompute (0.10602, 0.39551). Population MIXED (entry
    4's ledger); the record's "held-out" wording for this read
    is contradicted by the ledger and is flagged there. The
    0.1056 in some texts is superseded by 0.1060.
11. **CAL-1 confirmation slice: ECE 0.2143 to 0.2506** on the
    disjoint 300. Computed in the M1 ledger from the same
    per-item file and the surviving roster. Harm 0.0363
    against the recorded 0.2895.
12. **Split-half repair: ECE 0.0994 to 0.021** at T about
    1.65. A same-population split-half result; it shows the
    harm is distribution mismatch, not fitting.
13. **VERITE Part I transfer 0.3506 vs baseline 0.3467** on
    the full 1,001-row local extraction. Verified by
    recompute_scoring.py. Per-item: trained VERITE 55652f2a...,
    baseline VERITE 044ec453....
14. **VERITE held-out 200: 0.285, 0.320, 0.325, 0.330.**
    Verified exactly by recompute_scoring.py and by the
    consult pass's verite_auc.py at 05343dc. Four per-item
    files: base 6a89565f..., transfer 0519fd74..., evidence
    99ba179d..., adapted 8703189b.... Adapted checkpoint is
    the exact retrain (see exception 18's note).
15. **Arm W deltas:** fitted -0.0500, plain +0.0267, both
    intervals crossing zero. Verified by tempered_rescoring.py
    under both rules. Per-item: preds_wiki_300 9ae4fdc5....
16. **Loop verdict (H-H) NOT SUPPORTED.** Loop-all headline
    0.1267 with uncertain 224; gated 0.1567 with 210; legs 1
    and 3 false, 2 and 4 true. POD environment, scale probe
    checkpoint. Artifacts pulled from the pod and hashed on
    this VM: results f5737cc1..., pass-1 predictions
    a43688ea..., pass-2 predictions 5d9b7c20.... Attempt 2 ran
    under the corrected gate after attempt 1 failed the
    registered gate and stands failed on the record.

## Exception (4)

17. **NewsCLIPpings Part I accuracy 0.5104 vs 0.5141.** The
    read recomputes from surviving per-item files (trained
    54d9db8a..., baseline ef6a8905...; recompute_scoring.py).
    Exception because the trained arm's 2,001-item training
    roster does not survive as a standalone file, so
    disjointness rests on the source splits' construction
    (M1 ledger).
18. **VERITE full-set ADAPTED 0.4725.** Inflated by
    construction: 801 of its 1,001 rows are the arm's own
    train and tune side. Never a headline; the clean read is
    entry 14. The adapted checkpoint itself is the exact
    retrain of 2026-11-23 after the original pull was found
    truncated (held-out agreement 200 of 200).
19. **Run 3 W1 in-band read:** tune macro-F1 0.6213 against
    the original 0.6533, difference 0.0320 inside the
    registered 0.05 band. The results JSON survives on this
    VM (a5d675e8...). Exception because the checkpoint weights
    survive only on the pod volume as a verified 8-part split
    (sha256 b7516e8a..., from the capture record, not
    recomputed here); the pull is still owed, and restoration
    is unproven until the checkpoint loads from a durable
    copy.
20. **Phase 3 MMFakeBench screen AUC 0.8730.** Two stored
    score variables exist for the same items: on the
    captured-gap score every registered number reproduces at
    0.8730; on the prediction file's fake_probability column
    the AUC is 0.8775 (finding 59ee8705). The verdict holds
    under both; any citation must name its score variable.

## Missing (2)

21. **Winner tune macro-F1 0.7389.** Receipt-only. The result
    record is internally consistent, but no per-item tune
    prediction file survives on this VM, and a paired-path
    read of the same 105 items gives 0.6261. The registered
    E1 re-judge (Session 1, Step 2, with the checkpoint
    identity prerequisite) exists to settle it; until then
    this number is a receipt, not a verified result.
22. **Metadata leakage ceiling 0.9150 macro-F1.** Math audit
    1 could not reproduce it from any stored variant (all-val
    0.8974, dev 0.9405, confirmation 0.9059, tune-105 0.9692);
    the all-val rule accuracy 0.9500 does reproduce. The ban
    rationale stands, but the recorded sentence must not be
    cited as written.

## Licence and release notes

The per-item files above survive locally and are hashed;
local survival is what this manifest verifies. External
release is a separate question per dataset licence:
NewsCLIPpings and VERITE derive from VisualNews and news
imagery whose terms the October report already flags as
unresolved for image reuse, which is why probe images were
streamed and discarded rather than stored. Where a licence
forbids release, the bundle's answer is the regeneration
recipe: the frozen rosters, the checkpoint identities above,
and the named scripts at the named commits.

## Checker

Checker: this agent run (Muse subagent, LAYA reviewer-response
desk pass, M4 bundle job), 2026-11-29. Type: AI check. Checked:
every per-item hash against swarm/provenance/PATH_MANIFEST.md
(resolved through all recorded copies); every verification
commit against the repository log; the checkpoint hashes
against the staging copies hashed in this pass's grounding;
the loop and Run 3 artifact hashes computed from the pulled
files on this VM. Artifact signed off:
reviewer_m4/BUNDLE_MANIFEST.md and BUNDLE_MANIFEST.json.
