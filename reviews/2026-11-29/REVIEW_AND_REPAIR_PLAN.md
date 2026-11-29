# Research review and accountable repair plan

Review date: 2026-11-29. Repository: RafiulPaceProjects/PPT-MIDTERM.

**Decision: major revision.** The repository supports a substantial recorded MMFakeBench adaptation gain. It does not yet establish a general misinformation detector, a reliable deployment rejection policy, or a validated new auditing method. The strongest near-term paper is a carefully bounded empirical study of adaptation, transfer failure, and decision accounting. A separate methods paper needs stronger controls, reproducibility, and external validation.

This is an AI-assisted reviewer-style assessment from research, statistics, software, and data-governance perspectives, not a decision by an actual human programme committee. The primary agent performed synthesis and verification; Luna performed bounded code review and documentation checks. No new training, model inference, or image acquisition was performed for this review.

## Scope and evidence boundary

The initial inventory covered 548 repository blobs at commit bc3ddcc2d0066b9ce04e921acb739d02d09d5bc9, including 37 Python files. Targeted inspection covered the principal executed notebook, trainer, evaluation/ranking code, manuscript, logs, provenance manifest, mathematical audits, acquisition census, and current plans. Updates through 05343dcd41b9a612e7973c4fdd72295b8d119d3e were incorporated, including F5 ranking repairs and E1/E3 registrations.

This is not a claim that every historical duplicate was line-audited. Live GPUs, the deployed Hugging Face application, external databases, and the complete November per-item audit bundle were not available for independent reproduction. Public absence of licensed data is not misconduct: a private licensed evidence bundle plus public synthetic tests is an appropriate solution.

The working folder was inspected separately; it is not a git checkout. Local October artifacts must not be presented as independent verification of November training runs.

Read the companion documents:

- [Code and data findings](CODE_AND_DATA_FINDINGS.md): concrete implementation defects, regression cases, artifact contracts.
- [Verification, benchmarks, and grading](VERIFICATION_AND_GRADING.md): observed results, executed checks, evidence levels, completion gates.

## What deserves credit—and what does not follow

The recorded 9,999-comparable-row MMFakeBench result improves native four-class macro-F1 from 0.2037 to 0.6020. That is a material within-protocol result, not merely a denominator illusion. The detailed negative-result logs, explicit amendments, and preserved failed experiments are useful research practices.

Transfer remains weak: the recorded NewsCLIPpings winner accuracy is 0.5104, and VERITE transfer macro-F1 is 0.2798 versus 0.2819 for the base model. These do not support broad reliability. A high mixed-population validation AUC does not resolve this problem.

Rejecting predictions can legitimately sacrifice correct answers. Therefore “lost correct answers” alone is not proof that abstention is defective. Compare selective risk at the same actual coverage, with random and oracle controls and an explicit error/rejection cost. Likewise, one failed cross-entropy recipe does not prove that cross-entropy cannot learn ranking or that the representation lacks information.

## Accountability rules

All items below start **OPEN**, except explicitly identified documentation updates already present. These review documents do not implement the repairs. Owners are proposed roles, not assignments accepted by named people.

For every item, record: accountable person, issue/PR URL, code commit, input hashes, command, output artifact, expected result, observed result, independent checker, and closure date. Use OPEN → IMPLEMENTED → VERIFIED → CLOSED. An implementation without passing evidence remains IMPLEMENTED. BLOCKED must identify the missing dependency and the next action. A prose declaration cannot close an item.

P0 blocks affected scientific claims or experiment interpretation; P1 blocks a defensible submission or reproduction; P2 improves maintainability or presentation. Complete phases in order, while independent items may proceed concurrently.

## Phase 1 — Establish trustworthy populations and decisions

