# Revision resolution plan, 2026-11-29

How every item on the external reviewer's checklist gets resolved, in
what order, with what work, and what evidence closes it. Sources: the
reviewer's checklist (M1 to M8, minors 1 to 5) as relayed by the owner
on 2026-11-29, and its repair plan at `reviews/2026-11-29/`
(`REVIEW_AND_REPAIR_PLAN.md` items R01 to R25,
`VERIFICATION_AND_GRADING.md`, `CODE_AND_DATA_FINDINGS.md`). The
route to the paper is `swarm/consult/RESEARCH_COMPLETION_ROUTE_2026-11-29.md`;
this plan is the resolution document of record for the checklist, and
the route remains the document of record for the paper's shape.

Closure rule, the reviewer's own: an item closes only with a code or
document change, a verification artifact, and a named checker. A prose
declaration closes nothing. Statuses use the standing words:
completed, diagnostic, registered, blocked, superseded, each dated.

One correction to the reviewer's ordering, stated openly: the route
calendar placed GPU Session 1 on Dec 2 to 4. The owner ordered the
session forward on 2026-11-29 ("start experimenting and researching
with the gpu and all the resources you have, use effectively, and
find solutions", 18:44 ET), and the session launched the same evening
(relaunch 19:03 ET, after a wrong-GPU server was stopped). The desk
items the reviewer wanted closed first (M1, M2, M7) run in parallel
on stored files, and E4's interpretation is held until M2 reports
(see M2). No verdict from the session is final until its checklist
items land.

## M1. Populations and exposure are not described consistently

Maps to R01, R02, R14, R21, R24.

Status: desk pass running, 2026-11-29.

Resolution: an item-level role and exposure ledger built from the
stored rosters. For MMFakeBench it records the 490 train, 105 tune,
and 105 calibration items drawn from the official 1,000-item
validation population, which reads used which role (selection,
CAL-1 fitting, the full-validation diagnostics at 0.769 accuracy and
0.9302 AUC, which are mixed-population reads and are labelled as
such), and the October test-exposure timeline from
`reports/baseline/MMFAKEBENCH_TEST_ABLATION_2026-10-25.md`, stated
separately from the winner checkpoint's single test scoring. For
NewsCLIPpings and VERITE the ledger records roles at the level the
stored files support. Every "held-out" wording in the paper and the
record is listed against the ledger and corrected or qualified.

Work: desk, stored files only. Deliverable:
`~/workspace/misinfo_run/reviewer_m1/` (the ledger and the flagged
wording list), copied under `swarm/reviewer_response_2026-11-29/`.

Closure evidence: exact overlap counts for every claimed held-out
result (zero prohibited overlap, or the claim relabelled);
corrected tables distinguishing mixed, development, and held-out
populations; the exposure timeline published beside the headline
numbers. Checker: the swarm hourly pass traces the ledger's counts
to the rosters.

## M2. Confirmed evaluation-code defects can change conclusions

Maps to R03, R04, R05, R06.

Status: desk pass running, 2026-11-29. The three defects are
confirmed in the Colab notebook's race cells (readout features
flattened to a scalar per item; repeated question-form rows aligned
by positional slicing; matched_coverage accepting the highest
failure risks, proven by the reviewer's extracted-function test).

Resolution: first establish whether the code that actually executed
in the pod carries any of the three. The executed code is on file:
the pulled runner scripts in `swarm/pod_capture_2026-11-29/`
(`run_run1_attempt2.py`, `run_run1_score.py`, `run_run2_fixed.py`)
and the study scorer `v2_probe/audit_scorer.py`. The check reports,
per defect class, present in executed code, present only in the
notebook, or absent, with file and line evidence. Then the notebook
code is repaired regardless: features joined by item and form IDs
with an exact roster assertion, matched_coverage accepting the
lowest failure risks with the final decision mask's actual coverage
reported. R05's threshold-space half is already resolved in the
record (the tempered rescoring and the adopted raw-equivalent
convention, `swarm/fix_execution/ADOPTED_CONVENTIONS_2026-11-29.md`);
the ledger counts the reviewer cites (150 against a specified 96
accepted for Stage B P1A; 133 against 88 for Arm W) are the
applied-rule reads and are cited only as such. R06's roster and
fingerprint discipline is adopted for every rerun: unique keys,
label conflicts rejected, reuse bound to a configuration
fingerprint.

Work: desk. Deliverable: `~/workspace/misinfo_run/reviewer_m2/`
(executed-code check, repaired code, synthetic regression tests),
copied under `swarm/reviewer_response_2026-11-29/`. The regression
tests are the reviewer's cases: the two-item inversion (risks 0.9
and 0.1, coverage 0.5) fails on the old matched_coverage and passes
on the repair; a permuted input order yields identical ID-joined
features; duplicate, missing, and conflicting fixtures fail
explicitly.

