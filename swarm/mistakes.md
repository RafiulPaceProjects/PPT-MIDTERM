# Mistakes & Issues Register — VisualNews / Verifier / Streaming Workstream

*Every issue in this workstream, in the format Rafiul set: **ISSUE →
EVIDENCE → SOLUTION** (or **STATUS: OPEN**). Classification follows his
framing: an **INTEGRITY DEFECT** is skipped + ledgered by the verifier;
a **DATASET PROPERTY** is census material — never a skip reason, never
a model feature (metadata ban: in October a source-metadata rule alone
scored 0.9150 — leakage, not signal). Full field evidence:
`finals/results/VISUALNEWS_FIELD_TEST_2026-11-22.md`; build history:
`finals/status/VERIFIER_BUILD_LOG.md`.*

---

## A. Workstream errors and design reversals

### A1. FALSE CLAIM: "VisualNews images are already on the Mac — nothing to fetch"
- **ISSUE:** An early working claim held that the full VisualNews image
  tree was already in the Mac workspace, so the NewsCLIPpings leg would
  need no fetching at run time.
- **EVIDENCE:** The main-run survey (2026-11-22) found the Mac's
  `data/raw/NewsCLIPpings/visual_news/origin/` tree contains exactly
  **4 images**, fetched one-by-one for an Oct 19 diagnostic
  (`acquisition_manifest.json` in `newsclippings_image_subset_v1`).
  October's NewsCLIPpings full-split numbers (val acc 0.5083, n=7,024)
  came from **streamed predictions**, not local files.
- **SOLUTION:** Plan rebuilt on the truth — images are consumed by
  streaming the official archive (`origin.tar`, 97,916,641,280 bytes,
  HEAD-verified). The correction is recorded in the run log and in
  MEMORY so no later session inherits the false claim.

### A2. SUPERSEDED PLAN: extract referenced images to disk
- **ISSUE:** The first field plan extracted the 5,943 val-referenced
  members from the 91 GB tar to pod disk (~1–2 GB).
- **EVIDENCE:** Rafiul's directive (2026-11-22): images stream in, are
  verified in memory, used, and discarded — nothing saved, to save
  space. The pod's disk (50 GB) also cannot hold the archive itself.
- **SOLUTION:** Stream-only design (`visualnews_stream.py`, tarfile
  stream mode `r|*`). Accepted consequence, documented: consumption is
  one-pass — the baseline and winner evaluations each pay one full
  stream pass. Range-resume from a ledgered offset (proven in the field
  test, sync ≤129 KB of scanning) is the recovery path, not re-reading
  disk.

### A3. TOOLING GAP: the stock baseline CLI cannot consume a stream
- **ISSUE:** The workspace baseline CLI loads images from disk paths;
  it has no way to accept an in-memory image from a stream.
- **EVIDENCE:** Established during run prep (2026-11-22) when the
  stream-only directive (A2) met the CLI's disk-path interface.
- **SOLUTION:** A custom streaming driver reuses the baseline study's
  own question construction and the same `agent.predict` calls, gated
  by a worker-equivalence check (stock worker vs in-process PIL predict
  must agree to <1e-4 on native probabilities) before any stream pass
  is trusted. The verifier module is the single source the driver and
  the notebook import.

---

## B. Module defects (caught by testing, fixed)

### B1. Missing stream timeout — a stalled server hangs the pass forever
- **ISSUE:** `stream_verified` opened HTTP streams with no timeout; a
  stalled or dead server would hang a real pass indefinitely.
- **EVIDENCE:** During synthetic testing, querying the local test
  server after shutdown hung the client with no error. (The hang was a
  test artifact — but it exposed a real missing timeout.)
- **SOLUTION:** `urlopen` now carries a **120-second per-read inactivity
  timeout** (not a total-transfer deadline — safe for a 91 GB stream).
  A stalled stream raises as a stream-level failure and the caller
  restarts/resumes the pass; bad members still never fail the pass.

### B2. Palette + byte-transparency images mishandled by direct P→RGB convert
- **ISSUE:** P-mode images carrying byte-transparency can be silently
  mishandled by a direct `convert("RGB")`.
- **EVIDENCE:** Field test window C (guardian tree): PIL emitted
  `UserWarning: Palette images with Transparency expressed in bytes
  should be converted to RGBA images` from the verifier's convert step
  (printed twice; PIL dedups repeats, so the exact count is
  unrecoverable — at least one occurrence, against 2 P-mode images
  censused in that window; 89 P-mode images across all windows).
- **SOLUTION:** Verifier change V-2 — P-mode images with `transparency`
  in info now convert via RGBA before RGB, per PIL's own guidance.
  Synthetic case N4 verifies the route with **no** PIL warning.

### B3. Oversize / decompression-bomb exposure — PIL only warns
- **ISSUE:** A corrupt or hostile header could declare an enormous
  pixel count; PIL's own DecompressionBomb threshold (~89.5 M px)
  merely warns, after which `load()` would allocate.
- **EVIDENCE:** Design review against the field census: the largest
  real image in 9,339 censused was 3.6 M px — no real payload comes
  anywhere near bomb territory, so a hard pre-decode refusal costs
  nothing on real data.
- **SOLUTION:** Verifier change V-1 — new skip reason
  `oversize_dimensions`: declared pixel count is checked from the
  header *before* `load()`; above `HARD_PIXEL_LIMIT = 200,000,000` px
  (~55× the field maximum) the member is skipped + ledgered. Synthetic
  case N5 proves the guard fires under a lowered limit and the same
  image verifies under the real limit.

---

## C. Real-data integrity defects (field test, 2026-11-22)

*Coverage: 3 windows of the real `origin.tar` — 29,583 members seen,
9,339 images censused, 58 val-referenced members verified.*

