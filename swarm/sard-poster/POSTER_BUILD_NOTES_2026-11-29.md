# SARD poster build notes, 2026-11-29

Print deadline: December 2, 2026 (owner order, 2026-11-29 19:40 ET;
December 2 is the printing final date). Event: Seidenberg Annual
Research Day, December 11, 2026.

## Files

- Build source: `poster_2026-11-29.py` (matplotlib), beside this file.
- Print file: `poster_2026-11-29.pdf`, 48 x 36 in landscape, one page,
  about 49 KB, vector text.
- Preview rendered and read during the build: `preview_2026-11-29-1.png`.
- The earlier draft is preserved untouched: `poster.tex` and
  `poster.pdf` (2026-11-25). The new build keeps its layout family
  (navy title band, orange accent line, three columns of blocks,
  navy footer) and its palette.
- Build route note: an editable LaTeX source exists (`poster.tex`),
  but no TeX toolchain is installed on this VM (no pdflatex, xelatex,
  latexmk, or tectonic). The print build was therefore produced from
  the matplotlib source above, in the same layout family. If a TeX
  route is wanted later, the panel texts in the Python source are
  the current wording of record.

## Size assumption, stated as an assumption

48 x 36 in landscape is ASSUMED. SARD publishes no required poster
dimensions in anything on file. The size-confirmation email to the
organiser (Prof. Sung-Hyuk Cha) is drafted and still unsent; sending
it is owner-gated. If the confirmed size differs, the build script
takes the new page size at the top of the file and every panel
reflows from the same content; allow one re-render and one preview
check after any size change.

## Content sources, per panel

All numbers are verified reads from the study record. Fitted-arm
rows are the tempered rescored values only; no recorded applied-rule
fitted row appears anywhere on the poster.

- Title, authors, headline strip (0.6020 vs 0.2037): paper v0.5.0
  record in `LAYA_FINAL_RECORD.md`; aggregated in
  `AGGREGATED_RESULTS_2026-11-29.md` section 3.
- The question; how each item is judged: study design in
  `LAYA_FINAL_RECORD.md` and the final hypothesis file
  `FINAL_HYPOTHESIS_2026-11-26.md` (three-number headline rule from
  the deep math review board, `math_audits/DEEP_MATH_REVIEW_BOARD_2026-11-29.md`).
- Hypothesis ledger: H1 to H5 verdicts from
  `AGGREGATED_RESULTS_2026-11-29.md` section 4; H-H loop verdict and
  companion read from the 2026-11-29 pod capture
  (`POD_CAPTURE_2026-11-29.md`: loop-all headline 0.1267, gated
  0.1567, uncertain 224 and 210 against the bar of under 137;
  research-brain findings 7ebc59bd and 949a9898); race INCOMPLETE
  from the same capture (readout unfinished at capture, no verdict);
  final hypothesis under test from `FINAL_HYPOTHESIS_2026-11-26.md`
  as amended by `FINAL_HYPOTHESIS_AMENDMENT_1_2026-11-29.md`.
- MMFakeBench panel: test read 0.6020, interval [+0.3853, +0.4108]
  from the final record, re-verified by
  `math_audits/MMFB_RESIMULATION_2026-11-29.md`; comparators are the
  papers' own test tables as closed 2026-11-24; exposure note and
  the receipt status of the 0.7389 tune read from the M1 exposure
  ledger, `reviewer_m1/EXPOSURE_LEDGER.md` (repo copy under
  `swarm/reviewer_response_2026-11-29/reviewer_m1/`).
- NewsCLIPpings panel: trained 0.5104 vs baseline 0.5141 and the
  scale probe 0.0467 with 274 of 300 uncertain from the final
  record; ranking diagnosis (macro one-vs-rest AUC 0.47 to 0.54 on
  NewsCLIPpings and VERITE, 0.8372 on the MMFakeBench test read)
  from `math_audits/WHY_MMF_WON_2026-11-29.md` as corrected by its
  errata (validation AUC 0.9302 governs); October frozen-feature
  probe AUC 0.598 as a recorded prior, graded in
  `consult_verification_2026-11-29/VERIFICATION.md`.