Closure evidence: the per-class verdicts on the executed code; the
test file and its run output showing fail-on-old and pass-on-new;
accepted counts after every decision stage agreeing with the
reported coverage. Gate: E4's interpretation, and any race rerun
(R22), wait for this check. The session's E4 arms may finish
training, but no ranking conclusion is drawn until M2 reports which
code the session's verdicts may rest on.

## M3. The selected model's tune result is unresolved

Maps to R08.

Status: running now, as Step 2 of GPU Session 1 (launched
2026-11-29, relaunch 19:03 ET). Registration:
`swarm/registrations/E1_TUNE_REJUDGE_REGISTRATION.md`, adopted under
the owner's 18:44 ET order (commit 05343dc).

Resolution: E1 re-judges the winner checkpoint on the exact 105
tune-partition items inside the paired validation files, writing
per-item predictions this time. The checkpoint is pulled into the
pod from the Hugging Face repo
RafiulHaiderbro/laya-vision-fullft-newsclippings and verified by
size and hash from the file, because it is not on the pod volume.
The historical receipt (tune macro-F1 0.7389) is preserved unedited
beside the new read, whatever it shows; the paired-path read of
0.6261 on the same 105 items is the number E1 must explain or
confirm.

Closure evidence: the per-item prediction file from the session
capture, with sizes and hashes computed from the files; the
reconciled tune read computed from it; and either an explanation of
every differing prediction (checkpoint, prompt, choice order,
runtime) or an explicitly unresolved account carried into the
paper's limitations. Checker: a desk recompute from the captured
file before the paper draft opens.

## M4. The main results are not yet independently reproducible

Maps to R09, R11, R12, R24.

Status: partly built. The 53 stored prediction files are inventoried
in `swarm/provenance/PATH_MANIFEST.md` (52,135 rows, each file with
its path, score variable, and hash). Two pieces remain, both
scheduled desk work.

Resolution, piece one, the strict verifier (R09): the reviewer's
executed check stands, `swarm/math_audits/auc_recompute.py` prints
FILE ABSENT for missing inputs and still exits 0. The verifier is
repaired to take a data root, to separate inventory mode from strict
mode, and to exit nonzero with a machine-readable unavailable status
when a required input is absent. The same fail-closed rule is
applied to the other recompute scripts named in CLAUDE.md's How to
verify section.

Resolution, piece two, the controlled-access bundle (R11, R12): a
single bundle manifest naming, for every headline metric, the exact
executed script, its commit, the environment, the checkpoint
identity and hash, the population roster, and the per-item file with
its hash, so a reviewer reproduces each headline from the designated
artifacts without new inference. Where a data licence forbids
release, the bundle states the licence and the regeneration recipe
instead of the file. The W1 checkpoint pull (owed from the
2026-11-29 capture, checkpoint preserved on the pod volume as a
verified 8-part split) is part of this item: the pull lands in
Session 1's window and its hash is verified after the copy, which
is also R12's restoration check.

Open sub-item (R15): the review asserts October frozen-feature and
index files survive in a local working folder it inspected, with
byte counts that match rows times 580 times 4. This VM holds no
such array (desk verification, finding 10330bd2). Before E3's
results are interpreted, the desk inventories those files wherever
they live, hashes them, and verifies row order, split, and labels;
if verified, the recovery is recorded as a recovery, not a new
probe, and E3's fresh featurization is read against it.