### C1. One undecodable payload — `decode_error` (count: 1 of 9,339, 0.011%)
- **ISSUE:** `origin/bbc/images/0422/267.jpg` (2,959 bytes; probe-B
  window offset 97,125,888, absolute ≈ 30,097,254,400) fails a full PIL
  decode outright.
- **EVIDENCE:** Field report §3, issue I-1. Not val-referenced.
- **SOLUTION:** By design — in a real pass this member is skipped and
  entered in the skip ledger with reason `decode_error`; the pass
  continues; accuracy is computed over the scored n and labelled as
  such. Referenced-image loss to integrity defects is tracking at 0%
  (58/58 verified), so any material skip count in a real pass is itself
  a signal to investigate, not accept.

### C2. Defect classes with real-data count ZERO (recorded deliberately)
- **ISSUE:** Truncated members, header-vs-bytes size mismatches,
  zero-size members, degenerate dimensions, empty members: **0 each**
  across all 9,339 censused images and 29,583 members.
- **EVIDENCE:** Field report §3 ("Nothing else") and §4 clean
  negatives.
- **SOLUTION:** None needed. The classes are exercised in the synthetic
  suite (truncated 1, degenerate_dimensions 1 in the 7-referenced
  fixture) so the skip paths are proven; the zero counts are the clean
  baseline against which a future anomaly becomes visible.

---

## D. Real-data dataset properties (census — NOT defects, NOT skips)

### D-P1. Format ≠ extension, at scale (154 of 9,339 censused)
- **ISSUE:** Files named `.jpg` whose bytes are not JPEG. True decoded
  formats across all windows: **JPEG 9,184 · GIF 85 · PNG 67 · BMP 2**
  — every non-JPEG was named `.jpg`.
- **EVIDENCE:** First found as a val-referenced BBC image:
  `origin/bbc/images/0241/463.jpg` @ tar offset 1,084,710,912 is a GIF;
  also `origin/bbc/images/0093/206.jpg` @ 1,531,603,968 (GIF), and
  guardian `.jpg` files decoding as PNG (e.g. `0180/964.jpg`,
  `0063/526.jpg`).
- **SOLUTION:** No fix to the data and none needed in the pipeline —
  the verifier decodes **by content** (full PIL decode +
  `convert("RGB")` in memory), so format never reaches the model and
  the extension is never consulted. A GIF→JPG transcode was considered
  and **rejected**: re-encoding is lossy, breaks comparability with the
  October baselines, and has nowhere to live in a stream-only design.
  The census records each verified image's true format instead.

### D-P2. The mismatch rate differs ~100× by source
- **ISSUE:** BBC window B (30 GB, full census): 149/3,028 non-JPEG
  (4.92%). Guardian window C (65 GB, full census): 3/6,233 (0.048%).
  BBC head sample: 2/78 (2.6%).
- **EVIDENCE:** Field report §4, P-2.
- **SOLUTION:** Documented as benchmark characterization (paper-worthy).
  Per the metadata ban it is never used as a feature, filter, or
  selection signal.

### D-P3. Mismatches cluster by directory — BBC `images/0455/`
- **ISSUE:** Nearly all window-B mismatch examples come from one
  directory, `origin/bbc/images/0455/` (25 examples logged before the
  example cap: GIF and PNG payloads throughout).
- **EVIDENCE:** Field report §4, P-3.
- **SOLUTION:** Census only; counts come from the format counters, not
  the capped example list. Not used as a signal (metadata ban).

### D-P4. Progressive JPEG is a per-source signature
- **ISSUE:** Guardian window: 6,227/6,233 images (99.9%) are
  progressive JPEGs; BBC windows: 18/3,106 (0.6%).
- **EVIDENCE:** Field report §4, P-4.
- **SOLUTION:** None — progressive encoding decodes identically through
  PIL (zero pipeline impact). Recorded as characterization, and as a
  standing warning: properties this source-separable are exactly why
  the metadata ban exists.

### D-P5. Sources ship different renditions
- **ISSUE:** BBC: largest payload 8,294,454 B, largest image 3,597,750
  px. Guardian: largest payload 105,672 B, largest image 309,504 px.
  Modes overall: RGB 9,236 · P 89 · RGBA 13.
- **EVIDENCE:** Field report §4, P-5.
- **SOLUTION:** None needed — the verifier's RGB conversion normalizes
  modes in memory. Recorded as characterization.

### D-P6. Repeated exact payload sizes (standardized BBC payloads)
- **ISSUE:** The modal smallest size, 2,959 bytes, recurs across many
  distinct BBC paths in both BBC windows; the largest size, 8,294,454
  bytes, appears at three different paths in window A alone
  (`0505/692.jpg`, `0491/529.jpg`, `0408/118.jpg`).
- **EVIDENCE:** Field report §4, P-6.
- **SOLUTION:** Census only. Size does **not** predict health — the
  single decode failure (C1) shares the modal 2,959-byte size with
  files that decode fine — so the verifier judges bytes, never sizes.
  No size-based filtering anywhere.

