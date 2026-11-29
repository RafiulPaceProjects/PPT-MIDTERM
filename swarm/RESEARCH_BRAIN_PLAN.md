# Research Brain — plan and techniques
Written 2026-11-24, at Rafiul Haider's direction. This document is the plan for the
hourly swarm and its database. It changes nothing in the study itself: the paper,
the record, the repo, and the notebook are read-only to this system.

## What this is
A separate Supabase project, **research-brain**, that serves the LAYA study as a
learning store. An hourly swarm run does two jobs across all three datasets
(NewsCLIPpings, VERITE, MMFakeBench):
1. **Deep check** — re-verify the research against its own artifacts: numbers,
   registration discipline, provenance, comparability.
2. **Avenue hunting** — short, no-experiment research that proposes new avenues
   to test on the three datasets, each grounded in the study's existing data,
   with rationale, evidence, estimated cost, and risk. Avenues are proposals
   only. Nothing runs without Rafiul's approval.

## Guardrails (hard)
- **Separation from P&C.** research-brain holds LAYA research only. The swarm
  never reads or writes the Avery Brain, securesafer-dev, or any P&C, insurance,
  or agency system or file. The two worlds do not mix, in either direction.
- **Money.** ALL paid spend (RunPod GPU and DeepSeek API alike) is capped at
  $3.00 cumulative, drawn from existing balances only, checked at the start
  and end of every run, tracked per run in `runs.cost_usd` and read back.
  No top-ups, ever. When the cap is reached, paid work stops until Rafiul
  raises it. Free and already-paid resources are not spend.
- **Tests only from a PRD.** No experiment runs without a chair-written PRD
  logged first, smallest test first. Outputs live under
  `~/workspace/misinfo_run/swarm_tests/`, never in the study files.
- The MMFakeBench test set stays closed: it was scored exactly once. No avenue
  may propose re-scoring it; MMFakeBench avenues work on validation, tune, or
  new splits only, and must say so.
- Every number quoted must trace to a named artifact or be recomputed in-run.
- Writes go only to research-brain, and count only after a read-back.

## The pipeline (CI/CD across the brain)
Work follows one pattern, never sudden ad-hoc work. Every run:
1. **Detect** — diffs, not re-reads: git log/diff on the repo since the last
   run, research-brain rows changed since the last run, and artifact hashes
   against `sources.sha256`. Each change is logged in `changes`.
2. **Check (CI)** — smaller models run the standard checks on the changed
   items only, plus one rotating deep area per run. Every change gets a check
   and a verdict on its `changes` row.
3. **Board** — disputed, major, or new findings, and every PRD and every new
   literature review, go through a board of experts: opposed reviewers argue,
   and only what survives is recorded. Complete picture first, then distilled.
4. **Record (CD)** — verified results deploy into research-brain (findings,
   avenues, lessons, registry), each write read back; swarm artifacts (PRDs,
   test outputs, run logs) are committed to git under `swarm/` in PPT-MIDTERM.
   The swarm never edits the paper, notebook, or existing study paths.

## The techniques (how each run works)
1. **Swarm with opposed roles.** Small panels with distinct jobs (methods,
   statistics, provenance, comparability, avenue scout, skeptic), working
   independently first, then one argument round where a finding or avenue dies
   if its evidence does not hold. A chair writes the synthesis. This is the
   same structure as the final review prompt, run at low cost every hour.
7. **Model tiers.** Smaller models do the grunt work: extraction, tracing,
   dedupe, recomputation, first-pass scans. Rafiul's DeepSeek API models sit
   in this tier for scriptable extraction and scanning. DeepSeek route on
   file (recorded 2026-11-25 from the study files, not yet used by the
   swarm): connector `custom.deepseek`, direct HTTPS to api.deepseek.com
   via the dynamic-credential surrogate, models `deepseek-flash` (grunt
   work) and `deepseek-v4-pro` (writing tier), as verified in
   `preflight/PREFLIGHT_REPORT.md` and `LAYA_Situation_Log_And_Change_Plan_2026-11-22.md`. The big model chairs:
   it judges the argument round, drafts PRDs (a registered design per
   shortlisted avenue, written before any test), designs the experiments,
   and synthesises. Maximum efficiency is a standing rule: delta-only work,
   batched writes, the smallest resource that can do each job, early stops.
8. **Resource ladder for small tests.** In order: Rafiul's Mac mini (MPS),
   Colab free GPU for smaller checks, his Hugging Face GPU (PRO package,
   ZeroGPU quota), and only then RunPod inside the $3 cumulative cap. A test
   that fits none of these waits and is reported as waiting.
   Owner-reported 2026-11-24, UNVERIFIED until the provider is named: free
   A100 GPU access, about 6 hours per day in one stretch as the owner
   understands it. A bounded daily window changes how training must be
   designed on it: checkpoint-resume from the start, with checkpoints saved
   hourly or per step to persistent storage and verified on save, so a run
   can stop at the window edge and resume the next day from the last
   verified checkpoint. Once the provider is named and the access is
   verified, it joins this ladder as a free resource; until then it is a
   note, not a rung, and no plan may depend on it.
2. **Delta checking.** Each run reads the previous runs' state first (open
   findings, lessons, avenues) and checks what changed or what was missed,
   instead of redoing the whole audit. Repeated sightings raise a finding's
   times_seen rather than duplicating it (pg_trgm fuzzy match on claim text).
3. **Numbers registry.** Headline values live in one table with their source
   artifact named, so drift between the paper, the record, and the registry is
   itself a finding.
4. **Avenue scoring.** Each avenue carries dataset, technique, rationale,
   evidence, needs_experiment, estimated cost (from the record's own cost
   basis), and risk (including registration and test-set risks). Status moves
   proposed → shortlisted only when two independent runs support it, or the
   chair argues it through the skeptic. Approval is Rafiul's alone.
5. **Lesson promotion.** A pattern seen in three runs with its why recorded
   becomes a lesson with rising confidence. Lessons are the swarm's memory of
   what this study keeps teaching: fitted versus registered reads, abstention
   accounting, calibration transfer, retrieval drift.
6. **Read-back verification.** Every insert or update is read back in the same
   run. A write that cannot be read back is reported as failed, never assumed.

## Data layout (schema v1)
- `sources` — the artifact registry (paper, record, datasets, preds, audits).
- `runs` — one row per hourly run: scope, status, summary.
- `numbers_registry` — verified headline numbers with source pointers.
- `findings` — deep-check results with severity and status across runs.
- `avenues` — proposed tests per dataset, with technique and cost.
- `lessons` — accumulated patterns with why and confidence.
- `changes` — the pipeline ledger: every detected change (git, brain, or
  file), whether it was checked, and its verdict.

## Access
- Project: research-brain (Supabase, us-east-1), separate from the Avery Brain.
- Route: Management API SQL via
  `~/workspace/custom-connectors/custom.supabase-management/bin/mgmt.py sql --ref <ref> --file <sql>`
  (DDL and queries). RLS is enabled with no policies, the same posture as the
  Avery Brain, because access is Management-API only. The database password
  generated at creation was used once and not stored; it can be reset through
  the Management API if direct access is ever needed.

## Cadence and reporting
- Hourly cron `laya-swarm-hourly`. Each run ends with a short report to the
  LAYA side chat: what was checked, what is new, the top avenue. Routine runs
  with nothing new report in one or two lines.
- Stops when Rafiul says stop (cron removed on his word).