| ID / priority | Evidence and consequence | Required fix | Closure evidence | Proposed owner / dependency |
|---|---|---|---|---|
| R01 / P0 | Paper describes 490 training, 105 tune, and 105 calibration examples drawn from the official 1,000 validation population, yet CAL1 calls full validation held out. Full-population 0.769 accuracy / 0.9302 AUC are mixed-population diagnostics. | Build an item-level role and exposure ledger; correct manuscript labels; recompute genuinely disjoint partition results from saved predictions where possible. | Zero prohibited role overlap for every claimed held-out result; tables distinguish mixed, development, and held-out populations. | Data lead + paper lead |
| R02 / P0 | October test-ablation report acknowledges earlier test inspection. A later winner being scored once does not make the population never exposed. | Publish the experiment-wide exposure timeline and freeze future selection rules before evaluation. Describe existing test claims as historically exposed where applicable. | Every headline has population, first exposure, selection history, and intended estimand. | Research lead / R01 |
| R03 / P0 | Notebook race cells flatten readout activations into scalars and align repeated question-form rows by positional slicing. | Repair feature extraction and join by item/form IDs; prohibit duplicates, missing IDs, and shape ambiguity. | Permuted input order yields identical joined data; exact expected roster; feature matrix has documented shape (N,d). | ML engineer / R01 |
| R04 / P0 | Executed synthetic check proves matched_coverage accepts highest failure risks. Its second arbitration stage can also change actual coverage after selection. | Accept lowest failure risk; define a single final decision mask or explicitly report combined masks. | Two-item inversion test passes; accepted count and reported coverage agree exactly; random/oracle controls behave correctly. | Evaluation engineer / R03 |
| R05 / P0 | Audited temperature/threshold paths differ; stored information ledger records 150 versus specified 96 accepted items for Stage B P1A, and 133 versus 88 for Arm W. | Apply thresholds in the same score space used to fit them. Preserve original artifacts and issue corrected, versioned results. | Analytical temperature equivalence plus item-level mask equality; all affected tables regenerated and labeled. | Evaluation engineer |
| R06 / P0 | Pairing code overwrites duplicate IDs, intersects populations, and skips label conflicts; some runners reuse outputs solely because files exist. | Enforce expected rosters and unique keys; reject label conflicts; bind reuse to complete configuration fingerprints. | Duplicate/missing/conflicting/stale fixtures fail explicitly; every attempted item reconciles to a final status. | Data + platform / R01 |

## Phase 2 — Make the result reproducible and the paper accurate

| ID / priority | Evidence and consequence | Required fix | Closure evidence | Proposed owner / dependency |
|---|---|---|---|---|
| R07 / P1 | LoRA creation precedes explicit seeding in the trainer. Ambient RNG can affect initialization. | Seed before model/adapters and workers; record determinism settings and initial adapter hashes. | Same seed gives matching initialization hashes; changed seed changes them; limits of GPU determinism documented. | ML engineer |
| R08 / P1 | Tune winner receipt reports 0.7389, while a later paired-path evaluation reports 0.6261; question/order/runtime paths need reconciliation. E1 is registered, not completed. | Execute registered E1 on the exact 105 IDs, retaining both historical and new results. Compare per-item logits, prompts, choice order, checkpoint and runtime. | Explain every differing prediction or bound residual variation; record whether ranking of candidate models changes. | Experiment lead / R01,R06,R07 |
| R09 / P1 | auc_recompute.py reports absent inputs yet exits successfully; core historical dependencies are outside the public snapshot. | Add data-root arguments, strict verification mode, pinned environment, public synthetic fixtures, and a private artifact recipe. | Missing required inputs fail; clean fixture run succeeds without private data; licensed bundle reproduces designated tables. | Platform engineer / R06 |
| R10 / P1 | verify_draft.py passes after swapping winner and base F1 values in a scratch manuscript. Numeric membership does not verify meaning. | Generate scientific tables from a keyed claim ledger linking dataset, split, arm, metric, denominator, source hash and value. | Swapping arm values or changing a source hash fails; original authorized claims pass. | Paper + evaluation / R01,R06 |
| R11 / P1 | November metrics are mostly independently checkable only at receipt or summary-arithmetic level. Public tree contains no per-item JSONL bundle. | Package legally shareable predictions or provide controlled private audit access; include code revisions and manifests. | Reviewer reproduces all headline metrics from identified per-item artifacts without new inference. | Research + data / R09 |
| R12 / P1 | Reconstructed notebook sections and stored receipts are not a clean end-to-end execution; checkpoint persistence is not independent backup. | Archive exact executed scripts, commands, environments, logs, checkpoint-part hashes, and restoration instructions. | Restore checkpoint in a separate location; machine-compare hashes; replay scoring from saved inputs. | Platform engineer / R11 |
| R13 / P1 | Row bootstrap may understate uncertainty when image/event/source groups repeat; runtime jitter is not sampling uncertainty. | Define sampling units; report paired group-bootstrap intervals where supported; separate training-seed variation from evaluation uncertainty. | Resample groups without splitting them; report group counts, seeds, resamples and missing group metadata. | Statistics lead / R01,R11 |
| R14 / P1 | Native four-class MMFakeBench, native three-class VERITE, binary probes and NOUL decisions answer different questions. | Maintain separate typed metric namespaces and explicit mappings; include all-attempted and comparable-row denominators. | No cross-task ranking or pooled F1; every number resolves to a task, label order and exact population. | Evaluation + paper / R10 |
| R15 / P1 | Local historical frozen-feature files survive despite remote notes reporting no surviving arrays. | Inventory and hash the local October feature/index pairs before commissioning new inference; verify provenance. | Feature byte count, row order, split, labels and extraction revision verified; recovery distinguished from a newly trained probe. | Data lead / R06 |

