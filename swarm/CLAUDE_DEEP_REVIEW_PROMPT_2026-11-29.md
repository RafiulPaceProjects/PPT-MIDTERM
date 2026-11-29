# Deep Review Prompt for Claude, LAYA / PaperOrchestra study, 2026-11-29

Paste everything below the line into a fresh Claude session with the repository
PPT-MIDTERM (github.com/RafiulPaceProjects/PPT-MIDTERM) available, or with the
files named in section 1 attached.

---

You are reviewing a completed and still-running research program: a multimodal
misinformation study (LAYA-Vision, typed System One decisions) across
MMFakeBench, NewsCLIPpings, and VERITE, plus a second, methods paper built on
an abstention-accounting audit. I am the author. I do not want encouragement.
I want the review a hostile but fair programme committee would write, grounded
in the files, with every criticism tied to a recomputation or a named document.

## 1. Read in this order

1. `CLAUDE.md` at the repository root. It routes the whole store and states the
   standing rules. Treat any claim in my summary below that the files contradict
   as an error in my summary, and say so.
2. `swarm/LAYA_FINAL_RECORD.md` (the master record) and
   `swarm/FINAL_REVIEW_2026-11-23.md`.
3. `swarm/FINAL_HYPOTHESIS_2026-11-26.md` and its Amendment 1
   (`swarm/FINAL_HYPOTHESIS_AMENDMENT_1_2026-11-29.md`).
4. The 2026-11-29 math audits under `swarm/math_audits/`: the scoring, gates,
   and training audits; the deep math review board WITH its supplement; the
   tempered rescoring; the vision math teardown; the autopsy
   (`WHY_MMF_WON_2026-11-29.md`) with its errata; the pipeline physics map
   (`PIPELINE_PHYSICS_FAILURES_AND_FIXES_2026-11-29.md`); the deep idea
   (`DEEP_IDEA_MATH_PHYSICS_2026-11-29.md` in swarm/).
5. `swarm/ranking-fix/RANKING_FIX_REGISTRATION.md` including its errata, and
   `swarm/fix_execution/FIX_LEDGER_2026-11-29.md`.

## 2. The claims under review

- C1. MMFakeBench is solved: winner macro-F1 0.6020 against baseline 0.2037 on
  a test split read exactly once, with paired resampling intervals that read
  DECIDE under the study's delta rule.
- C2. The same recipe does not transfer: NewsCLIPpings and VERITE choice scores
  do not rank the label (macro one-vs-rest AUC 0.47 to 0.54 in every read),
  while MMFakeBench ranks at 0.84 to 0.93. The registered explanation is that
  the per-item loss never trains cross-item ordering.
- C3. The audit hypothesis: a system claim is three numbers and an interval
  (decided fraction, lost-correct count, delivered selective risk), and leg 2,
  the lost-correct count against a bar of at most 2 of 300 items, stands
  unrepaired after a four-candidate bake-off.
- C4. The fitted-threshold affair: thresholds fitted on tempered scores were
  applied to raw scores for an entire study phase; the tempered rescoring
  dissolves the fitted-arm collapse grades. The rescoring, not the original
  reads, is what the paper may cite.
- C5. The deep idea: every failure in this pipeline is a name that outlived its
  quantity. Six hypotheses under it passed their desk legs on 2026-11-29.
- C6. The outward audit stands at 0 of 8 systems recoverable on any leg,
  because the field's releases carry no per-item outputs.

## 3. What I need from you

1. **Recompute before you opine.** Pick at least five load-bearing numbers
   across the claims, recompute them from the stored files or the saved
   scripts (`auc_recompute.py`, the rescoring script, the sweep scripts), and
   report which reproduce exactly, which move, and by how much. A criticism
   with a recomputation outranks a criticism without one.
2. **Attack the instrument repairs.** Amendment 1 repaired the audit
   instrument three times after reads were seen (graded leg 1 band, design-pass
   precondition, control replacement). For each repair: is it principled, or
   is it the authors softening a test their own system failed? Name what
   evidence would distinguish the two.
3. **Attack the deep idea.** Is "a name that outlived its quantity" a theory
   with falsifiable content, or a retrospective story that fits any failure?
   State the observation that would kill it, and whether the six desk
   experiments could have produced that observation.
4. **Attack the ranking registration.** The pairwise fix is registered but
   unrun. Are its arms, matched control, pass line at AUC 0.70, and kill
   condition the right experiment? What cheaper experiment would decide the
   same question, and what does the registration miss about VERITE, where the
   ranking failure is by misdirection rather than by collapse?
5. **Grade the two papers separately.** Paper one (systems, SARD track) and
   paper two (the audit, main track). For each: accept, weak accept, weak
   reject, or reject, with the three strongest reasons and the single change
   that would most raise the grade.
6. **Find what is missing.** Name the experiment, analysis, or citation whose
   absence a reviewer will notice first. Name any claim in section 2 that the
   files do not actually support as stated.
7. **Close with a verdict on the program, not the papers.** Is the centre of
   gravity, measurement over performance, the right call for this study's
   evidence? What should the next GPU session run first, and why that before
   the alternatives?

## 4. Rules for your review

- Cite file paths for every factual claim about the study. No uncited numbers.
- Counts over adjectives: prefer "25 of 300" to "many".
- Where the record and its own errata disagree, use the errata and say you did.
- Do not propose softening a registered bar, tolerance, or kill condition.
  Proposing a new experiment is welcome; proposing an easier verdict is not.
- If a number cannot be recomputed from what is stored, say it is receipt-only
  and grade the claim that rests on it accordingly.
- End with two lists: the three findings I should fix before SARD (December 11,
  2026), and the three findings that are strengths I should lead with.
