# Verification, benchmark protocol, and grading

Companion to [the repair plan](REVIEW_AND_REPAIR_PLAN.md). “Recorded” means reported in repository artifacts; “recomputed” states exactly which input level was available. No new model run was conducted.

## Evidence grades

| Grade | Meaning | What it cannot establish |
|---|---|---|
| E0 | Missing/unavailable evidence | Any empirical result |
| E1 | Saved receipt, log, or summary inspected | Correctness of underlying predictions |
| E2 | Arithmetic independently recomputed from saved summaries | Item identity, split validity, or correct inference |
| E3 | Metrics reproduced from identified per-item outputs with population/provenance checks | Independent model execution |
| E4 | Independent clean execution reproduces the registered result | Generalization outside the evaluated population |

Grade each claim separately. More logs do not automatically raise a claim's grade. Statistical significance, model quality and reproducibility are different dimensions.

## Benchmark ledger

These are existing comparison points, not guaranteed future targets or interchangeable tasks.

| Dataset / task / population | Base | Adapted or alternative | Review status |
|---|---|---|---|
| MMFakeBench native 4-class, 9,999 comparable test rows | Accuracy 0.2642; macro-F1 0.2037 | Accuracy 0.6130; macro-F1 0.6020 | Base predictions locally recomputed; winner counts/per-class F1 independently checked from summary (E2). Historically exposed test population must be disclosed. |
| MMFakeBench full 1,000 validation rows | — | Accuracy 0.769; AUC about 0.9302 | Recorded diagnostic; contains examples assigned to development roles. Not a held-out headline. |
| NewsCLIPpings 7,024 validation pairs | Accuracy 0.5141; macro-F1 0.4036 | Accuracy 0.5104; macro-F1 0.4436; choice AUC 0.5243 | November recorded comparison (E1); accuracy does not improve. Macro-F1 change alone does not show strong discrimination. |
| VERITE native 3-class, 1,001 artifact rows | Accuracy 0.3467; macro-F1 0.2819 | Transfer accuracy 0.3506; macro-F1 0.2798 | Recorded comparison (E1); no broad transfer improvement. Explain difference from README population. |
| October NCP frozen probe, 7,264 test examples | Accuracy about 0.511 | Probe accuracy 0.574; AUC 0.598347 | Summary inspected; local features recovered, but original fitted model not independently rerun. Distinct training budget from proposed E3. |

For the MMFakeBench winner, summary arithmetic gives 6,129/9,999 correct and macro-F1 0.6020257; base gives 2,642/9,999 and 0.2037418. Difference in macro-F1 is 0.3982839. The saved resimulation interval is approximately [0.3853, 0.4109]; this review did not regenerate the interval from all November per-item rows. Small differences from earlier interval rounding are not a substantive contradiction.

Winner rejection accounting: 3,626 rejected, 6,373 decided, 4,070 correct among decided. Thus coverage is 63.736%, selective accuracy 63.863%, selective risk 36.137%, and correct-decided/all-comparable is 40.704%. There are 2,059 rejected correct and 1,567 rejected incorrect predictions. These are different metrics from native macro-F1. The gate reduces error among decided cases modestly relative to forced error (38.704%) while sacrificing coverage. Its value requires matched-coverage and utility controls.

VERITE's November 29 inverse-score check applies to the named OOC transfer/adapted arms: approximately 0.3920 and 0.3810 with reported intervals below 0.5. It is not a license to flip scores after observing evaluation labels, nor a statement about every class or arm. Keep any sign correction development-only and freeze it before evaluation.

## Checks actually executed during this review

Paths beginning /tmp refer to the temporary connector-fetched review snapshot, not an installed project environment.