### D-P7. Animated / multi-frame images — frame 0 is judged
- **ISSUE:** GIF payloads (85 censused) may be animated; the pipeline
  decodes frame 0 (PIL's default) and frame 0 is what the model judges.
- **EVIDENCE:** Field report §4, P-7; the rule is also documented in
  the module's `verify_image_bytes`.
- **SOLUTION:** Recorded as a **methods note** for the paper — defined,
  consistent behaviour, not a defect. The exact animated share is
  unmeasured (see OPEN-2).

### D-P8. Archive layout: sources occupy large contiguous blocks
- **ISSUE:** All 20,289 file members in window A are BBC; all 3,028 in
  window B are BBC; all 6,233 in window C are guardian. Referenced
  density in BBC territory is ~0.19% (38 in 20,289); guardian — 47% of
  all referenced images — sits deep in the archive. (Ordering for
  usa_today / washington_post is an inference from alphabetical layout,
  labelled as such.)
- **EVIDENCE:** Field report §4, P-9.
- **SOLUTION:** The real passes are built around it: one full streaming
  pass, no early exit, offset-based resume bookkeeping, and progress
  reporting that never calls a partial pass a NewsCLIPpings sample.

---

## E. Open items

### OPEN-1. Stream throughput on the pod is unmeasured (field report R1)
- **ISSUE:** Observed throughput from the test VM via its egress proxy
  was ≈2.5 MB/s, implying ~10.9 hours per full pass at that rate — and
  the design needs two passes (baseline + winner).
- **STATUS: OPEN** — the pod's direct connection may be much faster;
  the rate must be measured in the first minutes of the first real
  pass and the budget decided on that measurement. Proven escalation
  if it is not faster: parallel range-segment streaming (header-sync
  entry works at arbitrary offsets, D-P8/field report §1).

### OPEN-2. Animated-image rate unmeasured (field report R3)
- **ISSUE:** The field census did not retain per-image frame counts, so
  the exact animated share of the archive is unknown.
- **STATUS: OPEN** (low risk) — frame-0 judging is defined and
  consistent with the October baselines; only the exact share is
  unknown. Measurable in the first real pass's census if wanted.

### OPEN-3. usa_today and washington_post territory unsampled (field report R2)
- **ISSUE:** No field-test window covered usa_today (1,343 referenced)
  or washington_post (948 referenced). D-P2 proves per-source rates
  vary ~100×, so their integrity/format profile is genuinely
  unmeasured.
- **STATUS: OPEN** — the verifier's rules are source-agnostic and
  content-based, so the risk is surprise, not mishandling: the first
  real pass is also their field test, and its skip ledger + per-source
  accounting will show it.

### OPEN-4. One-pass semantics (field report R4)
- **ISSUE:** A member missed through a mid-pass stream failure is
  recoverable only by re-streaming or by range-resume from the last
  ledgered offset.
- **STATUS: OPEN** (accepted design consequence of A2) — mitigated:
  the driver keeps scored rows on abort and resumes; range-resume is
  field-proven.

## PAPERORCHESTRA OPERATOR LESSONS (2026-11-22, noted at Rafiul's instruction)

How the baseline paper was run, what the operator (Muse) did wrong, and the
binding fixes for the final pass. Full requirements:
PAPERORCHESTRA_FINAL_PASS_REQUIREMENTS.md.

### PO-1. Bibliography never seeded
- **ISSUE:** The input bundle carried no dataset/model citations, so the
  paper shipped with 3 references and none for MMFakeBench, VERITE,
  NewsCLIPpings, or LAYA itself.
- **EVIDENCE:** literature_agent_output/citation_map.json holds exactly 3
  entries (Tu 2024 calibration; Qi 2024 SNIFFER; Pedregosa 2011 sklearn).
- **FIX (final pass):** seed a required-references list into the bundle;
  source NewsCLIPpings + LAYA citations via Semantic Scholar — never invent.

### PO-2. Published benchmark numbers not source-checked in the bundle
- **ISSUE:** §4.6 mixes regimes (GPT-4V Standard 51.0 beside LLaVA
  MMD-Agent 49.9; LLaVA Standard is 25.7) because the agent assembled
  published numbers itself.
- **FIX (final pass):** put a verified benchmark table in the experimental
  log; the paper cites the table, not its own search.

### PO-3. Author block left blank
- **ISSUE:** No author details in the bundle → the draft invented
  "Ambitious AI Researcher / AI Research Institute."
- **FIX (final pass):** bundle carries Rafiul Haider, Pace University,
  Analytics Capstone Fall 2026 (CRN 72369), Team 3 names.

### PO-4. Environment and budget not pre-flighted
- **ISSUE:** Run #2 stalled on a missing LaTeX compiler (installed
  mid-run) and on the Gemini key hitting its cap (402, topped up mid-run).
- **FIX (final pass):** pre-flight checklist before launch — toolchain
  present, key balance vs the $10 cap, Semantic Scholar pacing in place.

### PO-5. Run #1 died silently, unmonitored
- **ISSUE:** The first run stopped during Literature Review with no error;
  only an after-the-fact watchdog noticed.
- **FIX (final pass):** liveness monitoring from minute one, alert-only.

### PO-6. Verification was post-hoc, not a gate
- **ISSUE:** Numbers verified (all matched) but the 6 flags were found
  after the PDF existed.
- **FIX (final pass):** pre-delivery gate — citations present and
  claim-matched, byline real, benchmark lines sourced, amendments
  (b)/(c)/(d) disclosed, VERITE local-vs-official phrasing, CI units —
  checked BEFORE delivery, not after.

### CAL-1. Calibration reported in-sample; fitted temperature does not transfer
- **ISSUE:** The calibration stage fitted the choice temperature (8.4214)
  on the calib split and reported ECE on the same split (0.2664 -> 0.0865).
  On held-out val the raw winner already scores ECE 0.1056, and applying
  the calib temperature degrades it to 0.3955. Split-half on val (fit on
  500, measure on the disjoint 500) gives T = 1.65 and ECE 0.0994 -> 0.021:
  a temperature is a property of model x distribution, not of the model.
- **EVIDENCE:** CALIBRATION_FINDING_2026-11-22.md (parent audit, all
  numbers recomputed from stored predictions; QTYPES mapping verified in
  the library source: choice = 0).
