# LAYA study, aggregated results, 2026-11-29

One page of the whole study for the capstone final. Every number
below traces to LAYA_FINAL_RECORD.md, FINAL_REVIEW_2026-11-23.md,
or FINAL_HYPOTHESIS_2026-11-26.md. Plain words, nothing softened.

## 1. The study in 5 lines

LAYA (LAYA-Vision) is a 201M-parameter vision-language model that
answers typed questions about an image and caption pair and returns
probabilities, not just a label. The study fine-tuned it under one
frozen, pre-registered protocol on three benchmarks: MMFakeBench,
NewsCLIPpings, and VERITE. A second part tested whether retrieved
external evidence at inference time (EvidenceGate) helps, and a
screen of frozen question wordings. The headline finding: the
fine-tuning gain is real on one benchmark and null on the other
two, so adaptation gains are dataset-conditional. A second finding
is methodological: a headline gain can be an abstention collapse
in disguise, and the study caught one in its own results.

## 2. Paper status

- Title: "Testing Input Evidence and System One Decisions in
  Misinformation Classification" (subtitle: "Pre-registered
  Fine-Tuning of a Typed-Decision Vision-Language Model across
  Three Benchmarks").
- Version v0.5.0, FINAL, 36 pages, verify pass with 0 warnings.
- Authors: Ananya Saravani Ganni, Harika Etikela, Rafiul Haider,
  Krishna Bathula (Pace University, Analytics Capstone, Fall 2026).
- Final review of the whole case (2026-11-23): rating 7.2 out of
  10, verdict YES WITH EXCEPTIONS (Soundness 8, Novelty 7,
  Results 5, Honesty 9, Clarity 7.5, Significance 6.5). SARD read:
  strong accept.
- SARD: Seidenberg Annual Research Day, December 11, 2026,
  abstract accepted, poster prepared.

## 3. Headline numbers

| Number | Dataset and split | What it means |
| --- | --- | --- |
| Macro-F1 0.6020 | MMFakeBench, official test, 9,999 items | The fine-tuned winner (full arm, soft_ce, 735 steps), scored on the test split exactly once. The test split is CLOSED. |
| Accuracy 0.6130 | MMFakeBench, official test | Same single test read, accuracy beside the macro-F1. |
| Baseline macro-F1 0.2037 | MMFakeBench, official test | The zero-shot model on the same items. The gain is +0.3983, paired resampling interval [0.3853, 0.4108]. |
| Tune macro-F1 0.7389, validation accuracy 0.7690 | MMFakeBench, tune and validation | How the winner was picked, before the one test read. |
| Leakage ceiling 0.9150 | MMFakeBench, tune split | A rule using only source metadata fields scores 0.9150 macro-F1. This is why metadata is banned as a model input. |
| Trained accuracy 0.5104 vs baseline 0.5141 | NewsCLIPpings, validation, 7,024 rows | The trained arm lands below its own baseline. Training did not help here. |
| Transfer accuracy 0.3506 vs baseline 0.3467 | VERITE, v1 full local set, 1,001 rows | The MMFakeBench winner moved to VERITE is flat against the zero-shot baseline. |
| BASE 0.285, TRANSFER 0.320, EVIDENCE 0.325, ADAPTED 0.330 | VERITE, held-out 200 | The registered four-arm track on clean held-out items. ADAPTED is best and still misses the registered success bar. |
| ADAPTED full-set accuracy 0.4725 | VERITE, full set, 1,001 rows | INFLATED BY CONSTRUCTION: 801 of the 1,001 rows are its own train and tune side. The clean read stays the held-out 0.330. Never quote 0.4725 without this note. |
| Corrected evidence delta +0.0500, interval [-0.0533, +0.1533] | NewsCLIPpings probe, cross-stage P1A | After the scorer audit fixed the V2 tables, the evidence gain is small and its interval crosses zero. The earlier large gain was a scorer artifact plus an abstention collapse. |
| Scale probe headline 0.0467 vs Stage A P0 0.4300 | NewsCLIPpings probe, Amendment 15, 10,040 train items | At about five times the v1 scale the pair-only headline collapses; paired delta -0.3833, interval [-0.4433, -0.3267], 274 of 300 items uncertain. The NewsCLIPpings null is not a data-size artifact. |
| Fitted temperature T = 8.4214 | MMFakeBench calibration (CAL-1) | A temperature fitted on the calibration split fixes calibration on that split (ECE 0.2664 to 0.0865). |
| Held-out ECE 0.1056 raw vs 0.3955 fitted | MMFakeBench, held-out validation | The same fitted temperature makes held-out calibration much worse. A fit from the training distribution does not transfer. |
| Split-half repair: ECE 0.0994 to 0.021 at T = 1.65 | MMFakeBench, held-out validation | A temperature fitted on one half of the held-out data repairs the other half. A same-distribution fit transfers; a training-distribution fit does not. |

