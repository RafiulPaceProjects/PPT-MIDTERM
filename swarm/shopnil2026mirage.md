# Extraction — MIRAGE: Agentic Framework for Multimodal Misinformation Detection with Web-Grounded Reasoning (protocol v1.1, §4.2)

1. **Study ID:** Shopnil2026mirage
2. **Report ID and linked reports:** arXiv:2510.17590v1 (HTML read 2026-11-29, abstract, introduction, related work and methodology opening read). Single report known. A companion graph-based paper by overlapping authors exists and is a separate study, not linked here.
3. **Authors:** Mir Nafis Sharear Shopnil, Sharad Duwal, Abhishek Tyagi, Adiba Mahbub Proma (Fatima Fellowship; University of Rochester).
4. **Year:** 2026 (arXiv v1, Oct 2025 posting series 2510).
5. **Title:** MIRAGE: Agentic Framework for Multimodal Misinformation Detection with Web-Grounded Reasoning.
6. **Venue and publication type:** arXiv preprint, v1.
7. **DOI or arXiv ID and link:** arXiv:2510.17590; https://arxiv.org/html/2510.17590v1
8. **Extractor and date:** swarm chair, 2026-11-29 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract, introduction, related work and methodology opening read; results tables not read line by line.
11. **Eligibility confirmation:** Meets I1 (original system with its own evaluation), I2 (RQ2 benchmark standing on MMFakeBench, RQ5 retrieval), I3 as background only (its MMFakeBench protocol cannot be lined up with LAYA's, see field 36), I4 (arXiv), I5 (English), I6 (full text retrieved).
12. **Paper role:** Background. Basis: it reports MMFakeBench numbers, but under a binary framing on 1,000 validation and 5,000 test samples, which does not match LAYA's official four-class protocol on 9,999 usable test items. No number from this paper may sit beside a LAYA number.
13. **Research question or stated aim:** Whether decomposed agentic reasoning with web retrieval can match supervised detector performance on multimodal misinformation without domain-specific training.
14. **Method and design:** Inference-time, model-pluggable framework with four sequential modules: visual veracity assessment, cross-modal consistency (three-level alignment), retrieval-augmented factual checking via iterative question generation over web search, and a final judgment module integrating module signals under structured decision rules. Outputs structured JSON with label, confidence, rationale, and citation links.
15. **System or model described:** MIRAGE with GPT-4o-mini as the reasoning engine for the headline result; framework accepts any instruction-following vision-language model.
16. **Dataset(s) used:** MMFakeBench validation (1,000 samples) and test (5,000 samples), as reported.
17. **Dataset construction and labelling:** Benchmark used as released; the binary framing and sample counts are the authors' evaluation choice, not the benchmark's official four-class protocol as used by LAYA.
18. **Evaluation split:** Validation 1,000 and test 5,000, as reported in the abstract. Split construction detail not read in this pass.
19. **Metrics and metric definitions:** F1 (binary framing, as reported), accuracy, false positive rate on authentic content.
20. **Threshold, abstention and decision rule:** Structured decision rules in the judge require factual accuracy, reasonable alignment, and genuine imagery for a Not Misinformation verdict. No abstention rule reported in the text read.
21. **Headline results (as reported):** Validation F1 81.65 percent and accuracy 75.1 percent, against the strongest zero-shot baseline (GPT-4V with MMD-Agent) at 74.0 percent F1; false positive rate 34.3 percent against 97.3 percent for a judge-only baseline. Test F1 81.44 percent and accuracy 75.08 percent on 5,000 samples. Ablations: visual verification contributes 5.18 F1 points, retrieval-augmented reasoning 2.97 points. Error analysis over 249 misclassifications.
22. **Source of each headline result:** Abstract and introduction, as read.
23. **Calibration results and method:** The judge is described as calibrated and module confidences feed its aggregation logic; no ECE, Brier, or calibration curve is reported in the text read. The calibration claim is therefore unsupported by a reported calibration evaluation in what was read.
24. **Abstention and selective prediction results:** None reported in the text read.
25. **Evidence retrieval: method and results:** Iterative question generation with DuckDuckGo web search, three sequential reasoning chains, citation-linked synthesis; ablation value 2.97 F1 points as reported.
26. **Key points relevant to LAYA:** (Shown, in its own protocol) A decomposed zero-shot agent with retrieval can post a high binary F1 on MMFakeBench samples. (Inference, labelled) For RQ2, this is a comparability warning, not a rival standing: binary F1 on 1,000 or 5,000 samples and LAYA's four-class macro-F1 of 0.6020 on the official 9,999-item test are different tasks, and placing them in one table would mislead. For RQ5, its retrieval ablation is narrative context only.
27. **Key points non-relevant but notable:** Named failure modes: high-fidelity AI images passing visual checks, niche topics with thin web coverage producing low-confidence answers, generic stock photos in legitimate journalism flagged as weakly aligned.
28. **Authors' stated conclusions:** Decomposed agentic reasoning with web retrieval can match supervised detector performance without domain-specific training (Abstract).
29. **Limitations stated by the authors:** Failure modes in field 27, from the authors' error analysis.
30. **Limitations identified by the extractor:** Binary framing and non-official sample sizes make its MMFakeBench numbers non-comparable with LAYA's; the calibration claim has no reported calibration metric in the text read; the paper scores the MMFakeBench test set, which LAYA holds closed after exactly one scoring, so its test use must never be read as a precedent for LAYA. Results tables not read line by line in this pass.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Some concerns: evaluation sample construction not read. (b) Missing data — Not assessable from the text read. (c) Measurement — Some concerns: binary F1 presented under the benchmark name without the official four-class protocol. (d) Leakage — Not assessable from the text read. (e) Deviations — Not assessable from the text read.
34. **Overall quality judgement:** Some concerns. Usable as Background and as a comparability warning only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** Dataset name matches (MMFakeBench) but split size, task framing (binary versus four-class), and metric (binary F1 versus macro-F1) all differ from LAYA's registered protocol. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** None in the text read. Board pass (chair, 2026-11-29): proponent case (decomposed design, ablations, error analysis over 249 cases) against the skeptic case (non-official protocol under the benchmark name, unsupported calibration wording, test-set scoring against LAYA's closed-test rule). Outcome: Background only, partial extraction declared, comparability warning recorded. No scoped rule beyond the warning.
