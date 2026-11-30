# Claim-to-experiment map, 2026-11-29

Revision resolution plan, M5 preparation. Every claim in the
short paper (`finals/paper/short/paper.tex`) and every headline
claim in the final record's surviving list is mapped to the
experiment that carries it, its metric, its population, and its
evidence level: recomputed (re-derived from stored per-item
files in a named pass), stored-file verified (checked against
surviving artifacts without a full recompute), or receipt-only
(a run record whose per-item files do not survive). The M1
exposure ledger's corrections and the M7 constructed-control
outcomes are applied where they touch a claim. Claims are kept
in separate rows by kind: adaptation, transfer, ranking,
calibration, and abstention are never pooled into one row.
Counts at the end: orphan claims 1, pooled claims 1 underlying
claim in 2 wordings.

> **Resolution banner, 2026-11-29 (desk pass 3).** Both flags
> recorded in this map are resolved by documentation in
> `CLAIM_MAP_RESOLUTION.md` (same directory): the S11 orphan
> by replacement with the verified 0.9500 accuracy form, and
> the S8 / R2 pooled claim by de-pooling in the short paper
> plus a dated erratum appended to the final record. The
> flags below stand as written, as history. Whether M5 is
> closed is the reviewer's call, pending their confirmation.

## Short paper claims

S1. MMFakeBench test macro-F1 0.6020 against baseline 0.2037,
delta +0.3983 [+0.3853, +0.4108], scored exactly once.
Kind: adaptation. Carrying experiment: Part I main run.
Population: official test, 9,999 comparable rows. Level:
recomputed (mmfb_resim at e0c0357; recompute_scoring at
74e4ebc). Stands.

S2. "Above every directly compared fine-tuned system on that
protocol, below only a frontier-model agent system" (abstract;
conclusion: "first among trained systems"). Kind: external
comparison. Carrying evidence: the verified comparator table
closed against the papers' own tables on 2026-11-24 (GPT-4V
0.488 test, SCPO 0.573, MMD-Agent 0.615/0.610), not an
experiment of this study. Level: stored-file verified
(extractions on file). Caveat carried: DeceptionDecoded 0.5866
is an unverified split and no claim rests on it. Not an orphan,
but the paper must label it a literature comparison, not a
result.

S3. Inference cost about $0.04 per 1,000 predictions at 0.16
seconds per item. Kind: cost. Carrying: the run cost ledger.
Level: receipt-only (pod receipts; the money ledger closes at
record level). Stands as a receipted cost claim.

S4. NewsCLIPpings trained accuracy 0.5104 against baseline
0.5141; H2 NOT MET. Kind: adaptation. Population: validation
7,024. Level: recomputed. Stands. The macro-F1 counter-move
(0.4036 to 0.4436) is a different metric and stays a separate,
labelled read, never merged into this row.

S5. VERITE transfer accuracy 0.3506 against baseline 0.3467;
H3 NOT MET. Kind: transfer. Population: full 1,001-row local
extraction. Level: recomputed. Stands.

S6. Stage B evidence headline +0.2467 is an abstention
collapse: the evidence arm labels 294 of 300 pristine and
scores falsified headline accuracy 0 of 148. Kind: abstention.
Carrying: Stage B probe plus the scorer audit. Level:
recomputed (audit_scorer reads; tempered rescoring at
3100886). Correction applied: under the specified threshold
rule the same arm reads headline 0.3200 with falsified
headline-correct 4 of 148; the collapse stands on the choice
side under both rules, and fitted rows are cited only in
their specified-rule form. M7 control note: leg 2's lost-correct
counts on this arm are faithful counts (the controls show the
instrument silent on an oracle and firing on random abstention
at the implied rate), so the collapse read is an accounting
fact, not an instrument artifact.

S7. The NewsCLIPpings null is not a data-size artifact: scale
probe headline 0.0467, delta -0.3833 [-0.4433, -0.3267],
including-uncertain at chance. Kind: adaptation. Level:
recomputed exactly (2026-11-29 strict run). Stands.

S8. Thesis: "adaptation gains are dataset-conditional."
POOLED as written. It is a summary sentence spanning three
datasets and two claim kinds (adaptation and transfer). It
carries no measurement of its own; it is carried jointly by
S1, S4, S5, S7, and S15 as separate rows. In the revision it
must be stated as a summary of those rows, never as a pooled
result. This is the map's one pooled claim (see counts).

S9. H1 MET and H4 MET (winner minimum per-class tune recall
0.6129). Kind: adaptation, selection. H1 is carried by S1,
recomputed. H4 rests on the tune read whose per-item
predictions do not survive: level receipt-only, the same
receipt family as the 0.7389 tune macro-F1 (bundle manifest
entry 21, missing). H4 stands as registered but at receipt
grade until E1 lands.