Closure evidence: the strict verifier failing on a missing-input
fixture and passing on the complete bundle; the bundle manifest
with every headline metric traced to a per-item artifact or a
named licence exception; the W1 checkpoint hash verified at its
durable location.

## M5. The claims exceed the demonstrated generalization

Maps to R14, R18 (in part), R20, R23, R25.

Status: paper-stage work, on the short paper
(`finals/paper/short/paper.tex`), during the Dec 5 to 9 draft
window of the route calendar.

Resolution: the abstract and conclusion are narrowed to what each
experiment shows, and a claim-to-experiment mapping table is built
into the draft's working papers: every claim in the paper, the
experiment that carries it, the metric, the population, and its
evidence level. Benchmark adaptation (MMFakeBench), transfer
(NewsCLIPpings, VERITE), ranking, calibration, and abstention claims
are stated separately and never pooled (R14). Unqualified ranking
language ("second overall" and similar) is scoped to its comparison
table or removed (R23). R20's mechanism language is bounded the
same way: metadata associations are reported as associations, and
any mechanism claim waits for the matched modality ablations, which
are Session 2 work and are not promised in this paper. The paper's
one primary question is the route's: headlines that abstention and
fitting can manufacture, and a ranking diagnosis that explains
where they cannot help (R25).

Closure evidence: the mapping table with no orphan claim; the
draft compiling with every headline number resolving to the claim
ledger (route F1, F2); a checker reading the abstract against the
table line by line.

## M6. The ranking experiment has conflicting interpretation rules

Status: CLOSED, 2026-11-29, before E3 ran.

Resolution as executed: the completion route's revised reading rule
(paired AUC-difference interval; a covered zero is inconclusive; no
representation-ceiling claim) was merged to main in commit 2023798,
and the E3 registration itself was then corrected by a dated
appended section in commit 43cd01e withdrawing the
representation-cap reading, the original text unedited. One
consistent dated protocol now governs E3:
`swarm/registrations/E3_FROZEN_PROBE_REGISTRATION.md` as corrected,
read with the route. The running session's Step 4 instructions
carry the revised rule and log its supersession in the session
runlog.

Closure evidence: commits 2023798 and 43cd01e; the session runlog's
decision line naming the revised rule. Checker: the desk pass of
2026-11-29, which verified both registration copies identical after
the amendment.

## M7. Abstention quality and statistical uncertainty are not established

Maps to R04 (controls), R13, R16, R17.

Status: desk pass running, 2026-11-29 (the constructed-controls
half); two session steps bear on the rest.

Resolution, controls half: the constructed-control protocol (route
item F4) is registered first, then run on the stored Stage A and
Stage B probe rows. Registration is covered by the owner's
2026-11-29 orders (the 18:44 ET blanket order and the relayed
reviewer checklist, which carries M7); no separate owner decision
is outstanding for it. Controls: oracle abstention on exactly the
items whose choice label is wrong; random abstention at the matched
count over 1,000 draws; a collapse ladder forcing fractions 0.0 to
1.0 of gold-falsified labels to pristine-and-decided; each read
under both threshold conventions. The output is the instrument's
operating characteristic: each leg's firing rate across the ladder.
This is what separates an accounting error from a legitimate
rejection (R16): leg 2's bar stands as registered, but its meaning
is reported with the control outcomes beside it, not alone.
Deliverables: protocol and results at
`~/workspace/misinfo_run/swarm_tests/constructed_controls/`,
copied under `swarm/reviewer_response_2026-11-29/`.

