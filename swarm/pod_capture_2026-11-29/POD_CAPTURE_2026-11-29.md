# Pod Capture Record, 2026-11-29 (18:30 ET capture)

Source: browser task report for the 2026-11-29 NRP JupyterHub session (server on sphinx.sdstate.edu, NVIDIA A100-SXM4-80GB, torch 2.14.1+cu130, transformers 5.19.0, processor pristine; pod live until about 18:52 ET). Pulled artifact: pull_small.tar.gz (770,411 bytes), unpacked at ~/workspace/misinfo_run/pod_capture_2026-11-29/. Cost $0.

## Verification of the pull

The tarball sha256 computed on this VM is b31cfc22a8574c61a417a6527c047a1923e4147cb2efc9de017c948ec6283bd4. The hash string printed in the browser report (b31cfc22a8574c6a17a6527c0741a23e4147c2bf9de017c948c6283bd4) does not match it character for character, and the per-file sha256 strings printed in the report likewise do not reproduce from the pulled files: they differ by digit transpositions, the same pattern seen in long decimal strings rendered from the session. The contents verify independently on every other check:

- Every file size matches the report exactly, with one explained exception below.
- Line counts match: preds_loop_pass1.jsonl 300, preds_loop_pass2.jsonl 575, suff_probe.jsonl 300, suff_tune.jsonl 204, preds_tune_pass1.jsonl 204.
- loop-test-results.json and w1-retrain-results.json carry the exact values the report states (all leg tables and fingerprints below were read from these files, not from the report text).
- The run1 runlog on disk has 96 lines and 35,830 bytes against the report's 97 lines and 37,019 bytes. The missing entry is the capture_pull step_done line timestamped 23:01:59 UTC, which postdates the snapshot the tarball was made from; the pulled runlog ends at the capture_pull step_start of 22:54:17 UTC. This is a snapshot boundary, not a loss.

## Run 1, loop test (H-H), attempt 2: corrected gate PASSED, verdict NOT SUPPORTED

Attempt 1 stands FAILED permanently (session headline 0.0433 vs stored 0.0467, difference 0.0034 against the registered tolerance 0.0033). Attempt 2 ran under the board note BOARD_NOTE_GATE_TOLERANCE_2026-11-29, with the corrected gate logged first as a decision line (gate_attempt2): headline within exactly 1/300 (0.003333 repeating, not 0.0033) AND verdict agreement at least 297 of 300, every other registered leg unchanged.

Pass 1 in attempt 2 read identically to attempt 1: headline 0.0433 (stored 0.0467, difference exactly 1 item = 1/300), including-uncertain 0.5000, uncertain 275 (stored 274), pristine headline 0.0132, falsified headline 0.0743 (stored 0.0811), exactly 3 verdict deviations (newsclippings:val:1378, val:3243, val:4934), agreement 297 of 300. CORRECTED GATE PASSED. Smoke agreement was 10 of 10 before it. Secondary descriptive reads did not run: the stageb and stagea_winner checkpoints were never delivered to the pod, so secondary_descriptive_only is empty.

Pass 2 ran both arms (575 rows in preds_loop_pass2.jsonl). Scoring used the registered paired resampling, 10,000 resamples, seed 20261122, and wrote loop-test-results.json.

### Loop-all arm (primary)

