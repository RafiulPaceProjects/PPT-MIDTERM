# Code and data review annex

Companion to [the repair plan](REVIEW_AND_REPAIR_PLAN.md). References below use repository-relative paths and stable function/cell names. Notebook cell numbers are zero-based in the reviewed JSON. Findings concern reviewed source; a source defect is not proof that an uncommitted execution path produced the recorded results.

## Confirmed implementation defects and regression cases

### R03 — Feature shape and item alignment

Location: swarm/colab/LAYA_Colab_Runs.ipynb, race code in cells 18–19, readout_features and consumers.

The reviewed expression act.reshape(act.shape[0], -1).mean(dim=1) reduces all nonbatch dimensions to one scalar per example. Concatenation produces a one-dimensional array, inconsistent with the intended multifeature linear probe. Separately, _examples(..., form=None) emits question forms, while subsequent positional slices X_tune[:len(tune_ids)] and X_probe[:300] assume item alignment. Lower-bound count checks do not establish correct correspondence.

Fix: specify which model tensor is a representation, preserve its feature axis, pool only the intended token/spatial axes, and save a record for every (item_id, question_form). Select a declared form or define aggregation explicitly. Join labels by keys and assert exact equality with the expected roster.

Verification: test nontrivial (batch,tokens,hidden) input with distinct values; assert the documented output dimensions and expected pooling. Shuffle example order and verify identical ID-joined features and labels. Duplicate, missing, and extra keys must fail. Run 2 remains incomplete; do not retrospectively assign its outcome.

### R04 — Risk orientation and actual coverage

Location: same notebook, matched_coverage.

The code sorts np.argsort(-score), where a larger score represents failure risk, and retains the leading examples. An exact extracted-function synthetic check with risks [0.9,0.1], first prediction wrong, second correct, and coverage 0.5 returns accuracy 0 and risk 1. Correct low-risk acceptance returns accuracy 1 and risk 0.

Fix: define and type the score orientation; accept the lowest risks. Specify stable tie-breaking independent of labels. If another arbitration/abstention mask follows selection, use its final intersection as the accepted population and report both nominal and actual coverage.

Verification: two-item case above; equal-score ties; coverage 0 and 1; empty accepted set; all-correct/all-wrong inputs; second-stage rejection. Report undefined risk when nothing is accepted, not a misleading perfect score.

### R05 — Temperature and threshold consistency

Locations: swarm/exp_c_information_ledger_out.json; swarm/math_audits/tempered_rescoring.py and its results; corresponding notebook gate paths.

For a binary logit difference z, p_raw = sigmoid(z) and p_T = sigmoid(z/T). A threshold tau fitted on p_T corresponds to sigmoid(T*logit(tau)) on p_raw, for positive T. Applying tau directly to p_raw generally changes the mask.

Fix: save logits, temperature, threshold, score construction, precision and comparison operator. Prefer applying the same transformation at fit and evaluation time. Do not round probabilities before decisions.

Verification: random and boundary logits produce identical masks under the analytical conversion, subject to explicitly tested floating-point tolerance. Multiclass aggregation needs its own declared transformation; do not silently apply a binary identity. Preserve historical results and publish a correction lineage.

### R06 — Silent population changes and stale cache reuse

Locations: swarm/math_audits/mmfb_resim.py; notebook run_eval_cli, grid-result reuse, test-result reuse; trainer _examples.

Dictionary construction can overwrite duplicate IDs. Inner intersections and skipped gold-label conflicts can hide a changed denominator. Existing output files are reused without demonstrating that their inputs and configuration match the current request.

Fix: load a declared expected roster; validate unique keys before building dictionaries; reject conflicting gold labels; enumerate every status. A reusable result must match a fingerprint of population and label hashes, checkpoint, code, prompt/form/order, objective, seed, runtime, calibration and policy. Write completion markers atomically only after artifact validation.

Verification: inject one duplicate, one missing ID, one label conflict, one invalid answer and one interrupted file. Each produces the specified diagnostic or explicit status count. Change one fingerprint field and prove stale reuse is rejected. Valid unchanged outputs may be reused.

### R07 — Adapter initialization

Location: finals/code/laya_trainer.py, get_peft_model before explicit seed handling in the reviewed training paths.

Fix: initialize all relevant RNGs before creating model/adapters. Include worker seeds and relevant device settings. Do not claim strict GPU reproducibility solely because a seed argument exists.

Verification: save initial trainable-tensor hashes from two same-seed constructions; compare against another seed. Record software/hardware and nondeterministic operations.

### R09 — Verification must fail when evidence is missing

Location: swarm/math_audits/auc_recompute.py.

Executed locally against the repository snapshot: four FILE ABSENT messages and process exit 0. This cannot serve as a successful verification gate.