- **STATUS: FIXED BY DISPOSITION** — H5 verdict stands as registered with
  the qualification recorded in the bundle; the Space ships raw
  probabilities (T = 1.0); the same fit-then-validate-on-held-out rule is
  pre-applied to the NewsCLIPpings pack.


---

# LAYA study mistakes log (added 2026-11-29)

The study-wide register: every issue hit across the V1 run, the V2
probe and uplift work, the Colab bundle, and the hub runs. Format per
entry: what happened, why, the solution, and a status. The
workstream register above stays as its own record; this section does
not replace it.

## Scorer fitted-read defect and the retracted evidence win (2026-11-23)

- What happened: the Stage B scorer kept its thresholds in a module-level dict that its main routine overwrote with Stage B's fitted thresholds (0.5456 and 0.52), and its verdict function read that global. The cross-stage block then rescored Stage A at the wrong thresholds, collapsing Stage A P1A headline accuracy from 0.4500 to 0.0633 and printing a stored cross-stage delta of +0.4367. An earlier generation of the same numbers (Stage B delta +0.2483, the "+24.8 evidence win") had already circulated in chat and in a status note.
- Why: one shared global held two different stages' thresholds, and the cross-stage read silently inherited the wrong pair.
- Solution: a full scorer audit recomputed every Stage A and Stage B figure from the canonical prediction files through one code path, thresholds passed explicitly. The corrected cross-stage P1A delta is +0.0500 with a paired resampling interval of [-0.0533, +0.1533], and the n = 300 generation is frozen with SHA-256 hashes in a manifest; the n = 298 generation is superseded wherever it differs.
- Status: closed.

## Stage B pristine collapse (2026-11-23)

- What happened: the Stage B evidence model's choice head labeled 294 of 300 probe items pristine, and falsified accuracy under headline accounting was exactly 0 of 148 in all three evidence strata. The 0.5000 headline was carried entirely by pristine items (150 of 152 labeled pristine and decided); P1B labeled all 300 items pristine and scored exactly the pristine base rate.
- Why: evidence training mostly taught the model to commit, and to commit to "pristine"; no Stage B fake probability reached its fitted threshold on any item (range 0.4986 to 0.5031 against 0.52), so the 4 falsified labels were all nulled by arbitration.
- Solution: the collapse is reported as a result, not hidden by the headline. Both accountings (headline and including-uncertain) are co-primary wherever Stage B is reported, and any citation of the 0.5000 headline must carry the falsified-accuracy figure beside it.
- Status: closed, as a diagnosis with a standing reporting rule.

## Truncated checkpoint, Amendment 14 (2026-11-23)

- What happened: the pulled VERITE ADAPTED checkpoint (adapted_245/model.safetensors) was found truncated: 76,247,040 bytes on disk against a safetensors header describing data ending at 804,645,400 bytes. The adapted_490 pull was empty, and no Hugging Face copy exists.
- Why: the file was pulled from a pod without a size or hash check, so a partial transfer looked like a complete checkpoint.
- Solution: the registered fallback was used. ADAPTED was retrained with the exact registered recipe (245 steps, seed 0); its training receipt matched the original run to full float precision, and the retrained checkpoint's held-out labels agreed with the original stored predictions on 200 of 200 items. The standing rule bought by this incident: every checkpoint save and pull is verified by size and hash read-back.
- Status: closed.

## W1 checkpoint lost on a terminated pod (found 2026-11-24)

- What happened: the W1-trained checkpoint (train_S, MMFakeBench Phase 3) existed only on a terminated drilldown pod and was never pulled. Five of the six checkpoints the loss-masking audit needs are present and header-complete; this one is absent, and the audit is blocked at step 0.
- Why: same failure species as the truncated checkpoint: trained state living in one place, on one pod, unverified and never copied out before the pod died.
- Solution: the registered fix is Run 3, a board-passed retrain (245 steps, soft_ce, recorded recipe) whose finished checkpoint is header-checked (804,696,880 bytes, 416 tensors) before the audit re-gates.
- Status: open. The retrain is registered and scheduled on the hub after Run 1; until it lands, the loss-masking audit stays blocked.

## CAL-1: calibration fitted on one split failed on another (2026-11-23)

- What happened: a choice temperature of 8.4214 fitted on the calibration split improved that split's ECE (0.2664 to 0.0865) but made held-out calibration worse: ECE 0.1056 raw against 0.3955 at the fitted temperature. (Also entered above as CAL-1 in the earlier register's format.)
- Why: the calibration split is drawn from the training distribution, so its fit encodes that distribution's overconfidence and does not transfer to held-out data.
- Solution: a split-half check on the same held-out predictions repaired it: a temperature fitted on one 500-row half (T about 1.65) improved the other half's ECE from 0.0994 to 0.021. Both packs ship at T = 1.0, the exact evaluated model, with the matched fit documented as the deployment alternative. The qualification CAL-1 travels with the H5 verdict wherever it is stated.
- Status: closed.

## Phase 3 AUC recompute discrepancy (2026-11-23)

- What happened: the stored MMFakeBench Phase 3 read carries noul AUC 0.8730 and accuracy 0.7967; recomputing from the stored outputs gives AUC 0.8775 and accuracy 0.8033. The two reads do not agree, and the mechanism behind the difference is unidentified.
- Why: unknown. No step in the stored pipeline has been shown to produce the difference.
- Solution: none yet. The value is flagged DISPUTED in the numbers registry and is never cited as settled.
- Status: open. It waits on an identified mechanism; until then the stored figure and the recompute are both reported with the dispute named.

## Two unverifiable figures (standing flag)