## Phase 3 — Test the scientific explanation

| ID / priority | Evidence and consequence | Required fix | Closure evidence | Proposed owner / dependency |
|---|---|---|---|---|
| R16 / P1 | A fixed “lost correct <1%” rule penalizes legitimate rejection; a forced-answer control passes by construction. | Replace universal thresholds with predeclared risk/coverage and utility comparisons; retain accounting errors as a separate category. | Random, oracle, anti-oracle, perfect, all-reject and collapsed-score controls produce expected results. | Methods lead / R04,R05 |
| R17 / P1 | Noninteger tolerance-to-item conversion is not automatically a defect, and F1 is not a count proportion. | Specify exact acceptance inequalities and rounding; stop interpreting F1 tolerance as a number of correct items. | Boundary tests around 1/N and exact fractions; separate statistical uncertainty, numerical precision and policy tolerance. | Statistics lead / R16 |
| R18 / P1 | External census does not yet establish a multi-system empirical failure claim; missing outputs are not failing systems. | Verify candidate eligibility and obtain authorized per-item evidence; use two independent human extractions for outward claims. | Registered external target met, or methods paper narrowed explicitly to feasibility/single-system analysis; unavailable cases remain unavailable. | Methods lead / R16 |
| R19 / P1 | F5 repairs ranking-registration issues but a failed recipe still cannot establish an information-theoretic representation ceiling. | Keep new F5 improvements; revise remaining causal/kill-rule language; compare fixed-budget CE, ranking and simple probes. | Positive lower confidence bound for improvement over the registered comparator when claiming improvement; otherwise bounded negative conclusion. | Research lead / R03,R13 |
| R20 / P1 | Strong metadata associations and poor transfer suggest shortcuts but do not prove a specific mechanism. | Predeclare matched modality ablations and source/event-held-out analyses; compare simple baselines under identical budgets. | Same populations and budgets; uncertainty reported; shuffled-modality results labeled interference diagnostics, not realistic deployment accuracy. | Experiment lead / R01,R13 |
| R21 / P1 | Calibration on an overlapping population cannot establish transfer calibration; ECE alone does not guarantee target risk. | Fit calibration only on calibration IDs; evaluate disjointly with NLL/Brier/ECE and risk/coverage. | Fixed bins and score definition, support counts, interval estimates, and explicit failure under shift if observed. | Statistics lead / R01,R05 |
| R22 / P1 | Loop test is NOT SUPPORTED; Run 2 is incomplete. | Preserve negative verdicts; repair instrument before rerunning registered comparisons. | Completed preregistered protocol with valid masks and stopping rule; no reinterpretation of incomplete runs as success. | Experiment lead / R03,R04,R08 |

## Phase 4 — Publish an auditable research record

| ID / priority | Evidence and consequence | Required fix | Closure evidence | Proposed owner / dependency |
|---|---|---|---|---|
| R23 / P2 | README/status and manuscript use inconsistent time/status language; “second overall” depends on the selected comparison table. | Date status summaries, scope rankings to compared systems, and distinguish completed, diagnostic, registered and blocked experiments. | All headline claims match the claim ledger and named evidence level; no stale future/completed tense. | Paper lead / R10 |
| R24 / P1 | A live external database was not inspected; file-level provenance is fragmented across paths and summaries. | Apply the registry contract in the code/data annex; validate foreign keys and artifact hashes across datasets. | No orphan claims, duplicate primary keys, unknown transformations, or silently missing result rows. | Data/platform / R06,R10 |
| R25 / P2 | Research contribution currently mixes adaptation, transfer diagnosis, policy evaluation and an external audit instrument. | Choose one primary empirical question; treat methods work as a separate gated contribution. | Abstract and conclusion make only claims supported by passed gates below. | Research lead / R11–R22 |