S10. H5 MET with qualification: fit-split ECE 0.2664 to
0.0865; fitted temperature harms the evaluation read 0.1056 to
0.3955; split-half fit repairs 0.0994 to 0.021. Kind:
calibration. Level: recomputed, with three M1 corrections
applied. First, the stored-file raw ECE is 0.1060, not
0.1056. Second, the "held-out" evaluation population is the
full 1,000 validation items, of which 490 trained the winner,
105 selected it, and 105 fitted the temperature; the claim's
population must be named as mixed. Third, on the disjoint
confirmation 300 the same read is 0.2143 to 0.2506, harm
about an eighth of the recorded size, and the split-half
repair is a same-population result. With those corrections
the claim stands in this form: a temperature fitted on one
distribution can harm another, at the measured sizes, and a
matched fit repairs it on the same population.

S11. Metadata leakage ceiling 0.9150 macro-F1 on the tune
split (and 0.8510 on test in the warnings section). Kind:
benchmark warning. ORPHAN as stated: math audit 1 found no
stored variant that reproduces macro-F1 0.9150 (all-val
0.8974, dev 0.9405, confirmation 0.9059, tune-105 0.9692), so
the number has no carrying artifact. What is verified
separately: the source-pair rule's all-val accuracy 0.9500
reproduces, and 13 of 14 source pairs are label-pure, so the
metadata ban the ceiling justifies stands on other evidence.
The revision must reword or drop the 0.9150 figure itself.

S12. Stage A evidence effect is small and unconfirmed:
+0.0200 [-0.0267, +0.0667], ahead at fixed coverage, strata
gradient descriptive only. Kind: evidence at inference (kept
separate from adaptation and from abstention). Level:
recomputed. Stands, read as ABSTAIN under the delta rule.

S13. The corrected cross-stage delta is +0.0500 [-0.0533,
+0.1533]; the stored +0.4367 was a scorer defect artifact.
Kind: evidence, cross-stage. Level: recomputed through one
code path. Stands.

S14. The fact-check inclusion contrast is untested: zero
fact-check passages in all 193 non-empty probe evidence sets,
so P1A and P2A are numerically identical. Kind: evidence.
Level: stored-file verified (G10 census, recomputed in the
fix-execution pass: 0 of 512 passages on every field). The
claim is an untested marker, not a negative result, and must
be worded that way.

S15. VERITE four arms on the held-out 200 (0.285, 0.320,
0.325, 0.330); ADAPTED minus TRANSFER +0.010 [-0.080, +0.095],
registered success NOT MET. Kind: transfer and in-benchmark
adaptation, stated as two rows in the revision (transfer:
TRANSFER against BASE; adaptation: ADAPTED against TRANSFER).
Level: recomputed exactly. Stands.

S16. VERITE full-set reads: BASE 0.3526 and TRANSFER 0.3586
as clean descriptives; ADAPTED 0.4725 inflated by
construction (801 of 1,001 rows are its train and tune side).
Kind: transfer. Level: stored-file verified. The 0.4725 must
never appear as a headline; the paper already discloses the
inflation and the revision keeps that disclosure attached to
the number wherever it appears.

S17. Arm W: no reliable headline effect (fitted -0.0500,
plain +0.0267, signs flip); its pair-only arm shows no
pristine collapse, the mirror of Stage B. Kind: evidence and
abstention, two rows in the revision (the effect row reads
ABSTAIN under both threshold views; the mirror row is an
abstention diagnostic). Level: recomputed under both rules.
M7 control note as in S6.

S18. The EvidenceGate trigger is not a selective routing
device at its registered threshold: it fired on every pilot
item, and on all 300 probe items in both stages. Kind:
abstention, instrument. Level: recomputed (fire rate 1.0 at
every swept knob 0.05 to 0.50, fix C). Stands.

S19. Live retrieval is not reproducible at a one-day lag:
mean Jaccard overlap 0.2161 over 60 re-retrieved pairs. Kind:
method. Level: stored-file verified (the overlap audit
artifact). Stands.