- What happened: two numbers on file cannot be traced to any stored artifact: the winner validation macro-F1 0.7571 and the NewsCLIPpings Phase 3 ECE 0.0421. The swarm re-flagged both as recently as 2026-11-29.
- Why: the numbers were recorded without the artifact that produced them, so no recompute can confirm or refute them.
- Solution: both carry a standing UNVERIFIABLE flag in the registry and must not be cited. They are kept on file as the local proof that a circulating number needs a provenance tag.
- Status: open, as a permanent flag. Nothing is waited on; the rule is that they are never used.

## VERITE full-set read inflated by construction (2026-11-23)

- What happened: the VERITE full-set ADAPTED read is 0.4725, far above the held-out read of 0.330, because 801 of the 1,001 full-set rows are on ADAPTED's own train and tune side.
- Why: the full set mixes fitted rows with held-out rows, so the number measures memory as well as transfer.
- Solution: the clean read is the held-out 200 (ADAPTED 0.330), and the full-set figure is never quoted without its inflation note attached.
- Status: closed, as a standing reporting rule.

## Arms P1A and P2A numerically identical (resolved 2026-11-23)

- What happened: arms P1A and P2A came out numerically identical in both Stage A and Stage B, reproduced exactly from the prediction files, which looked like a pipeline bug copying one arm's outputs into the other.
- Why: it was settled after the scorer audit (board item G10): the identity is by data, not a bug. The two arms' inputs produce the same predictions on this probe.
- Solution: the G10 resolution is recorded in v2_probe/G10_RESOLUTION.md and carried in the final record, so the identity is not re-investigated as a defect.
- Status: closed.

## stageb_calib_fit.json missing from the bundle (2026-11-27)

- What happened: audit_scorer.py reads stageb_calib_fit.json at import to set THR_B, but the file exists nowhere in the Drive bundle, the inputs folders, the checkpoint folders, or the GitHub repo. The Colab bundle could not import the scorer until the file was recreated.
- Why: a load-bearing fitted-threshold file lived only as prose: its values are stated in audit_scorer.py's own docstring ({"threshold": {"pair_only": 0.5456, "evidence": 0.52}}) and were never saved as an artifact beside the code.
- Solution: the file is recreated from the docstring values at the work directory in every new session before the helpers run, and the step is written into the bundle manifest. Run 1 uses THR_A (0.5, 0.5), so the gap never touched Run 1 numbers; it only blocked the import. The recreated file is also packed into the hub bundle.
- Status: closed, with the recreate step standing in the manifest.

## The 204 against 200 tune carve (2026-11-27)

- What happened: the Amendment 15 carve as the study built it holds 204 tune items, but the sufficiency race registration and its PRD state exactly 200, and the Colab notebook asserts 200. All 204 were staged.
- Why: the carve was built first and counted later; the registration froze a round number the build did not match.
- Solution: none applied yet, on purpose. Picking a 200 subset would invent a selection rule after the fact, so the honest fix is a registration decision: register all 204, or state a rule for 200, before Run 2 scores anything.
- Status: closed 2026-11-29. The owner decided on 2026-11-29 at 14:10 ET: the race fits on all 204 items. The amendment is filed in writing before any race output exists (swarm_tests/sufficiency-race/AMENDMENT_204_2026-11-29.md), with a descriptive sensitivity refit on the 204 minus the last 4 items by item-ID order; if the winner flips between the two fits, the race result is reported as fit-set-sensitive. Finding a556613a resolved; changes row 71634433-b8af-4468-8d48-8bd244ff4c33.

## W1 base-provenance question (2026-11-27)

- What happened: the W1 retrain PRD bans substitute bases and names the public thaitea/laya-vision repo as an example of what may not be used. But mainrun_log.md records the original run's base as exactly that repo, "Base checkpoint snapshot (thaitea/laya-vision @ f2fe3c1)", and the downloaded file at that revision matches the repo hash and every value the Run 3 identity gate checks.
- Why: the PRD line was written to ban look-alike bases and other revisions, but as written it also names the recorded original.
- Solution: the evidence is assembled in the bundle manifest (log line, revision f2fe3c12cb6d04c59d8a190250bf3fb40fc828dc, matching sha256, matching config), and the gate now rests on that recorded evidence. The owner's word is recorded as the decision to accept the evidence, not as the evidence itself.
- Status: closed 2026-11-29. The owner decided on 2026-11-29 at 14:10 ET: thaitea/laya-vision @ f2fe3c1 is accepted as the original base on the recorded evidence (the mainrun_log.md line, the full sha256 verified in the JupyterHub pod today on the 804,696,880 byte file, the config match, and trainable count 114,728,323). Run 3 output is named "recipe-recovered from the recorded base", per plan v2. Finding f014ad3e resolved; changes row 69ee9c8d-31e5-4f7e-b0a1-de0725347ad2.

## Dest-map basename flattening bug (2026-11-27)

- What happened: the first Colab extraction pass flattened image destinations to basenames. It left 265 flat files in probe_images/, hit 33 name collisions, and put only 16 of 300 probe items at their correct image_path, so the inputs gate could not pass.
- Why: the extraction cell rebuilt the destination map by file name alone, throwing away the relative folders that make destinations distinct.
- Solution: the dest map was rebuilt preserving the relative path from the folder name onward (297 distinct probe destinations, 169 distinct scale destinations) and the extraction re-ran: probe 300 of 300 and scale tune 204 of 204 verified at their image_path, none missing. The fix is committed in colab_extract_cell.py; the 265 flat extras are harmless and still noted in the manifest.
- Status: closed.

## Colab free GPU refusals blocked Run 1 (2026-11-27)