## Decision path and stopping rules

1. Close R01–R06 before interpreting a new ranking or gate experiment.
2. Reproduce existing results and reconcile E1 before purchasing more inference.
3. Recover existing frozen features first. Any refitting is a separately authorized future experiment, not an audit of saved predictions.
4. Freeze the primary metric, comparator, population, uncertainty method and meaningful effect before the next evaluation. Do not select a winner on historically exposed test feedback.
5. Run a small valid discriminating experiment before a larger sweep. If its confidence interval includes no improvement, report the uncertainty; do not move the goalposts.
6. Stop the broad-generalization claim if cross-dataset effects remain absent. A reproducible negative transfer result is still publishable as a scoped empirical finding.
7. Advance the methods paper only after it distinguishes real decision-accounting errors from sensible rejection, and meets its external-evidence target.

No particular venue acceptance or numeric benchmark target can be promised. The defensible success criterion is a valid, reproducible answer to a clear question—even when the answer is that the proposed intervention fails.

## Evidence navigation

These are the principal inspected sources, not a claim that each source independently proves every associated conclusion. The code annex distinguishes direct synthetic demonstrations from unresolved questions.

| Findings | Repository evidence |
|---|---|
| R01, R14, R21 | [Paper source](../../finals/paper/draft/paper.tex), [final record](../../swarm/LAYA_FINAL_RECORD.md) |
| R02 | [October test exposure report](../../reports/baseline/MMFAKEBENCH_TEST_ABLATION_2026-10-25.md), [final record](../../swarm/LAYA_FINAL_RECORD.md) |
| R03, R04, R06, R08 | [Main notebook](../../swarm/colab/LAYA_Colab_Runs.ipynb), [E1 registration](../../swarm/registrations/E1_TUNE_REJUDGE_REGISTRATION.md) |
| R05 | [Information ledger output](../../swarm/exp_c_information_ledger_out.json), [tempered rescoring](../../swarm/math_audits/tempered_rescoring.py) |
| R06, R13 | [MMF resimulation source](../../swarm/math_audits/mmfb_resim.py), [saved result](../../swarm/math_audits/mmfb_resim_out.json) |
| R07 | [Trainer](../../finals/code/laya_trainer.py) |
| R09 | [AUC recomputation source](../../swarm/math_audits/auc_recompute.py) |
| R10 | [Draft verifier](../../finals/paper/tools/verify_draft.py), [numeric ledger](../../finals/paper/tools/verified_numbers.json) |
| R11, R24 | [Path manifest](../../swarm/provenance/PATH_MANIFEST.json) |
| R12 | [Notebook](../../swarm/colab/LAYA_Colab_Runs.ipynb), [pod capture](../../swarm/pod_capture_2026-11-29/POD_CAPTURE_2026-11-29.md), [retrain receipt](../../swarm/pod_capture_2026-11-29/w1-retrain-results.json) |
| R15 | [Historical probe report](../../reports/transfer_probe/FULL_REPORT_ncp_transfer_probe_v1_2026-10-25.md), local feature inventory in the code annex |
| R16, R17 | [Tolerance audit](../../swarm/exp_a_tolerance_audit.py), [final hypothesis](../../swarm/FINAL_HYPOTHESIS_2026-11-26.md), [amendment](../../swarm/FINAL_HYPOTHESIS_AMENDMENT_1_2026-11-29.md) |
| R18 | [Acquisition census](../../swarm/listb/acquisition_census/ACQUISITION_CENSUS.md), [independence census](../../swarm/listb/census_independence/CENSUS_INDEPENDENCE.md) |
| R19 | [Updated ranking registration](../../swarm/ranking-fix/RANKING_FIX_REGISTRATION.md), [math audit](../../swarm/math_audits/MATH_AUDIT_TRAINING_RACE.md), [E3 registration](../../swarm/registrations/E3_FROZEN_PROBE_REGISTRATION.md) |
| R20, R25 | [Paper](../../finals/paper/draft/paper.tex), [completion route](../../swarm/consult/RESEARCH_COMPLETION_ROUTE_2026-11-29.md) |
| R22 | [Loop results](../../swarm/pod_capture_2026-11-29/loop-test-results.json), [S1 test](../../swarm/s1_test/S1_TEST_2026-11-29.md) |
| R23 | [README](../../README.md), paper and final record above |