## 4. Hypotheses H1 to H5

- H1 (MMFakeBench fine-tuning gain): MET. Test macro-F1 0.6020
  against the 0.2037 baseline, scored once.
- H2 (NewsCLIPpings trained arm beats baseline): NOT MET. Trained
  validation accuracy 0.5104 against baseline 0.5141.
- H3 (transfer to VERITE): NOT MET. Transfer accuracy 0.3506
  against baseline 0.3467, flat and below the registered band.
- H4 (minimum tune recall): MET. Minimum tune recall 0.6129
  against the 0.25 bar.
- H5 (calibration): MET WITH QUALIFICATION (CAL-1). The registered
  calibration claim holds, but the fitted temperature harms
  held-out calibration (ECE 0.1056 to 0.3955); the split-half
  repair (0.021) is the usable form.

## 5. What is still open

- Run 1, the loop test (hypothesis H-H, one registered second
  pass): designed, board-passed, bundle ready, NOT YET RUN. It
  waits on a working GPU route (Colab free GPU refused three
  times; the NRP JupyterHub route is part-open).
- Sufficiency trigger race (Run 2): gated on one registration
  decision, whether the tune carve is 204 items as built or the
  200 the design states.
- W1 retrain (Run 3): gated on one confirmation, the reading of
  the base-model provenance line in its design.
- Full-split NewsCLIPpings run (Amendment 17): registered and
  prepared, UNRUN. 70,635 train items, priced at about $28
  expected (range $20 to $40) on RunPod, or runnable as a Job on
  the NRP hub once namespace access exists.
- Similarity audit: blocked offline. The CLIP encoder download is
  incomplete and the NewsCLIPpings probe images were never stored
  locally. It needs one approved network window.
- Loss-masking audit: blocked on the W1 checkpoint, which exists
  nowhere. It can only run after the W1 retrain.
- Fact-check inclusion in probe evidence: UNTESTED, not answered.
  The probe evidence contains zero fact-check passages in all 193
  non-empty sets.

## 6. Money

- Funded in total: $19.83.
- Spent: $16.6216.
- RunPod balance left: $3.2084 (live read at the final review;
  unchanged since).
- DeepSeek balance: $5.68. The paid Gemini key sits at -$2 and was
  never used. The hourly swarm has spent $0 against its $3 cap.

## 7. The final hypothesis for paper two (exact wording)

"For the named published systems on MMFakeBench, NewsCLIPpings,
and VERITE whose per-item outputs can be obtained inside one
registered acquisition window, abstention is doing unreported
work. A system survives three-leg restatement only if all of its
recoverable legs pass: (1) its decided fraction sits within 2
points of its comparator's on the same split; (2) its
lost-correct count against its own no-abstention read is under
1 percent of items; (3) where it states a target risk, its
delivered selective risk meets that target inside its paired
resampling interval. The hypothesis predicts that at least one
obtainable system fails at least one recoverable leg, and that
recoverability itself is partial: leg 1 recoverable for under
100 percent of the frozen named-system list, and leg 2 for under
50 percent, because almost no rival releases a no-abstention
read. Legs that cannot be computed from released outputs are
marked not recoverable and count toward the recoverability rate
only. Published outputs are restated as released; no rival
operating point is refit."

Verdict on the hypothesis itself: SURVIVES REVISED. It is the
standing lead (H-A) for paper two. It dies two ways: K1, every
obtainable external system passes every recoverable leg (tested
and false), or K2, fewer than three external systems across
fewer than two benchmarks are obtainable when the acquisition
window closes (untestable; the lead then passes to the N1
provenance restatement).
