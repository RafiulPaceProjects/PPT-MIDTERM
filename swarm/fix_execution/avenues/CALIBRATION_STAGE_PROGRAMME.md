# Calibration stage: work programme, draft, 2026-11-29

First step for the architecture annex's top-ranked verdict
(DEEP_DREAM_4_ARCHITECTURE_ANNEX_2026-11-29.md: calibration
stage, work on it next; no work programme had opened). Draft
programme, written under the owner's fix order of 2026-11-29
17:52 ET. It orders work that already exists as findings; it
registers nothing and runs nothing.

## Where the stage stands

The calibration stage is where every fitted number in the study
was produced, and it holds the study's two largest measured
distortions (CAL-1's held-out ECE cost, and the fitted
thresholds' space mismatch, failure 6.1, whose convention half
closed today: the fit files now carry raw-space thresholds).
Its open items, in dependency order:

1. **Fit-file self-consistency as a standing assertion**
   (failure 6.5). The check ran today on the stored originals
   (fix-execution test T5: deltas 0.00, -0.03, -0.01, -0.01
   against reported). Programme step: the assertion moves into
   fit_calib.py and fit_wiki_calib.py, so any future fit file
   that does not reproduce its own reported accuracy fails at
   write time. Code change, desk-sized, no run needed.

2. **Fit discipline at fit time** (failures 6.3, 6.6, 6.7).
   A fit headlines only if it beats the plain rule under the
   decide rule on its governed quantity, on data it never saw,
   with its fitting-cost row computed in the same run. Today
   this exists as a board proposal and as after-the-fact
   ledgers. Programme step: the rule is written into the fit
   scripts' output contract (every fit file carries its
   held-out comparison beside its in-sample value), which is
   the discipline in working form without waiting for the
   board package's adoption.

3. **Search-range honesty** (failures 6.2, 6.4). The extended
   refit ran today (test T3): interior optima exist for three
   of four forms on a 0.005 to 50 grid; Arm W evidence has none
   in range. Programme step: the fit scripts search the wide
   grid by default and report a wall as a wall and a ridge as
   an interval (convention 3 of ADOPTED_CONVENTIONS_2026-11-29).

4. **The stated target** (failure 6.7). The gated mode's
   delivered selective risk (0.4559 Stage A; Stage B as
   restated under the adopted thresholds) has no target to be
   judged against. The draft registration exists
   (STATED_TARGET_DRAFT.md, target 0.40, finding 9ffb4398).
   Adoption is the owner's decision; the programme's step is
   only to keep the draft attached to the stage's file so the
   decision is taken with the numbers in front of it.

5. **Context as a fit dimension** (avenue X2, larger form read
   today). Temperatures fitted per evidence context differ by
   two orders of magnitude (0.030 binding, 5.02 corroboration,
   the second at the search wall), and cross-context transfer
   can damage a calibrated context. Programme step: any future
   pack temperature is fitted and reported per evidence
   context, or the pooled fit carries the per-context reads
   beside it.

## Order and gates

Steps 1 and 3 are code-only and can land any day. Step 2 rides
the same edits. Step 4 waits on the owner. Step 5 waits on the
next judging run that produces per-context outputs. No step
needs the GPU except step 5's future reads.