- What happened: Colab refused a free T4 GPU three times in one afternoon (usage limits), and Run 1's model loading hard-codes CUDA, so the ready, gate-passed loop test could not run on the Colab route at all. Nothing was scored and nothing was spent.
- Why: free-tier GPU supply is rationed and the account had hit its limit; the CPU runtime cannot substitute for code that requires CUDA.
- Solution: the route changed. The notebook was left open and ready on the Mac, and the runs moved to the NRP JupyterHub A100 (see the hub entries below), where the same bundle and gate apply.
- Status: closed, superseded by the hub route.

## Hub token stored with a misspelled header name (2026-11-27)

- What happened: every authenticated call to the hub API came back 403, and the server API answered with a login redirect, even though the token itself was entered correctly more than once. Reading the stored credential's metadata showed its placement saved as a custom header named "Authorizatioo", so the hub never saw an Authorization header.
- Why: the save path corrupted the header name; the user's entries were fine each time.
- Solution: work proceeded through the already signed-in Chrome on the Mac, which needs no token. A corrected setup page was generated and verified to decode to "Authorization" before being sent, but it was never submitted, so the API door stays shut and Chrome is the working door.
- Status: closed for the runs, by the Chrome route. The token door itself remains unsubmitted.

## First A100 spawn timed out in queue (2026-11-27)

- What happened: the first server spawn sat at 88 percent with a scheduler warning (0 of 536 nodes available, 286 short on GPU) and then timed out; the hub reported the server stopping. No GPU was ever reached.
- Why: a hard NVIDIA A100 requirement queues behind that one model on a full cluster; it was a capacity wait, not a broken request.
- Solution: respawn when the cluster has room. Today's spawn (2026-11-29) with the same picks started in about 4 minutes and verified an A100-SXM4-80GB. Files were never at risk; the home volume persists across spawns.
- Status: closed.

## 805 MB single-file upload too large (2026-11-29)

- What happened: sending the scale_probe checkpoint (804,696,880 bytes) to the hub workspace as one file failed with a payload-too-large error (HTTP 413); nothing was published.
- Why: the storage route has a per-file size limit well under 805 MB.
- Solution: the checkpoint travelled in the same 9 parts used for the Drive staging (8 parts of 94,371,840 bytes plus one of 49,722,160), was reassembled in the pod, and verified against its known fingerprint (sha256 starting 7f2566dc, 416 tensors) before any run could use it.
- Status: closed.

## No Hugging Face write token on this machine (standing)

- What happened: the VM holds no Hugging Face write token (checked repeatedly, last on 2026-11-27). The two checkpoints that live only locally (scale_probe and stageb) cannot be pushed to Hugging Face from here, and no hub or Space upload route through Hugging Face can start from this machine.
- Why: the token was never provided; read access works, write access was never set up.
- Solution: none yet. Checkpoints move by chunked Drive staging and by direct part uploads instead, which is slower and manual.
- Status: open. It waits on Rafiul providing a write token.

## Similarity audit blocked on an incomplete encoder download (2026-11-24)

- What happened: the similarity audit's frozen snapshot checks out and the VERITE held-out images are local, but the CLIP encoder cache holds only a config file and an incomplete blob of 425,918,775 bytes for openai/clip-vit-base-patch32, the one encoder the PRD names. Separately, the NewsCLIPpings probe images are not stored locally at all; they were streamed from the VisualNews origin tar by design.
- Why: the encoder download was interrupted and never finished, and no approved network window has been opened to finish it.
- Solution: the audit script is written and ready (similarity_audit.py). One owner-approved network window finishes the encoder download and makes one tar stream pass, VERITE leg first. Whether hub pods have usable internet egress is being tested in today's hub verification, which may answer where the window can run, but the decision itself is still the owner's.
- Status: open. It waits on Rafiul's yes to one network window.

## Gate fail: calibration file in the wrong folder (2026-11-29)
- What happened: the hub Run 1 gate failed its scorer import check. audit_scorer.py reads stageb_calib_fit.json from its own code folder, and the bundle copy sat in the work folder instead.
- Why: the file was placed where the Colab session kept it, and the scorer's own-folder read was never checked until the gate's import test.
- Solution: copy stageb_calib_fit.json into run1/inputs/code/ beside the scorer. The gate now tests the import directly, so this class of miss is caught before any judging.
- Status: closed (fix applied; the re-run gate is the verification).

## Checkpoint never assembled in the pod (2026-11-29)
- What happened: the gate's checkpoint integrity check found no model.safetensors. Eight of the nine checkpoint parts had downloaded; part-ai had not when the run started.
- Why: the start order arrived before the parts step finished, and assembly was a separate manual step.
- Solution: download part-ai, join all nine parts, and verify size 804696880, sha256 prefix 7f2566dcff5d02f0, and 416 tensors before the gate runs.
- Status: closed (fix applied; the re-run gate is the verification).

## dest_map carries VM absolute paths (2026-11-29)
- What happened: image extraction in the pod died on its first member with a permission error. The destination paths in dest_map.json begin with /home/hatch, this VM's home, which the pod cannot write.
- Why: the dest map was built on the VM with absolute paths, and the first extractor used them as given.
- Solution: extractor v2 re-roots every destination under the pod inputs folder by its probe_images or scale_tune_images marker before writing.
- Status: closed (fix applied; verified when extraction completes with missing=0).