| Check | Observed outcome | Interpretation |
|---|---|---|
| data/.venv-eda/bin/python data/workflows/verify_baseline_closeout.py | PASS for four pinned historical October artifacts | Does not verify November training. Historical populations: MMF 105; MMF 300; NCP: 7,024 attempted, 6 usable; VERITE 1,001. |
| Local scan of 146 prediction JSONL files against current 53-entry manifest | One exact matching current artifact identified | Broader November row-level coverage unavailable locally. |
| Standard-library recomputation of matching MMF test baseline | 10,000 attempted, 9,999 valid; accuracy 0.2642264; native macro-F1 0.2037418 | Supports this baseline result; invalid row remains accounted for. |
| Sum manifest row counts | 53 entries, 52,135 artifact rows | Inventory arithmetic only, not a unique-population count. |
| python3 /tmp/ppt-review/finals/paper/tools/verify_draft.py | PASS: 49 cited keys, 68 bibliography keys, 565 allowed numbers, 1,368 numeric tokens, 0 warnings | Editorial checker passes, not semantic proof. |
| Same verifier on scratch winner/base-number swap | PASS | Confirms R10 false-negative defect. Original manuscript was not modified by this test. |
| python3 /tmp/ppt-review/swarm/math_audits/auc_recompute.py | Four FILE ABSENT messages, exit 0 | Confirms R09 fail-open verification defect; no AUC reproduced by this command. |
| Exact extracted matched_coverage function on two-item synthetic input | Selects wrong high-risk item | Confirms R04 inversion. |
| Summary recomputation of MMF counts and mean class F1 | Matches values above | E2 for adapted result, not E3. |
| Tolerance-audit rerun | Reproduces 17 bars, 1 subquantum, 7 noninteger, 10 within floor, 14 flagged | Arithmetic reproduced; instrument's interpretation remains disputed under R17. |

No claim is made that the entire historical test suite passed. New regression checks below are requirements to implement, not tests already present or executed.

## Required verification commands and fixtures

Run these existing project checks after code repairs in the complete local workspace:

~~~bash
python3 -m unittest discover -s data/workflows/tests -v
python3 -m unittest discover -s data/workflows -p 'test_prepare*.py' -v
data/.venv-eda/bin/python data/workflows/verify_baseline_closeout.py
~~~

The public snapshot needs an independent offline fixture runner under R09; no such new runner is delivered by this documentation change. It must test R03–R07 and R10 without private images, model downloads, or inference. Then use the authorized saved-output bundle to reproduce metrics. A test that mirrors an implementation without testing a known failure does not close a defect.

For every command, retain exit code, stdout/stderr, dependency versions, input and code hashes, output paths and hashes. Strict checks must fail on missing required evidence. Separately record unavailable optional evidence.

## Next-experiment matrix — proposed, not executed

| Question | Comparator and controls | Primary measure | Pass/fail interpretation |
|---|---|---|---|
| Is the reported tune winner stable across evaluation paths? | Registered E1; identical 105 IDs, checkpoint, prompt/form and choice order | Item agreement and reconciled native F1 | Unexplained discrepancy blocks attribution; do not choose the better path after looking. |
| Does ranking training improve a valid risk score? | F5 CE comparator, fixed-budget ranking arm, random/oracle/anti-oracle | Registered AUC difference and risk at fixed actual coverage | Improvement claim needs positive lower paired CI against comparator and predeclared meaningful effect; inconclusive is not a win. |
| Does the representation contain useful NCP information? | Registered E3; same feature budget/population; simple linear baseline | Held-out AUC, paired group uncertainty | Positive result shows accessible information for this probe; negative result does not prove an absolute representation ceiling. |
| Is the MMF improvement mainly modality/source dependent? | Text-only, image-only, paired, controlled interference, source/event-held-out | Native macro-F1 and paired differences | Attribute only contrasts supported by matched populations; disclose realistic versus diagnostic inputs. |
| Does calibration improve decisions? | Uncalibrated and calibrated score; disjoint calibration/evaluation | NLL/Brier plus risk/coverage; ECE secondary | Report metric tradeoffs and domain shift; no target-risk guarantee from ECE alone. |
| Does the loop improve outcomes? | Frozen primary, registered loop and gating controls | Registered task metric plus actual coverage/utility | Preserve current NOT SUPPORTED verdict until a valid completed comparison changes evidence. |
| Does the audit instrument generalize? | Authorized external systems plus known-good/bad synthetic controls | Correct detection of accounting defects with false-positive rate | Meet registered external target or narrow the claim; missing outputs are not failures. |

