# Why MMFakeBench Won: A Comparative Math Autopsy

2026-11-29. Desk work, $0, stored files only. Every number below was
computed by `why_mmf_won_compute.py` (beside this file, output in
`why_mmf_won_out.json`) plus the AUC pass recorded in section 6, run
on the stored prediction files named in each table. Registered reads
reproduce exactly through this code path before anything is compared:
MMFakeBench winner validation accuracy 0.7690 and test accuracy
0.6130; Stage A P0 headline 0.4300 with 44 uncertain; Stage B P1A
headline 0.5000 with 6 uncertain; scale probe headline 0.0467 with
274 uncertain; VERITE held-out 0.285 / 0.320 / 0.325 / 0.330; VERITE
full-set ADAPTED 0.4725.

Definitions used throughout. Choice margin: top-1 minus top-2 of the
stored choice probabilities. Screen distance: absolute gap between
the stored fake probability and the governing threshold (0.5 unless
the arm's fitted threshold is named). Uncertain, for gated arms: the
audit verdict rule in `v2_probe/audit_scorer.py`, the two forms
disagree at the governing thresholds. Binary ECE: 10 equal-width bins
over the fake probability against the binary gold (fake means the
gold is not the real class). Top-label ECE: 10 bins over the largest
choice probability against argmax correctness. Macro OvR AUC: the
mean of the per-class one-vs-rest AUCs of the stored choice
probabilities, computed from the same files.

## 1. Margin structure, per dataset

| Read | File | n | Median margin | Margins under 0.01 | Margins 0.20 or more | Median screen distance | Screen within 0.01 of threshold |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| MMF winner, validation | mainrun_artifacts/.../trained_mmfakebench_val_v1 | 1,000 | 0.9136 | 0.4% | 92.5% | 0.4697 | 0.8% |
| MMF winner, test | mainrun_artifacts/.../trained_mmfakebench_test_v1 | 9,999 | 0.8230 | 0.6% | 89.4% | 0.4681 | 0.5% |
| MMF baseline, validation | mainrun_artifacts/.../baseline_mmfakebench_val_v1 | 1,000 | 0.2497 | 2.9% | 58.0% | 0.1750 | 2.1% |
| NCP trained, validation | mainrun_artifacts/.../trained_newsclippings_val_v1 | 7,024 | 0.0004 | 100% | 0.0% | 0.0021 | 100% |
| NCP baseline, validation | mainrun_artifacts/.../baseline_newsclippings_val_v1 | 7,024 | 0.5001 | 0.9% | 86.4% | 0.1979 | 0.8% |
| NCP Stage A P0 (probe) | v2_probe/preds_stageA_300.jsonl | 300 | 0.0018 | 100% | 0.0% | 0.0064 | 90.7% |
| NCP Stage B P0 (probe) | v2_probe/preds_stageB_300.jsonl | 300 | 0.0032 | 96.0% | 0.0% | 0.0472 at 0.5456 | 0.0% |
| NCP scale probe P0 | v2_probe/uplift/preds_scale_probe_300.jsonl | 300 | 0.0006 | 100% | 0.0% | 0.0005 | 100% |
| NCP Arm W P0 | v2_probe/preds_wiki_300.jsonl | 300 | 0.6534 | 1.0% | 92.0% | 0.2968 at 0.5849 | 0.7% |
| VERITE BASE (held-out) | v2_probe/verite_out/preds_base.jsonl | 200 | 0.7214 | 1.0% | 86.0% | 0.3639 | 2.0% |
| VERITE TRANSFER (held-out) | v2_probe/verite_out/preds_transfer.jsonl | 200 | 0.9998 | 0.5% | 97.0% | 0.4999 | 0.0% |
| VERITE EVIDENCE (held-out) | v2_probe/verite_out/preds_evidence.jsonl | 200 | 0.6045 | 0.5% | 81.0% | 0.3601 | 1.5% |
| VERITE ADAPTED (held-out) | v2_probe/verite_out/preds_adapted.jsonl | 200 | 0.0437 | 15.5% | 19.0% | 0.3586 | 2.5% |

The board's scale-probe finding (all 300 margins under 0.002) is one
cell of a wider pattern. Every NewsCLIPpings checkpoint the study
trained, at 2,001 items and at 10,040 items, in both stages, puts
essentially all of its choice mass within 0.01 of a tie, on the full
7,024-row validation read as well as on the probe. The MMF winner
puts 89 to 93 percent of its mass at margin 0.20 or more. But margin
mass alone does not separate the win from the losses: VERITE
TRANSFER (median margin 0.9998) and Arm W (0.6534) carry MMF-sized
margins and fail, and the NewsCLIPpings zero-shot baseline (0.5001)
carries them too. Margin mass is present in three failing reads and
absent in the NCP trained reads. It is a symptom on one dataset, not
the distinguishing property.

## 2. Decided fraction and abstention structure

| Read | Rule | Decided fraction | Headline | Including uncertain |
| --- | --- | ---: | ---: | ---: |
| MMF winner, test | argmax, no arbitration in the v1 read | 1.0000 | 0.6130 acc | same |
| NCP Stage A P0 | THR_A 0.5 / 0.5 | 0.8533 | 0.4300 | 0.5133 |
| NCP Stage A P1A | THR_A | 0.8133 | 0.4500 | 0.5300 |
| NCP Stage B P0 | fitted 0.5456 | 0.4833 | 0.2533 | 0.5167 |
| NCP Stage B P1A | fitted 0.52 | 0.9800 | 0.5000 | 0.5133 |
| NCP scale probe P0 | THR_A | 0.0867 | 0.0467 | 0.5000 |
| NCP Arm W P0 | fitted 0.5849 | 0.9467 | 0.4933 | 0.5233 |
| NCP Arm W P1A | fitted 0.2981 | 0.7900 | 0.4433 | 0.5567 |
| VERITE four arms | argmax | 1.0000 | 0.285 to 0.330 acc | same |

The fitted-arm rows are the as-recorded (raw application) reads;
the tempered rescoring in `TEMPERED_RESCORING_2026-11-29.md` restates
them under the specified rule and does not change any verdict in
this file, because the verdicts here rest on the choice
probabilities, which tempering does not reorder within a form.
Decided fraction also fails as a distinguisher: the VERITE arms
decide on everything and fail, and Stage B P1A decides on 98 percent
while scoring 0 decided-correct on all 148 gold-falsified items.

## 3. Calibration state, per dataset

| Read | Binary ECE | Top-label ECE |
| --- | ---: | ---: |
| MMF winner, validation | 0.3351 | 0.1060 |
| MMF winner, test | 0.3437 | 0.2223 |
| NCP trained, validation | 0.0021 | 0.0101 |
| NCP Stage A P0 | 0.0131 | 0.0123 |
| NCP scale probe P0 | 0.0061 | 0.0003 |
| NCP Arm W P0 | 0.3444 | 0.2836 |
| VERITE BASE | 0.2874 | 0.5081 |
| VERITE TRANSFER | 0.4845 | 0.6304 |
| VERITE ADAPTED | 0.1691 | 0.1304 |

Read this table with care. The near-zero ECEs on the NCP trained
reads are the ECE of a near-constant predictor on a balanced set: a
model that answers 0.5 on everything is trivially close to the base
rate in every bin. ECE cannot tell "calibrated" from "silent" here.
The fitted-temperature stories point the same way. On MMFakeBench,
the CAL-1 choice temperature of 8.4214, fitted on the 105-item
calibration split drawn from the training distribution, worsened
held-out ECE from 0.1056 to 0.3955; the split-half repair at
T = 1.65 improved the other half from 0.0994 to 0.021; both packs
ship at T = 1.0 (LAYA_FINAL_RECORD section 2.3). So held-out-
surviving fitted calibration is something the MMF win does NOT have
either; that candidate is dead on the winner's own record. On
NewsCLIPpings the pack temperature of 3.857 was near-neutral
held-out (ECE 0.0127 fitted against 0.0120 raw) and also ships at
T = 1.0. The sharpest calibration fact in the study is in the Stage
B fit itself: the fitted screen temperatures landed at the search
floor (0.0328 and 0.0300) because the tuned screen's NLL on the
calibration items was 0.6929 at T = 1, against ln 2 = 0.6931 for a
coin flip (stageb_calib_fit.json, LAYA_FINAL_RECORD section 3.6).
A temperature can only sharpen or flatten an ordering that exists.
The fit reported, in its own numbers, that there was no ordering to
rescue.

## 4. Training provenance, side by side

| Read | Base | In-domain items | Records | Steps | Kind |
| --- | --- | ---: | ---: | ---: | --- |
| MMF winner | base model | 490 MMF items | 980 | 735 | in-domain training |
| NCP v1 arm (Stage A checkpoint) | base model | 2,001 NCP items | 4,002 | 245 | in-domain training |
| NCP scale probe | base model | 10,040 NCP items | 20,080 | 4,900 | in-domain training |
| NCP Stage B | NCP winner checkpoint | 500 NCP items, evidence in training | 1,000 | 245 | in-domain, second stage |
| NCP Arm W | base model, Stage B recipe | 500 NCP items, Wikipedia evidence | 1,000 | 245 | in-domain, second stage |
| VERITE TRANSFER | MMF winner | 0 VERITE items | 0 | 0 | transfer |
| VERITE ADAPTED | base model | 701 VERITE items | 1,402 | 245 | in-domain training |
| VERITE BASE / EVIDENCE | base / ADAPTED | 0 / as ADAPTED | 0 | 0 | zero-shot / context only |

All trained reads use the same recipe family: full fine-tuning,
soft_ce, vision tower frozen, seed 0 (LAYA_FINAL_RECORD sections
2.1, 3.6, 3.8, 5.4). Two provenance facts matter for the verdicts.
First, the MMF winner trained on the SMALLEST in-domain set in the
study: 490 items, against 2,001 and 10,040 for NewsCLIPpings and
701 for VERITE ADAPTED. Second, the VERITE ADAPTED full-set read of
0.4725 is inflated by construction: 801 of its 1,001 rows are its
own train and tune side; its clean read is the held-out 0.330
(section 5.4 of the record). The margin table shows what the
contamination buys: full-set ADAPTED margins and accuracy sit above
the held-out read on every line, and neither is used as evidence
here beyond naming the gap.

## 5. Error structure: where the losses concentrate

Decided-correct counts per gold class, from the same files.

MMF winner, test (n = 9,999): original 1,850 of 3,000 (0.617),
textual distortion 2,502 of 2,999 (0.834), visual distortion 512 of
1,000 (0.512), mismatch 1,265 of 3,000 (0.422). No class under 0.42.
The losses spread across all four classes; the weakest class still
carries over two-fifths of its items.

NCP trained, validation (n = 7,024): falsified 3,009 of 3,512
(0.857), pristine 576 of 3,512 (0.164). The loss is one-sided: 2,936
of the 3,512 pristine items are called falsified. On the probe the
same shape sharpens under arbitration. Stage A P0 decides 129
gold-falsified items and gets all 129 right; it decides 127
gold-pristine items and gets 0 right. Stage B P1A decides 144
gold-falsified items and gets 0 right, the mirror collapse. The
scale probe decides 26 items in total. Arm W P0, the one NCP read
with large margins, decides 140 gold-falsified items and gets 135
right, and decides 144 gold-pristine items and gets 13 right: the
large margins sit on a one-class answer.

VERITE held-out (n = 200): BASE gets miscaptioned 0 of 65.
TRANSFER gets out-of-context 8 of 70 while getting true 43 of 65:
it reads VERITE through the MMF winner's habits. ADAPTED is the
most balanced read in the study on this dataset (true 23 of 65,
miscaptioned 25 of 65, out-of-context 18 of 70) and still lands at
0.330 accuracy, under the 0.350 majority-class rate of the split.

## 6. The ranking table

Macro one-vs-rest AUC of the stored choice probabilities, and the
binary screen AUC, computed from the same prediction files.

| Read | Macro OvR AUC | Screen AUC |
| --- | ---: | ---: |
| MMF winner, validation | 0.9303 | 0.6932 |
| MMF winner, test | 0.8372 | 0.6501 |
| MMF baseline, validation | 0.5755 | 0.4380 |
| NCP baseline, validation | 0.5437 | 0.5488 |
| NCP trained, validation | 0.5243 | 0.5287 |
| NCP Stage A P0 | 0.5160 | 0.5911 |
| NCP Stage B P0 | 0.5338 | 0.5917 |
| NCP scale probe P0 | 0.5164 | 0.4660 |
| NCP Arm W P0 | 0.5250 | 0.5190 |
| VERITE BASE | 0.4723 | 0.4456 |
| VERITE TRANSFER | 0.4818 | 0.4525 |
| VERITE EVIDENCE | 0.5114 | 0.4736 |
| VERITE ADAPTED | 0.4762 | 0.4791 |

Per-class detail behind the VERITE rows: the out-of-context
probability ordering is under chance in every VERITE arm (0.4351
BASE, 0.3920 TRANSFER, 0.4692 EVIDENCE, 0.3810 ADAPTED), and the
true ordering is under chance in three of four. The MMF winner's
weakest class on test, mismatch at 0.7400, sits above every
per-class value recorded on the other two datasets except none;
the strongest non-MMF per-class value anywhere in the table's
inputs is 0.5932 (TRANSFER, miscaptioned).

## 7. Verdicts

### (a) What distinguishes the MMF win

Candidate 1: in-domain training volume. REFUTED. Observation: the
winner used 490 in-domain items. Computation: NewsCLIPpings trained
in-domain at 2,001 items (macro OvR AUC 0.5243 on 7,024 validation
rows) and at 10,040 items (0.5164 on the probe), and VERITE ADAPTED
trained in-domain at 701 items (0.4762). Mechanism: if volume were
the property, the ranking would rise with it; it falls or stays at
chance across a twenty-fold increase. Consequence: data size is
closed as an explanation, in both directions; the scale probe's
registered verdict (the null hardens at scale) is the same fact
read from the headline side.

Candidate 2: margin mass away from the boundary. REFUTED as the
distinguisher. Observation: the winner's median test margin is
0.8230. Computation: VERITE TRANSFER's median margin is 0.9998 with
macro OvR AUC 0.4818; Arm W's is 0.6534 with AUC 0.5250; the NCP
baseline's is 0.5001 with AUC 0.5437. Mechanism: a margin measures
how far the top two scores sit apart, not whether the top score is
the gold class; a model can be decisively wrong, and three stored
reads are. Consequence: margin mass is a property of the NCP
trained checkpoints' failure shape (section 8), not the property
whose presence explains the win.

Candidate 3: decided fraction. REFUTED. The VERITE arms decide on
100 percent of items at accuracies of 0.285 to 0.330, and Stage B
P1A decides on 98 percent with falsified decided-correct at 0 of
148. Commitment without ranking is the Stage B disease, not the
MMF cure.

Candidate 4: calibration that survives held-out. REFUTED on the
winner's own record. The CAL-1 fit worsened held-out ECE on
MMFakeBench (0.1056 to 0.3955); the win ships at T = 1.0 exactly
because its fitted calibration did not transfer. Whatever the win
rests on, it survives with raw, imperfectly calibrated scores
(top-label ECE 0.2223 on test).

Candidate 5: label-aligned ranking in the choice scores. SURVIVES
every read. Observation: the winner's macro OvR AUC is 0.9303 on
validation and 0.8372 on test, with its weakest test class at
0.7400. Computation: no read on NewsCLIPpings or VERITE, trained,
transferred, evidence-armed, or scaled, leaves the range 0.4723 to
0.5437; the winner's own zero-shot baseline sits at 0.5755, so the
recipe created the ranking on MMFakeBench (a rise of about 0.26 on
the validation read) and created none on the other two.
Mechanism: MMFakeBench falsity is carried in how items are made,
so the pair itself contains a learnable ordering signal, and
soft_ce fine-tuning on 490 items extracts it; NewsCLIPpings and
VERITE falsity is a per-item factual relation between this caption
and this image, which the pair alone does not determine, so the
same training has no ordering to extract and the scores stay at
the prior or aim at the source task. Consequence: every downstream
quantity the study fought over, abstention, gate firing, fitted
thresholds, temperatures, is a decision-layer operation on top of
this ranking; where the ranking is absent, the decision layer can
only redistribute the absence, which is the one-sentence summary
of sections 3.5, 3.6, and 5.4 of the final record.

### (b) The absence, per dataset

NewsCLIPpings: absence by collapse. The trained checkpoints'
scores barely vary by item: median choice margin 0.0004 across all
7,024 validation rows, the screen within 0.01 of its threshold on
100 percent of rows, macro OvR AUC 0.5243 trained and 0.5164 at ten
times the data. The measurement that proves the absence is the AUC
table in section 6 together with the Stage B calibration fit
landing at its floor on an NLL of 0.6929 against the coin-flip
0.6931: two independent instruments, ranking and likelihood, both
read chance. The evidence arms do not repair it (Stage A screen AUC
0.5911 pair-only, 0.5819 with evidence, from noul_report.json via
the final record section 3.9), and the fact-check route was never
in the evidence at all (0 of 512 passages, per the day's evidence
census).

VERITE: absence by misdirection. The scores vary as much as scores
can (TRANSFER median margin 0.9998, top-label ECE 0.6304) but the
ordering is at or under chance for the VERITE label: macro OvR AUC
0.4723 to 0.5114 across the four arms, with the out-of-context
ordering under chance in all four. The measurement that proves the
absence is again section 6, read beside section 5: TRANSFER gets
true 43 of 65 and out-of-context 8 of 70, the fingerprint of an
ordering imported from the MMF task. In-domain adaptation re-aims
the argmax (most balanced per-class profile on the dataset) without
creating the ordering: ADAPTED macro OvR AUC is 0.4762, under
chance, on the same held-out 200 where its macro-F1 leads. Its
full-set 0.4725 cannot testify either way, since 801 of its 1,001
rows are its own training side.

### (c) THE MISSING NATURE

One property, stated as a measurable quantity: **label-aligned
ranking in the choice scores, measured as the macro one-vs-rest
AUC of the stored choice probabilities on a held-out read.** The
system has it on MMFakeBench (0.9303 validation, 0.8372 test) and
lacks it on NewsCLIPpings (0.5160 to 0.5437 in every read, at every
scale) and on VERITE (0.4723 to 0.5114 in every arm). The line the
SARD paper could register sits in the empty stretch between the
two clusters: **macro OvR AUC at or above 0.70 on a held-out read
counts as ranking present; under 0.70, absent.** The stretch is
wide (0.5437 to 0.8372, about 0.29) against the session-to-session
re-judging movement the study has measured on near-tie items, and
the line is a registration, not a fit: no read in the study falls
between 0.55 and 0.83, so the line's exact placement inside the
stretch changes no existing verdict.

The cheapest registered test that would create or falsify it is
the math review board's permutation-averaging test
(DEEP_MATH_REVIEW_BOARD_2026-11-29.md, Change 3), run on the
frozen 300 NewsCLIPpings probe with the Stage A checkpoint, whose
single-pass baseline this autopsy fixes at macro OvR AUC 0.5160:
re-judge the probe at k = 4 option-order permutations, average the
probabilities, and recompute the AUC from the averaged scores,
with the loop test's second pass (registered, running in the pod
chain at the time of writing) read the same way when it lands. If
averaging lifts the AUC toward the 0.70 line, the ranking was
present and masked by order noise, and the absence verdict is
falsified in the useful direction: a judging-side repair exists.
If the AUC stays at chance under averaging and under the second
pass, the absence is in the weights, and the registered
consequence follows: no threshold, temperature, gate, or
arbitration repair can create a ranking, and the only route left
is a training signal that ranks, per-item evidence inside the loss
rather than in the context. Cost of the test: four judging passes
over 300 stored items, no training, no new data, no new spend.