Fix: explicit data-root CLI; separate inventory mode from strict verification mode; require all designated inputs in strict mode. Exit nonzero with a machine-readable unavailable status when required evidence is absent.

Verification: absent, corrupt, mismatched-hash and valid fixture bundles. Do not “fix” this by fabricating empty data or treating unavailable AUC as zero.

### R10 — Numeric allowlist is not semantic verification

Locations: finals/paper/tools/verify_draft.py, verified_numbers.json, finals/paper/draft/paper.tex.

The original draft passes the verifier. A scratch draft swapping 0.6020 and 0.2037 also passes. The verifier checks allowed numeric tokens rather than their association with arms and metrics. It is useful for editorial screening, not scientific certification.

Fix: typed claim records with stable IDs, metric/task/population/arm/source and generated tables. Verify source hashes and permissible formatting tolerances.

Verification: winner/base swap, dataset swap, denominator change and changed source hash must fail. Harmless formatting changes should pass. Preserve tests for scientific notation and multiline citations separately.

## Unresolved checks: do not label these proven bugs

- Loss masking and padding: verify that only intended answer tokens contribute, padding does not change loss, and gradients reach exactly intended trainable parameters. Compare native and soft-CE objectives against a hand-computed small example using the pinned library version.
- Tune path discrepancy: 0.7389 versus 0.6261 requires E1's per-item reconciliation, not speculation about fraud or a known cause.
- Checkpoint hash discrepancies: compare machine-readable source/destination manifests. Equal byte size is not cryptographic equality; a narrative transcription explanation is not restoration verification.
- Runtime-specific behavior: an uncommitted repaired script may differ from the public notebook. Archive the exact executed code before attributing a result to either implementation.

## Artifact/database contract — R01, R06, R11, R14, R24

No live external database was accessed in this review. The following is a proposed schema and integrity contract for files or a relational registry.

| Entity | Required identity and fields | Integrity check |
|---|---|---|
| Population | population_id, dataset/revision, split, item IDs, label schema, roster hash, license/access status | Unique IDs; expected count; immutable roster |
| Exposure | item_id, study/run, role, first-use event, selection visibility | Check overlap at the level of each claim, including historical exposure |
| Run | run_id, parent run, code SHA, config hash, checkpoint hash, environment, seed, start/end/status | Referenced artifacts exist; incomplete runs cannot be headline evidence |
| Prediction | run_id, item_id, form, arm, gold, raw output/logits, parsed output, status | Unique compound key; known labels; exactly one final disposition per expected item |
| Score | score_id, prediction reference, orientation, class order, aggregation, temperature, precision | Transformation reproducible; higher-risk and higher-confidence never confused |
| Decision | policy_id, score_id, fit population, threshold, final accepted mask | Fit/evaluation separation; exact actual coverage; no dropped undecided rows |
| Metric | metric_id, task, population, arm, denominator, status counts, point estimate, uncertainty recipe | Recomputed from references; native and mapped labels stay separate |
| Claim | claim_id, metric_id or source, text/table location, evidence level, review status | No orphan claim; source hash validated |
| Artifact | path/URI, SHA-256, bytes, creation lineage, access classification | Relocation does not change identity; hashes verified after copy |

Keep gated data and credentials out of git. Publish schemas, synthetic fixtures, scripts, and permitted aggregate outputs. Provide licensed reviewers a manifest and authorized access mechanism where redistribution is prohibited.

The reviewed PATH_MANIFEST.json has 53 entries totaling 52,135 rows, but these are artifact rows across runs, not 52,135 distinct research examples. Resolve the unidentified 210-row artifact and score-path provenance before treating the manifest as complete scientific lineage.

## R15 — Recoverable October features

These local files existed during review; they were not uploaded:

| Local project path | Index population | Feature bytes |
|---|---:|---:|
| data/processed/protocol/ncp_transfer_probe_v1/full/features.f32 | 78,336: 71,072 train + 7,264 test | 181,739,520 |
| data/processed/protocol/ncp_transfer_probe_v1/pilot/features.f32 | 12,024: 5,000 train + 7,024 validation | 27,895,680 |
| data/processed/protocol/ncp_transfer_probe_v1/verite/features.f32 | 663 binary true/OOC items | 1,538,160 |

Each byte size equals rows × 580 × 4; the recorded layout is 576 pooled features plus 4 decision features. Matching size is necessary, not sufficient. The local full-probe summary's source fingerprints matched the inspected train_probe.py and score_probe_full.py.

Next steps: hash feature/index files; prove row ordering and label mapping; verify extraction checkpoint, prompts and score basis; determine whether saved fitted coefficients exist. If coefficients are unavailable, refitting a logistic probe is a new, separately logged training operation. It needs no new VLM inference but is not a pure recomputation of the original fitted model. Do not substitute these October features into E3 unless its registered representation and provenance match.