S20. Screen wording: W1's ranking replicates on confirmation
items (screen AUC 0.5744 against the control's 0.4308) while
every variant fails the registered raw-gain leg (best -0.1533
[-0.2433, -0.0633]); the battery's membership changes and it
is inadmissible on confirmation items. Kind: ranking. Level:
recomputed (G12 corrected reads). Stands, with the gain leg
and the ranking leg kept as separate rows in the revision.

S21. The Phase 3 trained-form screen reads AUC 0.8730 on the
confirmation 300 against the base control's 0.4308. Kind:
ranking. Level: stored-file verified with an exception: two
stored score variables exist, and on the prediction file's
fake_probability column the AUC is 0.8775; the number must
name its score variable (bundle manifest entry 20). Stands
as a named-score claim.

S22. Screen AUC barely moves between stages or arms on the
probe (Stage A 0.5911 and 0.5819; Stage B 0.5917 and 0.5798).
Kind: ranking. Level: stored-file verified (noul report
reads). Stands. Read beside the autopsy's sharper statement:
choice-score macro AUC sits at 0.47 to 0.54 in every
NewsCLIPpings and VERITE read, against 0.84 to 0.93 on
MMFakeBench; the two AUC families (screen and choice) are
different quantities and the revision must not merge them.

S23. soft_ce beats rlcd in all six matched pairs. Kind:
adaptation, objective comparison. Level: stored-file verified
(grid receipts). Caveat carried from the record itself: the
library's rlcd identity against published methods of the same
name is unverified, so the claim is for the library objective
as implemented only.

S24. Fragility reads: second seed tune 0.7320; data-size
curve 0.1168 at 122 items, 0.3670 at 245, 0.6598 at 490;
LoRA rank 32 collapse; head-only at most 0.4899. Kind:
adaptation. Level: receipt-only (grid and run receipts; no
per-item files for these reads survive on this VM). They
stand as receipted supplementary reads, and the seed read in
particular must not be upgraded in wording: two seeds cannot
bound a variance, and the winner's selection margin over the
runner-up (0.0202) is under three times the one observed seed
gap (0.0069).

S25. Contribution claim: an abstention-accounting standard
for arbitrated verdicts (headline, including-uncertain,
decided fraction, per-class recalls as co-primary). Kind:
abstention, methodological. This is a proposal, not a
measurement; its carrying evidence is the Stage B and Arm W
worked examples plus the M7 controls. Its validation status
is graded in reviewer_m8/M8_EVIDENCE_NOTE.md: the counting
legs are validated at the controls' scope, with a measured
discrimination limit on these checkpoints. The revision
states the standard with that scope attached.

S26. Warnings section's fitted-operating-point warning:
sixteen of eighteen fitted temperatures at the grid cap,
split-half refits swinging across the range. Kind:
calibration. Level: stored-file verified (drill artifacts;
the fix-execution extended refits found interior optima for
three of four fitted forms and are cited beside the original
reads, not over them). Stands with that refinement.

## Final record surviving claims (section 7)

R1 (record claim 1) maps to S1, S2, S9. Stands with H4 at
receipt grade.
R2 (record claim 2, the dataset-conditional claim) maps to
S4, S5, S7, S15. POOLED in the record's wording as one claim
across three datasets; it is the same underlying claim as
S8, and the same rule applies: a summary of separate rows,
not a pooled measurement.
R3 (record claim 3, calibration) maps to S10 with its three
corrections.
R4 (record claim 4, evidence at the frozen model) maps to
S12.
R5 (record claim 5, the wording result) maps to S20 and S21,
with the gain leg and ranking leg separated.
R6 (record claim 6, fitted operating points) maps to S26.
R7 (record claim 7, retrieval reproducibility) maps to S19.

The record's died list (Stage B headline as a gain, the
cross-stage story, the drill deployments, the battery as a
settled deployment, Wikipedia as an improvement, the trigger
as a routing device, the VERITE adaptation expectation) is
not mapped row by row: those claims are retracted in the
record itself, and the revision's duty is only that none of
them re-enters the paper in softer wording. Checked against
the short paper: none does; the Stage B and Arm W material
appears there only in the corrected, accounting form of S6
and S17.

## Counts

Orphan claims: 1 (S11, the 0.9150 ceiling as stated; its
underlying ban is verified on other evidence).
Pooled claims: 1 underlying claim in 2 wordings (S8 in the
paper, R2 in the record), each required to resolve into its
separate rows in the revision.
Receipt-only headline claims: 3 (S3 cost, S9's H4 half, S24
fragility family), each labelled at its grade wherever the
paper states it.

## Checker

Checker: this agent run (Muse subagent, LAYA reviewer-response
desk pass, M5 claim-map job), 2026-11-29. Type: AI check.
Checked: every short-paper claim against the paper text; every
record surviving claim against LAYA_FINAL_RECORD.md section 7;
each evidence level against the bundle manifest
(reviewer_m4/BUNDLE_MANIFEST.md), the M1 ledger's corrections,
and the M7 controls results. Artifact signed off:
reviewer_m5/CLAIM_MAP.md.
