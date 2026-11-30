# Referee report, second round (as received)

Provenance: external referee, second round, relayed by the
owner in chat on 2026-11-29 at 20:04 ET. The referee reviewed
`main` at `e339a1b`, read the trainer, the analysis and
verification scripts, and the pinned `laya` library at
`9e1e2419`. The text below is the referee's message as
received, reproduced verbatim, including the working notes
that precede the formal report and the closing question.

---

Checking GitHub next. So far the ranking registration's "standing batch 4" conflicts with the trainer, notebook and record, which all say batch 8.

GitHub's main is 19 commits ahead of my clone, so I'm fast-forwarding and reviewing the current state rather than yesterday’s.

A previous external review (items M1–M8) is being answered, and my constructed controls have already been run, so this report only needs to credit what's closed and raise what's still open or new. I'm reading that review and the resolution plan first.

I've checked the new candidates (the batch-size contradiction, the rlcd citation, and the fixed-steps data-size axis) against R01–R25 and the response to avoid repeats, and I'm now looking at the remaining parts of the review.

The paper calls `rlcd` unknown in two places, yet the trainer's docstring gives CE plus a spherical-scoring policy-gradient term, sigma 0.3, group 4, w_sph 0.75, w_ce 1.0. I'm checking the public pinned library source to see whether it settles the question.

The library confirms that Laya's "RLCD" is its own objective, not Yang et al.'s method. Next I'll check whether the two arms differ only in the policy-gradient term or also in the act head.

With default settings the two arms share the same schedule and sampler, so "rlcd" is really soft-CE plus a noisy policy-gradient term, and the 6-of-6 result is an ablation showing that removing that term helped. I'll update the paper to say so and then look at the constructed-controls results.

The controls don't test the margin policy where it matters: C4 only ran on NewsCLIPpings, where margins carry no signal, so it failed. I'm now checking the MMFakeBench winner and the exposure ledger, since the review raised mixed-population validation reads.

The 0.9302 ranking AUC behind the two-cluster argument is computed over all 1,000 validation items, which includes the 490 training items where the winner scores 0.9306. I'm now checking whether anyone has computed that AUC on the clean 300-item confirmation set.

The winner's choice-score AUC on the clean confirmation set is not computed anywhere, though the stored validation file supports it. Next I'll revise the short paper and the poster, which prints on December 2.

The poster's headline claim that delivered risk is one of three numbers is unsupported, since no arm has had delivered risk computed. I'm now checking the poster's remaining printed claims before its December 2 print date.

The poster's PENDING slots are supposed to be filled from the session capture by December 2, the print deadline. My last check is whether strict mode in M4 now fails loudly without data, as the review asked.

# Referee report, second round

**Repository state reviewed:** `main` at `e339a1b` (2026-11-29 evening). That includes the response to the first external review (`reviews/2026-11-29/`, R01–R25 / M1–M8), the constructed controls, the strict-mode verifier, the revised short paper and the SARD poster.

**Code read:** the trainer, the analysis and verification scripts, and the pinned `laya` library at `9e1e2419` (fetched read-only to check the objective).

**Recommendation: major revision.** The MMFakeBench gain stands. The methods contribution still rests on numbers that are contaminated or never computed, and two of the paper's stated unknowns can be settled from code you already pin.

### Credit for the first round

Each of these was checked against the files:
- **Strict mode works.** `auc_recompute.py --strict` and `mmfb_resim.py --strict` exit 2 when their data is missing.
- **The race-code defects (R03/R04) are reproduced, with tests.** `reviewer_m2/test_m2_regressions.py` covers them.
- **The exposure ledger is solid.** It gives role overlaps of 0 and the confirmation-300 CAL-1 read (0.2143 → 0.2506).
- **The constructed controls are honest.** The oracle is silent, and random abstention fires at the implied rate.
- **The E3 representation-ceiling reading was withdrawn before E3 ran** (`43cd01e`). Good practice.

## Major revisions

**MJ1. The ranking result's upper anchor is a contaminated read.**
- *Evidence:*
  - `WHY_MMF_WON_2026-11-29.md` §6–7 and `RANKING_FIX_REGISTRATION.md` §1 call 0.9302 a "held-out read”.
  - It is computed on all 1,000 validation items, which include the 490 training items. The winner's accuracy there is 0.9306, against 0.6067 on the confirmation 300 (`reviewer_m1/EXPOSURE_LEDGER.md`).
  - No file computes the choice-score AUC on the confirmation 300.
- *Request:*
  - Compute macro OvR AUC with DeLong intervals on the confirmation 300 from the stored validation file. This is desk work.
  - Restate the two-cluster argument and the 0.70 line using clean reads only.
- *Acceptance:* if the confirmation AUC falls between 0.5437 and 0.70, the claimed "empty stretch" no longer supports the line, and the registration must say so before E4 runs.

**MJ2. The "rlcd identity unresolved" limitation is resolvable, and it changes what the 6-of-6 claim means.**
- *Evidence:*
  - The pinned library defines the objective: `laya/vlm_train.py:165`, `vlm_loss`, with the README and model card naming it Laya's RLCD. Its terms:
    - Gaussian-noised option logits (sigma 0.3, 4 copies);
    - a strictly proper reward (log score plus 0.75 × spherical);
    - a group-normalised advantage;
    - plus soft cross-entropy at weight 1.
  - It is not Yang et al. 2023 (`yang2023rlcd` in the bibliography).
  - With the defaults the trainer uses (`warmup=0`, `train_act=False`, no time budget), both arms share the LR schedule, the sampler and the CE term.