Use matched training examples and compute budget where claiming method superiority. The October probe's 71,072 training examples cannot be silently compared as an equal-budget control to a smaller new probe. Choose adequate sample size using development-only effect/variance assumptions and group structure; do not infer power from a single arbitrary minimum.

Predeclare a practical effect threshold justified by use case and cost, not by the observed test result. For rejection, evaluate a declared utility such as c_error × errors/N + c_reject × rejected/N, and report a sensitivity range of cost ratios rather than a universal preferred threshold.

## Readiness grading without hiding critical failures

This is a proposed internal rubric, not a university's official marking scheme or a venue acceptance score.

| Dimension | 0 — blocked | 1 — documented | 2 — verified | Current assessment |
|---|---|---|---|---|
| Population/exposure validity | Overlap or unknown roles affects headline | Ledger and honest limitations | Claim-specific integrity checks pass | 0 for affected held-out/calibration claims |
| Evaluation correctness | Confirmed mask/alignment/threshold defects | Repairs implemented | Adversarial regression fixtures pass | 0 for affected race/gate paths |
| Reproducibility | Missing required artifacts/code | Manifests and accessible bundle | Independent per-item reproduction | 1 overall; stronger for identified historical baseline |
| Statistical validity | Wrong units/unsupported interpretations | Registered estimator and uncertainty | Group-aware analyses and controls verified | 1 for documented plans, unresolved substantive checks |
| Empirical support | Broad claim contradicted/unestablished | Scoped result documented | Registered comparative evidence reproduces | 1 for scoped adaptation; 0 for broad transfer claim |
| Methods novelty/validation | Instrument confuses errors with valid rejection | Defined contribution and controls | Valid external and synthetic validation | 0 for current broad methods claim |
| Reporting/accountability | Claims cannot be traced | IDs, owners, ledger and limitations | All headline claims resolve to verified evidence | 1 after this plan; actual owners still need assignment |

Do not average these numbers. A P0 failure cannot be offset by polished writing.

**Gate A — safe to interpret the repaired experiment:** R01–R06 closed.
**Gate B — credible empirical manuscript:** Gate A plus R07–R15, R21, R23–R24 verified for every headline result; limitations truthful.
**Gate C — defensible methods/generalization claim:** Gate B plus R16–R22 and R25, with required controls and external evidence.
**Gate D — independent reproducibility:** designated headline runs reach E4 or clearly state why only E3 is available.

The work presently falls short of A for affected new race/gate experiments and short of B for the full manuscript. This does not erase the recorded adaptation result; it limits which claims are defensible.

## Primary literature to anchor the revised framing

- MMFakeBench benchmark paper: https://proceedings.iclr.cc/paper_files/paper/2025/file/d6c53fe062716387ff0df73cc53de60c-Paper-Conference.pdf — compare native four-class metrics under explicitly described protocols, not mixed task mappings.
- NewsCLIPpings: https://aclanthology.org/2021.emnlp-main.545.pdf — contextual image/text mismatch requires an appropriate task-specific baseline.
- SelectiveNet: https://proceedings.mlr.press/v97/geifman19a/geifman19a.pdf — risk and coverage are established selective-prediction concepts; novelty requires more than renaming their accounting.
- Proper scoring rules: https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf — avoid claiming a categorical incompatibility between cross-entropy and probability/ranking learning.

These sources frame the critique; they do not independently validate this repository's experiment results.

## Closure record template

~~~text
Finding ID:
Accountable person:
Status:
Issue/PR:
Code commit:
Population/config/input hashes:
Exact verification command:
Expected outcome:
Observed outcome and artifact/hash:
Independent checker:
Remaining limitations:
Closure date:
~~~
