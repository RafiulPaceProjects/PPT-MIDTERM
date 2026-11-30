# Visual poster build notes, 2026-11-29

Print file: poster_visual_2026-11-29.pdf, one page, exactly
48 x 36 in (3456 x 2592 pt), about 0.84 MB. Print deadline
December 2, 2026. This is the visual companion to
poster_2026-11-29.pdf, which stays untouched as the record
version. Concept: VISUAL_CONCEPT_2026-11-29.md.

## Build route

No TeX toolchain on this VM, so the poster is assembled with
matplotlib (poster_visual_2026-11-29.py) from figure images
rendered by poster_visual_figures.py. The figures script reads
the stored files, computes every drawn number, and saves them
to poster_visual_values.json with each source named. Nothing on
the poster was typed in by hand except the hypothesis verdicts,
whose source is the record itself.

## Figure sources

- Centre flow and ranked stage losses:
  misinfo_run/exp_c_information_ledger_out.json (deep-idea
  experiment E-C). Scale probe chain 150 enter, 136 abstain,
  14 decided; Stage A chain 154 enter, 25 lost, 129 decided;
  fitting stage on Stage B P1A, 54 of 58 lost labels hidden by
  the applied rule.
- Margin contrast: stored prediction files in
  swarm/provenance/PATH_MANIFEST.md. MMFakeBench winner
  validation margins and macro AUC 0.9302 recomputed; probe
  margins pooled over Stage A, Stage B, and scale probe rows,
  maximum margin 0.0128, AUCs 0.5160, 0.5338, 0.5164.
- Risk and coverage: computed from the same Stage A and Stage B
  probe rows, items ranked by top-two choice margin.
- Control ladder: swarm/reviewer_response_2026-11-29/
  constructed_controls/constructed_controls_out.json, specified
  convention. Oracle 0 and 0; random means 75.0 and 74.7 with
  95 percent ranges [67, 84] and [66, 84]; margin policy 72
  and 79.
- Three-dataset strip, all recomputed from stored files:
  MMFakeBench test macro-F1 0.2037 (ablation file) to 0.6020
  (winner file); NewsCLIPpings validation accuracy 0.5141 to
  0.5104 (paired files, 7,024 rows each); VERITE held-out
  accuracy 0.2850 to 0.3300 (verite_out base and adapted
  files, 200 rows each).
- Verdict grid: LAYA_FINAL_RECORD.md, as recorded.

## Preview check

Full-page render at 45 dpi and crops at 110 dpi (centre,
verdict grid, controls), read after each build. Defects found
and fixed during the build: the decided-correct label clipped
inside its 14-wide block in the flow (moved outside); the
Stage A abstention label collided with the fitting heading
(rows respaced, heading shortened); the last verdict row
overlapped its caption (rows respaced); the random-abstention
value labels sat on their whiskers (moved above the whisker
tops); the datasets sentence and caption were in the wrong
order (swapped). Final check passes: no overflow, no clipped
text, no label collisions, block bottoms inside every panel,
headline and centre figure in the top third, closing sentence
in the footer band.

## Size assumption

48 x 36 in is assumed, as in the text poster. SARD publishes
no required dimensions on file, and the confirmation email to
Prof. Cha remains unsent and owner-gated. If the size changes,
both scripts reflow from the same content with one re-render
and re-check.

## December 2 checklist

1. Fill the five pending slots (E-F, E1, D0, E3, E4) from the
   Session 1 capture, values computed from the captured files
   and their hashes, never typed from a chat report.
2. Re-run poster_visual_figures.py if any source file changed;
   confirm poster_visual_values.json matches the capture.
3. Rebuild, re-render the preview and the centre crop, read
   both, fix any overflow.
4. Confirm the size against any reply from Prof. Cha; reflow
   if it differs.
5. Send poster_visual_2026-11-29.pdf to print.

## Addendum, 2026-11-29 (second-round response, MJ6 and minor 1)

Rebuilt with the MJ6 restatement in the H1 ledger row (decided
0.6374, lost-correct 2,059, delivered risk 0.3614, computed this
pass; see the text poster's build notes addendum for the full
record) and the minor 1 print-safe fallback in the slots: the
Session 1 capture had not landed at rebuild time, so the slots
read "NOT YET RUN" with "registered, not yet run; fills from the
session capture when it lands", under the panel title "SESSION
1: REGISTERED EXPERIMENTS". Preview re-checked clean at 45 dpi:
no overflow, no collisions, exact 48 x 36 in.

## Update 2026-11-30 (capture stage, Session 1 closing report)
- SLOT E1 card filled from the session's closing report (pod-reported,
  file pull pending): headline 0.5013 in mid blue, sub "tune re-judge
  macro-F1; fails 0.7389 and 0.6261", note "accuracy 0.6381 matches the
  ledger; pod-reported, pull pending".
- SLOT D0 card filled the same way: headline 0.5857, sub "Stage A at
  k = 4 AUC; single-pass baseline 0.5160", note "above baseline, below
  the 0.70 line; pod-reported, pull pending".
- Filled values print in mid blue so a filled card reads differently
  from an unfilled one at a glance; E-F, E3, E4 keep NOT YET RUN.
- Rebuilt at 48 x 36 in; slot-band crop checked, no collisions.