- VERITE panel: held-out 200 reads (0.285 / 0.320 / 0.325 / 0.330)
  and the inflated full-set 0.4725 from the final record;
  out-of-context per-class inversion (TRANSFER 0.3920 [0.3174,
  0.4667], ADAPTED 0.3810 [0.2978, 0.4643], base and evidence at
  chance) from `consult_verification_2026-11-29/VERIFICATION.md`,
  finding cabf19ed.
- Evidence panel: corrected cross-stage delta +0.0500 [-0.0533,
  +0.1533] from the final record (V2 scorer audit); zero fact-check
  passages in 512 from the Fix E hygiene census; rescored fitted
  rows (Stage B P1A 0.3200, gap 7.33; Arm W P1A 0.2933, gap 15.33;
  the leg 2 pass flipping to a fail) from
  `math_audits/TEMPERED_RESCORING_2026-11-29.md`.
- CAL-1 panel: recorded values from the final record with the raw
  held-out ECE at the corrected 0.1060 (stored files govern, per
  the board supplement errata); the mixed-population correction and
  the disjoint confirmation-slice values 0.2143 to 0.2506 from the
  M1 exposure ledger; split-half repair 0.0994 to 0.021 at T = 1.65
  from the final record.
- Audit and controls panel: three legs and the leg 1 graded band
  from `FINAL_HYPOTHESIS_AMENDMENT_1_2026-11-29.md`; leg 2 firing
  on Stage A P0 (25 of 300) from the L0 restatement; outward
  recoverability 0 of 8 from the acquisition census (finding
  18ea4861); control outcomes (oracle loses 0; random fires leg 2
  in 1,000 of 1,000 draws; margin policy loses 79 against a random
  mean of 74.7 on Stage B) from
  `swarm_tests/constructed_controls/RESULTS.md`.
- Ranking fix panel: `swarm_tests/ranking-fix/RANKING_FIX_REGISTRATION.md`
  as amended by Amendment F5 (arms R1, C1, R2; Gate 1 at AUC 0.70
  with the paired interval against C1; kill condition routing to
  the vision tower).
- Recovery and warnings panel: W1 recipe-recovered retrain (tune
  macro-F1 0.6213 vs original 0.6533, inside the 0.05 band) from
  the 2026-11-29 pod capture; leakage warning stated qualitatively
  because the recorded 0.9150 ceiling carries a metric-label
  correction in `math_audits/MATH_AUDIT_SCORING.md` and is not
  quoted as macro-F1; retrieval drift Jaccard 0.2161 from the
  final record.
- Footer: spend $16.62 of $19.83 funded from the money ledger in
  `AGGREGATED_RESULTS_2026-11-29.md` section 6.

## Waiting slots (Session 1, running 2026-11-29 evening)

Five marked slots in the orange panel, bottom right. None carries a
number. They fill only from the Session 1 capture, with sizes and
hashes computed from the captured files:

1. SLOT E-F: the two-execution disagreement read (Step 1).
2. SLOT E1: the tune re-judge, settling the 0.7389 receipt against
   the 0.6261 paired-path read (Step 2). Prerequisite already
   logged for the session: the pulled winner checkpoint must match
   the STEP0 gate hash (sha256 prefix 9009d385, 804,696,880 bytes,
   416 tensors) or the read is reported as a candidate
   reconstruction.
3. SLOT D0: Stage A at k = 4 permutations, against its own baseline
   AUC 0.5160 (Step 3).
4. SLOT E3: the frozen-feature probe, two heads on identical
   features, read by the paired AUC-difference interval (Step 4).
5. SLOT E4: the ranking arms R1, C1, R2, Gate 1 read (Step 5).

## Preview check, 2026-11-29