## Rice archive extraction crawl, bypassed through Drive (2026-11-29)
- What happened: image extraction in the hub pod streamed the VisualNews origin.tar (about 98 GB) from Rice at about 4.7 MB per second. After an hour it held 15 of the 466 wanted images, all from the earliest source block, and at that rate the full pass would outlast the pod.
- Why: the archive is consumed in one sequential stream by design, and this route's throughput is what it is; the wanted images sit spread across the whole archive, so a slow stream starves the run at the start, not the end.
- Solution: bypass the stream for the images that already exist extracted. The Colab session's verified extraction (probe 300 of 300, scale tune 204 of 204) sits on the owner's Drive; those files are being pulled down, packed, and sent into the pod directly, with the tar stream kept as backup until the pod counts verify.
- Status: closed (2026-11-29). The Drive pull completed with zero failures; the destination check against dest_map found all 466 wanted files present (the 300 probe items use 297 unique images and the 204 tune items use 169, because some items share an image), and the pod verified the same counts in place, 297 and 169, before the tar stream was killed.

## laya package install used a wrong commit hash (2026-11-29)
- What happened: the first install attempt of the pinned laya package in the hub pod used a wrong 40-character commit hash and failed (git exit 128, "not our ref"). No package was installed and nothing was scored.
- Why: the hash was written from memory of the pin instead of from the notebook that carries it.
- Solution: the notebook pins the short hash 9e1e2419; the retry with that hash succeeded, and import laya and load_vlm were verified in the pod before any run step used them.
- Status: closed (retry succeeded; imports verified).

## Processor folders shipped without preprocessor_config.json (2026-11-29)
- What happened: Run 1 stopped at the stage 2 smoke test. The scale probe checkpoint would not load: transformers 4.51.1 AutoProcessor looks for preprocessor_config.json in the processor folder, and none of the four bundled checkpoints carries one. No items were judged.
- Why: the bundle copied the processor folders as the original runs left them (chat template, processor_config.json, tokenizer files). The original environment loaded them as they were; this transformers version requires the separate file.
- Solution: the missing file's contents already sit inside each folder's own processor_config.json under the image_processor key. The fix writes preprocessor_config.json as that block, verbatim, in the pod, for every checkpoint, and verifies AutoProcessor loads Idefics3Processor before the smoke test re-runs. No values are changed; it is a format repair.
- Second layer, found the same day: with the file written, loading failed one step later in the tokenizer, and then once more on a duplicate. The checkpoint folders carry the old library's save format in three places: tokenizer_config.json stores extra_special_tokens as a list where this version expects a dictionary, and processor_config.json nests the image_processor block where this version wants it only in preprocessor_config.json. The verified repair, tested on this machine under the pod's exact library version (4.51.1) before anything was sent: convert the list to the dictionary using the official Idefics3 attribute names (end_of_utterance_token, fake_image_token, image_token), remove the nested block from processor_config.json, keep the originals as .orig files. Proof it changes nothing: the processor loads as Idefics3Processor, and a sample string holding all three special tokens encodes to ids identical to the checkpoint's own raw tokenizer file, the three tokens keeping their original ids (49190, 49279, 49189).
- Third layer, found the same day: with the processor repaired, model construction failed on the laya code itself: it passes dtype to the model builder, a spelling transformers 4.51.1 does not accept. The aligned route, installing the study's recorded transformers 5.19.0 in the pod, loaded the pristine files on this machine but failed in the pod at import time: 5.19.0 requires torch.accelerator, which the pod's torch 2.5.1 does not provide. The machine-side check had let torch float to 2.15, so it passed here and failed there; the miss cost one pod cycle. Resolution: the pod pair is the pod image torch 2.5.1+cu124 with transformers 4.57.6 plus the format repairs above, verified on this machine as a pair with torch pinned at exactly 2.5.1 before anything was sent. The three patterns from this saga (checkpoint processor format, version pairing, environment alignment order) are filed as lessons in the research brain the same day.
- Status: CLOSED (2026-11-29). The pod ended the day on the fully aligned stack, the study's recorded torch 2.14.1+cu130 with transformers 5.19.0 and the processor folder pristine, no repairs in place; under that stack the predict probe passed (val:52 verdict matched the stored read) and the smoke test agreed 10/10. The 4.57.6 pair named above was superseded on the way when its predict path failed on a second call-shape mismatch in the same saga. The one item this saga leaves open, the pass-1 reproduction gate failure, is not a processor issue; it is filed as its own entry below and as a finding in the research brain.

## Run 2 tune item files missed at bundle assembly (2026-11-29)
- What happened: Run 2 (the sufficiency race) could not start in the pod. Its tune item files, scale_tune_items.jsonl and scale_tune_records.jsonl, were never in the Colab bundle assembled on 2026-11-27, so the 204 tune items' ids, captions and gold labels never reached the pod. Only their 169 images did, delivered later through the Drive bypass. Run 2 was blocked a second way as well: its dependency gate requires Run 1 results, which do not exist after the Run 1 gate failure.
- Why: the bundle manifest was built from the Run 1 and Run 3 file lists. Nobody checked Run 2's Setup 3 inputs against the manifest, so the two files Run 2 alone needs were missed silently; the gap surfaced only when Run 2's turn came, at the end of the pod day.
- Solution: any future bundle manifest is checked against EVERY registered run's setup inputs, not only the first run's, and the check is read back before the bundle is called complete. The two files are small; a corrected bundle is a short job.
- Status: pack verified on this machine 2026-11-29 (evening): the two files were in the local staging inputs all along (204 items, golds 104 falsified / 100 pristine; 408 records covering every item; sha256 items 9cab621609c358ef, records c9fd2dd412b47f90) and their 169 unique images match the set already delivered to the pod 169 of 169. Packed as hub_transfer/run2_items.tar.gz (30,925 B). Still open until the pack is delivered to the pod and Run 2's step-0 input check passes in a live session; the Run 1 dependency gate is the other, separate blocker.