- Headline 0.1267; including-uncertain 0.4900; uncertain 224 of 300.
- Per class: pristine 0.0461, falsified 0.2095.
- Delta vs pass 1: +0.0833, interval [0.0433, 0.1267].
- Leg 1 (uncertain below 137): false. Leg 2 (headline above pass 1 with its paired interval above pass 1): true. Leg 3 (including-uncertain at or above 0.5000): false. Leg 4 (falsified headline at or above 0.0811): true.
- Strong form (headline at or above Stage A P0's 0.4300): false.
- Verdict: NOT SUPPORTED.

### Gated arm (ablation)

- Headline 0.1567; including-uncertain 0.4933; uncertain 210 of 300.
- Per class: pristine 0.0526, falsified 0.2635.
- Delta vs pass 1: +0.1133, interval [0.08, 0.15].
- Legs: 1 false, 2 true, 3 false, 4 true. Strong form false.
- Verdict: NOT SUPPORTED.

Both arms cut uncertain counts and lifted the headline with intervals above pass 1, and both failed the registered verdict on the same two legs: uncertain stayed far above the below-137 leg, and including-uncertain slipped just under the 0.5000 hold line (0.4900 and 0.4933). H-H is now TESTED on GPU and NOT SUPPORTED. Per the board note, the corrected-gate question is closed: attempt 2 was the one authorised second attempt, and its result stands either way.

## Companion read (loop mechanism companion, registered before Run 1)

Group D (the two pass-1 forms disagreed at THR_A), n = 275: pass-1 headline 0.0000, uncertain 275. Pass 2: loop-all headline 0.1236, gated headline 0.1236, uncertain 275 down to 210. Lift +0.1236 with 65 fewer uncertain.

Group A (the two pass-1 forms agreed at THR_A), n = 25: these are the 25 already-decided items. Pass-1 headline 0.52, uncertain 0. Pass 2 loop-all degrades them: headline 0.16, uncertain 0 up to 14. Pass 2 gated holds them exactly: headline 0.52, uncertain 0, lift 0.0. This is why the gated arm's overall headline (0.1567) beats loop-all (0.1267).

Interpretation, per the companion registration filed before the run: lift concentrated in Group D and not in Group A supports ARBITRATION over RE-READING A SHARED PRIOR. The second pass helps exactly where the first pass's two forms disagreed, and ungated re-reading actively harms items the first pass had already decided. The companion read supports the arbitration account of what pass 2 does.

## Run 3, W1 retrain: COMPLETE

Recipe-recovered from the recorded base, thaitea/laya-vision @ f2fe3c1, accepted by owner decision 2026-11-29 (base_model.safetensors 804,696,880 bytes, 416 tensors). train_mmf.py unmodified: full arm, soft_ce, vision frozen, 245 steps, seed 0, lr_encoder 1e-5, lr_head 1e-3, batch 8. Base identity gate passed (train file 980 records, trainable parameters 114,728,323).

Fingerprints, new against original: loss_first 1.8537 (original 1.7355); loss_last 0.0546 (original 0.0966); tune_macro_f1 0.6213 (original 0.6533, difference 0.0320, inside the registered 0.05 band); tune_accuracy 0.6190 (original 0.6571). Header check ok. Label: COMPLETE. Results file: w1-retrain-results.json.

## Run 2, sufficiency race: INCOMPLETE, no verdict

Judging completed: suff_probe.jsonl (300 probe items), suff_tune.jsonl (204 tune items), and preds_tune_pass1.jsonl (204 rows) are all in the pull. The readout did not finish before the capture: at 18:26 ET attempt 4 was still in readout_features (55:19 elapsed), X_probe.npy did not exist, and sufficiency-race-results.json was never written. The race kept running until the pod was destroyed at about 18:52 ET; if it finished in that window, its result exists only on the pod side and was not pulled. NO race verdict exists. The sensitivity refit governing any future readout is the second clarification (commit 0c04faa): the refit drops newsclippings:train:69749, newsclippings:train:69971, newsclippings:train:70063, newsclippings:train:70549 (numeric item-ID order, all falsified; refit set 200 items, 100 falsified and 100 pristine), superseding the lexicographic set.

## Permutation diagnostic: skipped under its own condition

The diagnostic (scale probe checkpoint at n_permutations = 4) was registered to run only if Run 1 and Run 2 both completed before the 18:30 capture. They did not, so it was skipped silently, as written. The labelling correction was logged as a decision line (perm_label_correction): if run later, it is reported under its own name, scale probe at k = 4, read against the scale probe's own pass-1 baseline (macro one-vs-rest AUC 0.5164), with Stage A's 0.5160 named separately as the Stage A checkpoint's baseline. It is never filed under the name D0.

## kubectl / NRP Jobs check: not attempted

No GPU-idle gap appeared during the session (the race held the GPU through to the capture) and the pull took priority. No Job was submitted, no PVC created, no hub setting changed. The Jobs route for the full-split run remains unprobed.

## W1 checkpoint: NOT pulled; preserved on the pod volume as a verified split

The checkpoint model.safetensors (804,696,880 bytes) could not be pulled through the browser: downloads fail near 100 MB (the whole file and a 100 MB part were both tried, with a wait and a retry; each reported the download did not finish). The small checkpoint files (result.json, vlm_agent_config.json, backbone/config.json, processor files) are in the pull.

The checkpoint is preserved on the pod's persistent volume as a verified 8-part split at ~/laya/w1_model_part-aa through part-ah (parts aa to ag 104,857,600 bytes each, part ah 70,693,680 bytes, total 804,696,880). Concatenating the parts reassembles to sha256 b7516e8a89d28e3d4f027c374d6bbb67c2ae6e35c6eea6071ab20c6d04ea2, exactly the checkpoint's own hash. The pull is owed at the next hub session, before the loss-masking audit re-gates: the audit's step-0 blocker is cleared in substance by Run 3, but it cannot re-gate until this checkpoint is off the volume in durable storage.

## What the pull contains

Run 1: preds_loop_pass1.jsonl, preds_loop_pass2.jsonl, preds_loop_smoke10.jsonl, preds_probe1.jsonl, results/loop-test-results.json, runlog.jsonl. Run 2 (in the run1 work directory): suff_probe.jsonl, suff_tune.jsonl, preds_tune_pass1.jsonl. Run 3: results/w1-retrain-results.json, runlog.jsonl, and the W1 checkpoint small files. Runner scripts: run_run1_attempt2.py, run_run1_score.py, run_run2_fixed.py. Logs: run1_attempt2.log, run1_score.log, run2_fixed3.log. Run 2 has no separate runlog file; it logged into the run1 runlog under LAYA_RUN_ID=run2. Unlike the first attempt, this session's prediction files are pulled and on this VM.
