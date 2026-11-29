# Extraction — Beyond Calibration: Do a Typed-Decision Model's Probabilities Obey the Probability Axioms? (protocol v1.1, §4.2)

1. **Study ID:** Li2026coherence
2. **Report ID and linked reports:** arXiv:2609.33209 (PDF read 2026-11-29, abstract and sections 1 to 3 read in full). Single report known.
3. **Authors:** Keyi Li, Yihao He, Quanyi Li (Software College, Northeastern University, Shenyang).
4. **Year:** 2026 (preprint dated 29 Sep 2026).
5. **Title:** Beyond Calibration: Do a Typed-Decision Model's Probabilities Obey the Probability Axioms?
6. **Venue and publication type:** arXiv preprint.
7. **DOI or arXiv ID and link:** arXiv:2609.33209; https://arxiv.org/pdf/2609.33209
8. **Extractor and date:** swarm chair, 2026-11-29 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract, introduction, background and battery design read in full; results sections read via the abstract and section 1 claim summaries, not line by line.
11. **Eligibility confirmation:** Meets I1 (original audit with its own results), I2 (RQ1 typed decisions, RQ4 calibration), I3 as background (no LAYA benchmark), I4 (arXiv, 2026), I5 (English), I6 (full text retrieved).
12. **Paper role:** Background. Basis: typed-decision coherence on ChaosNLI and PubMedQA items; no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** Whether the probabilities a typed-decision model gives to logically related questions about the same item fit together item by item (coherence), a property accuracy and calibration do not require.
14. **Method and design:** Label-free coherence battery. For each of 160 items with three mutually exclusive, exhaustive labels, ten questions are asked: single-label, negated, disjunctive-complement, and one choice question. Identities checked: negation complement, partition additivity, disjunctive complement, disjunction additivity, description invariance, monotonicity. Violations are measured against a repeat-noise floor, with controls for confidence, readout, and double negation.
15. **System or model described:** TypeSafe Jev (typed-decision, API) compared with Qwen3.8-27B official BF16 weights under two readouts: first-token probability and verbalized probability.
16. **Dataset(s) used:** 160 items from ChaosNLI and PubMedQA, three labels each; 480 negation pairs.
17. **Dataset construction and labelling:** Established benchmarks used as supplied; the battery needs no gold labels.
18. **Evaluation split:** No train or test split in the LAYA sense; fixed item set, identical questions to both systems.
19. **Metrics and metric definitions:** Mean absolute violation of each probability identity; share of pairs deviating by more than 0.1; violation size relative to the repeat-noise floor.
20. **Threshold, abstention and decision rule:** None. No abstention is studied; the decision relevance is stated as motivation (thresholds and expected-cost rules act on these probabilities).
21. **Headline results (as reported):** Jev negation-complement violation 0.064 on average (95 percent interval 0.055 to 0.072), against 0.293 for the Qwen first-token readout and 0.122 verbalized. Jev is not coherent: violations about five times its repeat noise; its three single-label probabilities sum to 1.14 on average (mean single-label probability 0.380 where coherence requires one third); its yes/no and choice probabilities for the same label differ by 0.09. The Qwen first-token readout rejects both a statement and its negation in 196 of 480 pairs and does not improve where it is confident; Jev violations concentrate where its answer is uncertain.
22. **Source of each headline result:** Abstract and section 1 claim summaries, as read.
23. **Calibration results and method:** The paper's point is that calibration on one question form does not establish agreement across forms; no new calibration fit is proposed.
24. **Abstention and selective prediction results:** None reported.
25. **Evidence retrieval: method and results:** None. Not a retrieval paper.
26. **Key points relevant to LAYA:** (Shown, in its own setting) A typed-decision model can be better calibrated than an LLM readout and still violate the probability axioms item by item, with a systematic single-label over-endorsement. (Inference, labelled) For RQ1 and RQ4, LAYA's own typed heads admit the same label-free audit on frozen validation predictions: negation complement, partition additivity across the class set, and noul versus choice agreement cost no labels and no new scoring, and would catch form-dependent verdicts that accuracy and ECE cannot see. That is an audit rule to test on frozen validation predictions, never an imported result.
27. **Key points non-relevant but notable:** Support-theory patterns from human judgment (subadditivity over a partition) appear in Jev but not in the Qwen readout; neither system shows the unpacking effect.
28. **Authors' stated conclusions:** Coherence checks need no labels, expose biases visible only when question forms are compared, and should accompany accuracy and calibration in typed-decision evaluation (Abstract).
29. **Limitations stated by the authors:** The developer of Jev states such invariants are not guaranteed; community audits in the model's first week measured parts of this space in aggregate (section 2, as read).
30. **Limitations identified by the extractor:** Single preprint, two task domains far from image-text verification, one typed model and one LLM; results sections not read line by line in this pass.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Low concerns: identical questions, fixed item set. (b) Missing data — Not assessable from the text read. (c) Measurement — Low concerns: violations reported against a measured repeat-noise floor with confidence, readout, and double-negation controls. (d) Leakage — Low concerns: label-free checks. (e) Deviations — Not assessable from the text read.
34. **Overall quality judgement:** Low to some concerns. A clean label-free audit design; supports use as an RQ1/RQ4 audit prior only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** None in the text read. Board pass (chair, 2026-11-29): proponent case (label-free battery, noise floor, three controls, failure signatures separated by system) against the skeptic case (text-only domains, one typed model, preprint). Outcome: Background only, partial extraction declared. One scoped rule recorded: a coherence audit (negation complement, partition additivity, noul versus choice agreement) on frozen validation predictions is a candidate check for LAYA's typed heads, to be run as an audit, not quoted as a result from this paper.