## Pass-1 reproduction gate failed by one item (2026-11-29)
- What happened: Run 1 ran on the study's recorded stack in the pod (torch 2.14.1+cu130, transformers 5.19.0, processor pristine). The predict probe passed (val:52 verdict matched the stored read, probabilities 0.4995/0.5005) and the smoke test agreed 10/10. The pass-1 reproduction gate then FAILED: session headline 0.0433 against stored 0.0467, a difference of 0.0034 against a tolerance of 0.0033; uncertain 275 against 274; falsified headline 0.0743 against 0.0811; pristine identical at 0.0132. Exactly 3 verdicts of 300 deviated (val:1378, val:3243, val:4934). Pass 2 never ran, so H-H is untested on GPU.
- Why: not settled. The checkpoint's probe reads are coin flips, probabilities sitting at the decision line, so a one-item headline miss is inside the jitter of the reads themselves; whether the tolerance is too tight for such reads or the runtime still differs from the original in some small way is a board question.
- Solution: no retry was attempted. Plan v2 allows one reproduction-gate attempt per runtime per day, and a second attempt needs a prior board note. The resolution path is that board note, on tolerance versus runtime, before any second attempt on any runtime.
- Status: open, waiting on the board note.

## Internal review findings logged the day they were found (2026-11-29)

Source for every entry below: swarm/consult/REVIEW_FINDINGS_2026-11-29.md.

### Amendment 1 makes kill condition K2 certain
- What happened: the design-pass precondition marks 6 of the 8 frozen systems design-pass on legs 1 and 2, and no system on the list states a target risk (leg 3). At most 2 systems (SCPO, MERIT), both on MMFakeBench, can ever fail a leg; the coverage floor requires 3 systems across 2 benchmarks.
- Why: the precondition and the frozen list were adopted separately; nobody composed them against K2.
- Solution: owner decision to record K2 as met by construction and move the lead as K2 prescribes (N1 provenance restatement, inward audit). Drafted in the route file, not adopted.
- Status: open, owner decision.

### The leg 1 band is calibrated on the uncitable table
- What happened: the band edges (12.00, 15.67) were copied from applied-rule reads. Under the specified rule the Stage B collapse grades zone B (7.33) and the edge-setting arm grades zone C (15.33).
- Why: the band was adopted before the tempered rescoring landed, and the rescoring did not re-open it.
- Solution: validate legs 1 and 2 on constructed controls (oracle abstention, matched random abstention, a synthetic collapse ladder) and report an operating characteristic. The survival line of 2.00 points is unchanged.
- Status: open, desk work, $0.

### The successor control cannot fire
- What happened: the no-arbitration forced read has lost-correct zero by definition, so it tests code paths, not leg 2's false-alarm rate on benign abstention.
- Why: "clean by construction" was satisfied by removing the mechanism, which also removes the test.
- Solution: add constructed benign-abstention controls beside it (same entry as above).
- Status: open, desk work.

### CAL-1 raw ECE 0.1056 printed where stored files give 0.1060
- What happened: record sections 2.3 and 7, paper v0.5.0 line 321 and the short paper print 0.1056.
- Why: the value came from the finding text, not the stored metrics file.
- Solution: errata appended to swarm/LAYA_FINAL_RECORD.md; paper two and any paper-one errata page cite 0.1060.
- Status: closed in the record; open in the papers.

### Winner tune read does not reproduce
- What happened: receipt 0.7389 (78 of 105) against 0.6261 (67 of 105) for the same checkpoint on the same items in the paired pass.
- Why: not settled; no per-item file behind the receipt.
- Solution: re-judge the winner on the 105 tune items in the next GPU session (tune is outside the test closure), writing per-item predictions.
- Status: open, GPU session.

### Ranking registration text defects
- What happened: Gate 1 clause 3 tests AUC against 1.0 as written; two outcomes are unassigned; ranking arms see about 0.5 cross-class pairs per step; Gate 2 cuts a shift-invariant score at 0.5. The registration also does not cite the October frozen-feature probe (NewsCLIPpings test AUC 0.598).
- Why: written in one pass on 2026-11-29 without a pair-count check.
- Solution: errata 2 appended to the registration naming the defects; repairs drafted in the route file for owner amendment before any run.
- Status: open, owner decision before the run.

### Board errata corrected in place
- What happened: DEEP_MATH_REVIEW_BOARD_2026-11-29.md errata items 1 to 6 were "corrected in place in the original text", against the standing rule.
- Why: the supplement treated numeric corrections as typo fixes.
- Solution: the original strings are recoverable from git history (commit before d2a00db); no further in-place edits.
- Status: closed by disclosure; recorded here.

## 2026-12-03: LLaVA-1.6-34B validation score printed as a test score

- What happened: the short paper's Protocol A table (finals/paper/versions/short-v1.0.x) and poster v3 listed LLaVA-1.6-34B standard prompting at 25.7 macro-F1 on the official MMFakeBench test. 25.7 is its VALIDATION macro-F1; its TEST macro-F1 is 25.4 (benchmark paper Table 2 as copied in finals/results/competitors_mmfakebench.md; the verified-number registry also tags 25.7 as validation).
- Why: the comparison table took the first column of the source row.
- Solution: poster v3 now prints 0.254 (commit with this entry); the all-in-one notebook loads 25.4 from competitors_mmfakebench.md and asserts it. The short paper's table is not edited here; its fix is owed in the paper source. LAYA's standing does not change (still second, above every verified system except MMD-Agent).
- Status: open for the short paper only.

## How this log is kept

Every new issue in a run gets an entry in this file the same day,
with what happened, why, the solution, and a status: closed, or open
with what it waits on. Nothing is deleted; a closed entry stays as
the record of the fix. During hub runs, the live source is the pod's
run log (runlog.jsonl), where every step and decision is written as
it happens; entries here are distilled from it and from the run
records at close-out.