Full-page preview rendered at 45 dpi and read, plus a 110 dpi crop
of the centre column. Two defects found and fixed during the build:
a digit-heavy VERITE line ran past its block edge (wrap width now
uses the digit-safe character measure), and the footer spend line
was parsed as math text and lost its dollar signs (now escaped).
Final check: no overflow, no clipped text, no block crossing its
band; measured block bottoms sit inside their regions (columns end
at 9.11, 9.98, and 8.85 in against a bottom band starting at 8.45;
bottom panels end at 3.01, 2.87, and 2.88 in against a footer top
at 2.45). Type: body 22.5 pt at full size, block titles 29 pt,
headline numeral 105 pt; legible at poster distance by the same
scale as the accepted 2026-11-25 draft. The thesis box in the
headline strip carries whitespace under its three lines; accepted
as breathing room, not a defect.

## December 2 checklist

1. Session 1 capture in hand: confirm the capture list, sizes, and
   file-computed hashes; confirm the E1 checkpoint-identity line.
2. Fill the five slots in `poster_2026-11-29.py` from the capture
   only. A step that failed keeps its slot, reworded as the failure
   it was, with the error named; a slot is never filled from memory.
3. Rebuild, re-render the preview, repeat the overflow and
   legibility check, including one high-resolution crop.
4. Confirm the print size one last time against any reply on the
   poster-size question; if the size changed, set it in the script,
   rebuild, and re-check before printing.
5. Send `poster_2026-11-29.pdf` (rebuilt file keeps the same name
   only if rebuilt the same day; otherwise a new dated name) to
   print. Keep the printed proof's file with the study record.
6. Commit the filled source and final PDF under `swarm/sard-poster/`
   and record the fill in the research brain.

## Checker

Checker: this agent run (Muse subagent, SARD poster build),
2026-11-29. Type: AI check. Checked: every number on the poster
against the source files named above; the rendered preview at two
resolutions for overflow, clipping, and legibility; the PDF page
size (3456 x 2592 pt, exactly 48 x 36 in). Artifact signed off:
`poster_2026-11-29.pdf` with its source `poster_2026-11-29.py`.

## Addendum, 2026-11-29 (second-round response, MJ6 and minor 1)

Both posters were rebuilt in the second-round referee response.
MJ6: the winner's arbitration restatement now stands beside the
0.6020 headline on both: text poster, in the "MMFakeBench: the
win" block (decided 0.6374, lost-correct 2,059, headline accuracy
0.4070, delivered risk 0.3614) and in the "How each item is
judged" three-numbers paragraph (with the interval [0.3498,
0.3734] and the unregistered stated-target draft caveat); visual
poster, in the H1 row of the hypothesis ledger. The delivered
risk was computed in this pass from the stored test scoring
(swarm/reviewer_response_2026-11-30/mj6/); before it, no arm had
a delivered risk.

Minor 1 (print-safe fallback): the Session 1 capture had NOT
landed when this rebuild was made, so the slots carry the
fallback wording in the print files themselves: text poster
slots read "registered, not yet run"; visual poster slots read
"NOT YET RUN" with the line "registered, not yet run; fills from
the session capture when it lands", and the panel is titled
"SESSION 1: REGISTERED EXPERIMENTS". If the capture lands before
the December 2 print, the slots are filled with its values and
this fallback is superseded; if it does not, the posters print
honestly as they stand. Preview re-check after the rebuild:
full-page renders of both read; one defect found and fixed (a
restatement line added to the text poster's headline strip
collided with the first column block's header and was removed;
the restatement stands in the two block texts named above).
Final state: no overflow, no clipped text, exact 48 x 36 in.

## Update 2026-11-30 (capture stage, Session 1 closing report)
- SLOT E1 filled from the session's closing report (pod-reported, file pull
  pending): macro-F1 0.5013; fails the claimed 0.7389 and the resimulated
  0.6261; accuracy 0.6381 matches the ledger accuracy.
- SLOT D0 filled the same way: Stage A at k = 4, AUC 0.5857 vs the 0.5160
  single-pass baseline, below the 0.70 line.
- SLOT E-F, E3, E4 keep the print-safe fallback; E3 and E4 did not run
  because the frozen membership file never reached the pod.
- Panel title changed to "Session 1: E1 and D0 in, three to run".
- Rebuilt at 48 x 36 in; block bottoms unchanged (BOT-R 2.876 in against
  the footer top at 2.45 in); slot crop preview4/crop4 checked, no
  collisions, no overflow.