Resolution, uncertainty half: E-F, Step 1 of the running session,
measures the runtime jitter floor on a second runtime, which is
what separates runtime variation from sampling uncertainty (R13's
second half, R17's boundary discipline: bars stated as integer item
counts, exact acceptance inequalities). Group-aware resampling
(R13's first half) is desk work on the stored files where group
metadata exists, and is reported with its group counts or named as
unsupported where the metadata does not survive. D0, Step 3 of the
session (Stage A at k = 4 permutations), is the M7 diagnostic for
the decision layer: whether permutation averaging moves the probe
read, reported under its own name against the Stage A baseline.

Closure evidence: the operating-characteristic table with control
outcomes and both conventions; the E-F jitter number with its
runlog lines; risk and coverage reported together at matched actual
coverage in every paper table that uses them (route F6 supplies the
intervals and the risk-coverage curves).

## M8. The auditing method needs validation and a clearer contribution

Maps to R16, R18.

Status: gated, by design. It cannot close before M7 lands, and its
final form is the owner's choice once M7 lands.

Resolution: two closure paths, stated in advance. Path one: the
instrument validates. M7's controls show the legs separate
accounting errors from legitimate rejection with documented false
positives, and the outward leg gains evidence appropriate to its
scope (authorized per-item outputs for candidate systems, with two
independent human extractions for outward claims, R18). The
methods paper then claims a validated instrument at that scope.
Path two: the instrument does not validate, or the outward evidence
stays unavailable. The methods claim narrows explicitly to a
reporting standard and a single-system feasibility analysis: the
three-number accounting, the self-restatement, and the census
stated as a negative census of what releases do not carry (the
route's K4, already weakened to a provisional desk check by the
2023798 merge). Missing outputs are never reported as failing
systems on either path.

Closure evidence: on path one, the M7 operating characteristic plus
the external evidence set and its extraction checks; on path two,
the narrowed claim text in the draft with the census scoped as
above. Owner decision: which path the paper takes, taken once M7
reports and before the Dec 5 to 9 draft window closes.

## Minor revisions

| # | Item | Resolution | Closure evidence |
|---|---|---|---|
| 1 | Standardize metric names; state the task type per number | A metric naming standard applied at the draft: accuracy, macro-F1, AUC, coverage, and selective risk are never interchanged, and every number carries its task namespace (native four-class MMFakeBench, native three-class VERITE, binary probe, NOUL decision). Maps to R14. The path manifest's score-variable stamps are the model. | The claim-to-experiment table (M5) checked against the standard; no pooled or cross-task figure in the draft. |
| 2 | Every table self-contained | Each paper table carries dataset, split, item count, checkpoint, metric, uncertainty, and evidence source. The MMFakeBench test table states 10,000 attempted against 9,999 comparable rows wherever the headline appears. | Table-by-table check against the standard during the Dec 10 freeze sweep (route F1). |
| 3 | Synchronize documentation | This plan plus the 2026-11-29 CLAUDE.md refresh is the first instalment. Standing rule from tonight: every status in CLAUDE.md, the README, the registrations, and the final record uses the dated status words (completed, diagnostic, registered, blocked, superseded), and a status that moves is updated in the same commit that moves it. Maps to R23. | The refresh commit; the freeze sweep re-walks every path and status line in CLAUDE.md. |
| 4 | Verify references and comparison claims | Route F8 executed at the desk: the nine canonical additions verified against their sources by a person, the duplicate MMFakeBench, NewsCLIPpings, and VERITE keys merged, the VERITE and Pineau years and the LoRA venue checked. Unqualified "best" or "second overall" claims scoped or removed (with M5). | The bibliography compiles; the F8 diff with each entry's verification noted; no unscoped ranking claim in the draft. |
| 5 | State limitations and AI involvement clearly | The draft's limitations section states: the historical test exposure (M1 ledger), the receipt-grade numbers that remain receipts, the reconstructed notebook sections (R12), the unavailable artifacts and their licence reasons (M4), and the human versus AI review roles, with the AI-use disclosure IEEE requires (route section 1). Authorship and disclosure wording is owner-gated (below). | The limitations section checked against the M1 ledger and the M4 bundle manifest; the disclosure text as the owner approves it. |

## Owner-gated items

Each needs the owner's word; none is assumed from any blanket order
except where stated.

- K2 declaration (route F3): record K2 as met by construction under
  Amendment 1 (at most two of the eight frozen systems can ever fail
  a leg under the design-pass precondition, against a floor of three
  across two benchmarks), and move the audit's lead as the
  hypothesis prescribes. Drafted and waiting.
- Route B seed variance: two further seeds of the winner recipe,
  validation and tune only, per-item files written. Draft at
  `swarm/SEED_VARIANCE_ROUTES_DRAFT_2026-11-24.md`. (Route A, one
  further test read, stays a separate and heavier decision; the
  test set stays closed until the owner says otherwise.)
- Similarity audit network window: one approved window to finish
  the encoder download and run one tar stream pass, VERITE leg
  first. State: `swarm/similarity-audit/BLOCKED_REPORT.md`.
- M8 closure path: validated instrument or narrowed reporting
  standard, chosen once M7 lands (see M8).
- Authorship and AI-use disclosure wording for the IEEE paper
  (route owner decision 6).
- The board's delta-layer package and the fix ledger's standing
  owner-decision items: the route records that these can wait until
  after December 11; none blocks the paper.
- Not gated: the F4 constructed-control registration (M7). It is
  covered by the owner's 2026-11-29 orders and the desk pass is
  already running under them.

## Order and calendar, against SARD on December 11

Before the paper draft (draft window Dec 5 to 9, freeze Dec 10):

- M6: closed (2026-11-29).
- M1 ledger, M2 executed-code check and repairs, M7 controls: the
  desk pass running now; these land first because M5's mapping
  table and every paper number depend on them.
- M3 (E1) and the session's E-F and D0: Session 1, running.
- M4's strict verifier: desk, before the freeze sweep can mean
  anything. The bundle manifest's first version lands with the
  draft; the W1 pull lands in Session 1's window.
- Route desk fixes F1, F2, F6, F8, F9 (number reconciliation, the
  self-restatement table, intervals and risk-coverage curves, the
  bibliography, the IEEE format pass): Dec 1 to 4 window, in
  parallel with the session.
- Owner decisions K2 and the M8 path: needed inside the draft
  window, K2 before the audit sections are written, M8's path
  before they are finished.

After December 11, without blocking the paper:

- Route B seed variance (owner-gated), the VERITE ranking arm, the
  similarity audit (owner-gated window), the sufficiency race rerun
  on repaired code (R22: verdicts preserved, no rerun until M2
  closes), the full-split run on the NRP Jobs route (blocked on
  kubectl namespace access), and the delta-layer package decision.

## Run order, in one place

Session (GPU, running): configuration verified against the
documentation, then E-F (M7, R13, R17), E1 (M3), D0 (M7 diagnostic),
E3 (M6 protocol, ranking question), E4 (ranking arms; conclusions
held for M2). Capture 30 minutes before the pod limit, hashes
computed from the files.

Desk (running or scheduled): the reviewer-response pass (M1 ledger,
M2 check and repairs with regression tests, M7 controls), then the
M4 strict verifier and bundle manifest, the R15 feature inventory,
and route fixes F1, F2, F6, F8, F9.

Paper (Dec 5 to 9): the short paper narrowed per M5, tables per
minor 2, metrics per minor 1, references per minor 4, limitations
and disclosure per minor 5, the audit sections written to whichever
M8 path the owner chooses. Freeze Dec 10 with the strict verifier
and a status re-walk. SARD Dec 11.

## Addendum, 2026-11-29: the reviewer's six requirements, adopted

The reviewer accepted this plan as the response plan and added six
requirements. All six are adopted and bind the work named.

1. Named checkers. Every closure names an identifiable checker (a
person, or an identified agent run with its date), what they
checked, and the artifact signed off. AI checks are labelled as AI
checks. "Desk pass" and "swarm hourly pass" are processes, not
checkers, and no longer appear as checker lines; the M1 section's
checker line is superseded by this rule and the ledger's own
checker block governs.
2. E1 checkpoint identity is a prerequisite, not a by-product. The
pulled winner file's hash is compared against the expected winner
hash on record (the STEP0 gate report's proven hash for
stagea_winner) before judging. A match establishes identity; the
repository name alone establishes nothing. On mismatch or no
comparison, E1 is reported as evaluating a candidate
reconstruction.
3. M7's validation criteria are frozen before its outputs are
examined: which controls fire which legs, which must not fire,
acceptable false-positive behavior, and at least one legitimate
rejection policy among the controls, with expected behavior
written in advance.
4. Evidence constrains M8. The owner chooses the paper's emphasis;
whether the instrument is called validated follows the declared
criteria only. Synthetic controls validate within those controls;
external validity needs external evidence; the missing-output
census stays scoped to the systems, sources, and search window
actually checked.
5. E-F is reported as observed disagreement between two executions
and configurations. It is not a general jitter floor, not a
variability bound, and not seed or population uncertainty; those
are reported separately or not at all.
6. Availability is not reproduction. A licence exception explains
an unavailable file without verifying its result. A matching hash
verifies a copy; restoration additionally requires the checkpoint
to load successfully with its configuration confirmed. M4's W1
closure evidence is read with this rule.

One further consequence the reviewer names for M2, adopted here:
if the executed code proves defective, delaying interpretation is
not enough; the affected features or scores are regenerated. If
the defects are notebook-only, that distinction is preserved and
unaffected runs are not invalidated.

M6's remaining evidence need is also recorded: the plan's
"corrected before execution" claim is fully evidenced only when
the session's timestamped runlog, naming the revised rule, is in
the capture. That runlog is part of Session 1's capture list.

## Addendum, 2026-11-29: the reviewer's updated assessment (19:58 ET)

The reviewer re-checked main at e339a1b, focused on the M1 to
M8 evidence, and kept the recommendation at MAJOR REVISION:
"the paper still needs major revision" until the remaining
blockers resolve. The updated state, item by item:

- M1: evidence assembled; wording revised. The ledger
  separates the 700 development items from the 300
  confirmation items, the paper labels the CAL-1
  full-validation read as mixed-population with a disjoint
  confirmation result beside it, and the October test read is
  disclosed. Remaining check named by the reviewer: no
  unqualified "held-out" claims in the final paper. That
  sweep ran in desk pass 3 tonight
  (reviewer_m1/HELDOUT_SWEEP.md): 15 instances, 2 fixed, 13
  passing as written.
- M2: repaired copies and tests added; the original files
  remain untouched as historical evidence. The tests
  reproduce the old defects and pass against the corrected
  implementations. The stored-data exercise stops at the
  probe because its feature file is missing, so the fixes
  are demonstrated but there is no repaired probe result
  yet. Standing rule adopted from this item: future analyses
  use the repaired code, and the old code is preserved as
  historical evidence.
- M3: still open. No E1 results artifact exists yet; the
  paper labels the tune values receipt-grade meanwhile,
  which the reviewer calls the right caveat.
- M4: much improved, not fully closed. The strict verifier
  has missing-input proof runs; the bundle manifest traces
  22 headline entries (16 verified, 4 exceptions, 2
  missing); availability and reproduction are correctly
  distinguished. The missing entries and whether the full
  bundle enables independent reproduction still matter.
- M5: paper revised and compiled; the claim map separates
  result types and the wording changes are documented. The
  map's two open items, one orphan claim and one pooled
  claim in two wordings, were resolved by documentation in
  desk pass 3 tonight (replacement and de-pooling,
  reviewer_m5/CLAIM_MAP_RESOLUTION.md, with a dated erratum
  appended to the final record), pending the reviewer's
  confirmation.
- M6: closed as a protocol correction. The paired
  AUC-difference rule governs E3; an interval covering zero
  is inconclusive.
- M7: partly passed; an important limitation is established.
  The hard oracle control and the random-control behaviour
  pass; the legitimate margin policy fails the registered
  discrimination ordering in Stage B under the specified
  convention, which limits the instrument's demonstrated
  scope.
- M8: the reviewer directs the narrower claim for now. The
  evidence supports a reporting and accounting standard and
  a bounded case study; it does not support calling the
  instrument broadly validated, and the broader variant
  should not be used unless its stated criteria are met.
  The draft already carries the narrower claim (Variant B).

The reviewer's three remaining blockers: E1's result and
checkpoint identity; the missing M5 claim-map items (resolved
tonight, above, awaiting confirmation); and a completed
reproducibility bundle for every headline claim. The
MMFakeBench adaptation result remains promising in the
reviewer's reading; broad transfer and a generally validated
abstention-audit method remain unestablished.