- *Request:*
  - Give the equation in the paper.
  - Drop or relabel the Yang citation.
  - Reframe "soft_ce beats rlcd in 6 of 6" as an ablation: removing the noisy proper-scoring policy-gradient term improved tune macro-F1.
  - Verify the one remaining non-objective difference: `_collate_train` (rlcd path) against `collate_vlm` (soft_ce path).
  - Note that training shuffles option order per example. That bears on how D0 and E1 should be read.

**MJ3. The batch size is contradicted, and no receipt records it.**
- *Evidence:*
  - `RANKING_FIX_REGISTRATION.md` lines 92 and 108 say "batch 4 (the study's standing batch)”.
  - The trainer (`DEFAULT_BATCH_SIZE = 8`), the notebook (`BATCH_SIZE = 8`), the record §5.4 and `MATH_AUDIT_TRAINING_RACE.md` all say 8.
  - `result.json` stores steps but not batch size, so samples seen can't be recovered from any receipt.
- *Request:*
  - File an errata giving the batch actually used for every run.
  - Add `batch_size` and samples-seen to every receipt.
  - Fix the registration before E4. At fixed steps, R1/C1 at batch 4 see 4,000 draws against the winner's 5,880.

**MJ4. The data-size axis confounds data size with repetition.**
- *Evidence:* the supplementary axis (122, 245 and 490 items at a fixed 490 steps, batch 8) gives about 16, 8 and 4 passes per record. The record calls this "the study's cleanest small result" (`LAYA_FINAL_RECORD.md` §2.1). The collapse at 122 items may be over-repetition, not too little data.
- *Request:* re-run at matched passes, or relabel the axis as confounded wherever it is cited.

**MJ5. The constructed controls validate leg 2 only where no signal exists.**
- *Evidence:*
  - C4, the margin-policy discrimination test, ran only on NewsCLIPpings checkpoints whose margins are coin flips (median 0.0018), so failure was guaranteed (`constructed_controls/RESULTS.md`).
  - C2 shows the registered leg 2 fires on 100% of random abstentions at matched coverage. The fixed under-1% bar therefore measures coverage, not policy quality.
- *Request:*
  - Run C1–C4 on the MMFakeBench winner's confirmation 300, a checkpoint with real margins. Register the pass condition in advance: the margin policy's lost-correct falls below random's 2.5th percentile at matched coverage.
  - Report leg 2 alongside its excess over random at matched coverage, with an interval. This adds a statistic; it doesn't soften the registered one, which stays reported.

**MJ6. The contribution's own standard is not applied to the headline.**
- *Evidence:*
  - The short-paper abstract names "an abstention-accounting standard" as a contribution.
  - The poster headline reads "A headline number is three numbers: decided fraction, lost-correct count, delivered risk.”
  - Yet neither prints the winner's restatement under the study's own arbitration rule: decided 0.6374, lost-correct 2,059, headline 0.4070 (record errata, 2026-11-29, item 3).
  - Delivered risk has been computed for 0 arms.
- *Request:*
  - Print the restatement beside 0.6020.
  - Either compute leg 3 under a registered target (`fix/dream_debt/STATED_TARGET_DRAFT.md`, 0.40), or remove "three numbers" from the headline.

## Minor revisions

1. **Poster risk.** `poster_visual_2026-11-29.py` carries PENDING slots "filled from the session capture, December 2 at the latest", the print deadline. Prepare a print-safe fallback that labels them "registered, not yet run”.
2. **Strict mode is opt-in.** Without `--strict`, missing evidence still exits 0. Make strict the default and require an explicit `--inventory` for the permissive mode.
3. **Duplicated repaired code.** `LAYA_Colab_Runs_REPAIRED.ipynb` and `run_run2_fixed_repaired.py` each exist in two places (`swarm/colab/`, `swarm/fix_execution/` and `reviewer_m2/`). Keep one canonical copy, or add a hash-equality check. This is the "swarm copy drift" the hourly run already flagged.
4. **Receipts lack environment provenance.** Add the library commit, torch/transformers versions and input-file hashes to `result.json`.
5. **Misleading trainer comment.** The `_train_soft_ce` docstring describes the LR shape as "1.0 → 0.55 → held". The formula decays from 1.0 to 0.1.
6. **Selection uncertainty.** Report the paired tune interval between the top two configurations (0.7389 against 0.7187, about 2 items of 105) and a sign test for the 6-of-6 claim (p = 0.031, two-sided).
7. **Bibliography.**
   - Merge the duplicate MMFakeBench, NewsCLIPpings and VERITE keys.
   - Check years: VERITE in IJMIR, Pineau JMLR 2021, LoRA ICLR 2022.
   - Add Chow 1970, Geifman & El-Yaniv 2017, Hanley–McNeil 1982, DeLong 1988 and a learning-to-rank reference.
8. **Intervals on AUCs.** These short-paper AUCs carry none: lines 132, 240 and 242.
9. **IEEE format.**
   - Add an IEEEkeywords block, a data and code availability statement, and an acknowledgment disclosing AI tool use.
   - In v0.5.0, the double-blind sentence (line 668) contradicts the printed byline, and the abstract runs 289 words.
10. **Stale state in CLAUDE.md.** "Current state" still says the loop-test verdicts are "not yet filed", while the queue marks the pod capture DONE.

The decision will turn on MJ1, MJ5 and MJ6. All three are desk work on stored files, and none needs the GPU.

Want this filed as `reviews/2026-11-30/` and pushed to `main` like the last round?