## 8. Artifact map for this file

- Script: `math_audits/why_mmf_won_compute.py`; raw output:
  `math_audits/why_mmf_won_out.json`.
- Prediction files: as named in the tables, under
  `mainrun_artifacts/data/processed/midterm/` and `v2_probe/`
  (including `v2_probe/uplift/`).
- Registered reads and provenance: `LAYA_FINAL_RECORD.md` sections
  2.1 to 2.3, 3.5, 3.6, 3.8, 3.9, 5.4.
- Fitted values: `v2_probe/stageb_calib_fit.json`,
  `v2_probe/wiki_calib_fit.json`.
- Verdict rule: `v2_probe/audit_scorer.py`.
- Companion reads: `math_audits/TEMPERED_RESCORING_2026-11-29.md`,
  `math_audits/DEEP_MATH_REVIEW_BOARD_2026-11-29.md`.

## Errata, 2026-11-29 (swarm finding 1c7c7d6c)

The MMFakeBench winner validation macro one-vs-rest AUC recorded in
this file, 0.9303, recomputes from the stored probabilities as
exactly 16279/17500 = 0.93022857, which rounds to 0.9302. The
recompute was confirmed by two exact methods (the rank method with
average ranks for ties, in `math_audits/auc_recompute.py`, and an
exact rational count). The recorded 0.9303 therefore differs from
the value the stored files support by one unit in the fourth
decimal. The other three autopsy values recompute exactly: Stage A
P0 0.5160, scale probe P0 0.5164, MMFakeBench winner test 0.8372.

Candidate provenance, stated as candidate only: averaging the four
per-class AUCs after rounding each to 4 decimals gives 0.93025,
which rounds half-up to 0.9303. Whether the original pass rounded
per-class values first, or read unrounded scores in a pass that
cannot be replayed from this VM, cannot be distinguished from the
files on hand. No verdict in this file moves: the 0.70 line, the
empty stretch between the two observed clusters, and every
comparison the autopsy rests on are unchanged by a difference of
0.0001. Under the standing study convention the recorded 0.9303
stands in the body above; this errata carries the correction, and
0.9302 is the value to claim from the stored files.
