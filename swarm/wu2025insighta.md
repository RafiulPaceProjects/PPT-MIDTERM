# Extraction — Insight-A: Attribution-aware for Multimodal Misinformation Detection (protocol v1.1, §4.2)

1. **Study ID:** Wu2025insighta
2. **Report ID and linked reports:** arXiv:2511.21705v1 (submitted 17 Nov 2025). No linked reports found.
3. **Authors:** Junjie Wu, Yumeng Fu, Chen Gong, Guohong Fu.
4. **Year:** 2025.
5. **Title:** Insight-A: Attribution-aware for Multimodal Misinformation Detection
6. **Venue and publication type:** arXiv preprint.
7. **DOI or arXiv ID and link:** arXiv:2511.21705; https://arxiv.org/pdf/2511.21705
8. **Extractor and date:** swarm chair, 2026-12-05 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract, method, and results tables (Tables 1 to 9) read; full text not read line by line. Some Table 1 rows are garbled in the PDF text layer; the headline 34B row is corroborated by Tables 3, 6, and 7.
11. **Eligibility confirmation:** Meets I1 (original method with its own results), I2 (RQ1 typed decisions and RQ2 MMFakeBench benchmark standing), I3 as a comparator candidate (dataset, split, metric, and result all named), I4 (arXiv, 2025), I5 (English), I6 (full text retrieved; partial status declared).
12. **Paper role:** Comparator candidate, held at background until the board scoping in field 37 is applied. Basis: it reports MMFakeBench results, but on the paper's own validation (1,000) and test (10,000) splits with a 4-way multiclass decision rule, which is not LAYA's MMFakeBench protocol. Its test numbers are reported only; the LAYA MMFakeBench test set stays closed and is never re-scored.
13. **Research question or stated aim:** Whether attributing multimodal misinformation to its forgery source (textual, visual, or cross-modal distortion) before deciding improves zero-shot MLLM detection.
14. **Method and design:** Zero-shot prompting framework with three parts: automatic attribution-debiased prompting (ADP) to remove language bias from human prompts, cross-attribution prompting (CAP) that scores reasoning paths per generation pattern, and image captioning (IC) to supply visual detail. Compared against MMD-Agent and an Insight baseline on two LLaVA-1.6 backbones and GPT-4V.
15. **System or model described:** Insight-A, a prompting pipeline over a frozen MLLM; the decision is preceded by an explicit attribution label (real, TVD, VVD, or CCD).
16. **Dataset(s) used:** MMFakeBench only. 11,000 image-text pairs, mixed-source and multiple-type.
17. **Dataset construction and labelling:** As reported by the MMFakeBench paper (Liu et al., ICLR 2025); not re-extracted here.
18. **Evaluation split:** Validation 1,000 and test 10,000, a 1:10 split as stated by the authors.
19. **Metrics and metric definitions:** Macro-F1, precision, recall, and accuracy, for both multiclass (4-way) and binary evaluations, following the MMFakeBench protocol of the cited prior work.
20. **Threshold, abstention and decision rule:** No abstention and no threshold. Decision rule: 4-way classification (real, TVD, VVD, CCD), with the last three counted as fake in the binary read.
21. **Headline results (as reported):** With LLaVA-1.6 Vicuna-34B, Insight-A multiclass macro-F1 is 59.1 on validation and 58.6 on test, accuracy 57.0 and 56.1. With the 13B backbone, multiclass F1 is 42.1 on validation and 41.2 on test. With ground-truth attributions supplied, validation multiclass F1 rises to 68.6 (Table 7).
22. **Source of each headline result:** Table 1 (multiclass), corroborated by Table 3 (validation F1 by forgery source, 59.1 overall for the 34B model), Table 6 (ablation, 59.1 with CAP and IC), and Table 7 (attribution effect).
23. **Calibration results and method:** None reported.
24. **Abstention and selective prediction results:** None reported.
25. **Evidence retrieval: method and results:** No external retrieval. Image captioning supplies visual detail inside the prompt; no retrieval quality measure is reported separately.
26. **Key points relevant to LAYA:** (Shown, in its own setting) An explicit typed intermediate, the attribution label, carries measurable signal: predicted attributions lift validation F1 from 53.7 to 59.1, and ground-truth attributions lift it to 68.6, so the gap between predicted and true attribution bounds what better typing could buy. This bears directly on RQ1. (Inference, labelled) For LAYA, attribution typing is a candidate auxiliary typed output, testable on validation splits only.
27. **Key points non-relevant but notable:** Inference cost is about 50 seconds per item on the 34B model (Table 9), far above a small-model pipeline; the method's gains are bought with MLLM scale.
28. **Authors' stated conclusions:** Insight-A outperforms the compared methods on MMFakeBench in both multiclass and binary evaluation and sets a new state of the art in their comparison set.
29. **Limitations stated by the authors:** Not extracted; the sections read state no explicit limitation list.
30. **Limitations identified by the extractor:** Zero-shot MLLM prompting is a different decision rule and model class from LAYA's System One models; the test split use conflicts with LAYA's closed-test discipline if imported carelessly; no calibration or abstention reporting, so RQ3 and RQ4 get nothing from this paper.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Some concerns: one benchmark only. (b) Missing data — Not assessable. (c) Measurement — Some concerns: Table 1 text layer is garbled for some rows, though the headline row is corroborated three times inside the paper. (d) Leakage — Low concern on its own terms: zero-shot, no training on the benchmark. (e) Deviations — Not assessable.
34. **Overall quality judgement:** Some concerns, driven by the partial read and the single-benchmark scope. Usable as an RQ1 method prior and an RQ2 comparator candidate under the scoping in field 37.
35. **Comparability verdict:** Not directly comparable to any LAYA headline number yet.
36. **Comparability scoping note:** Split (paper validation/test vs LAYA protocol splits), decision rule (4-way multiclass macro-F1 vs LAYA reads), and model class all differ. No number from this paper may sit beside a LAYA number until those three are lined up field by field. Its test-set numbers are never a reason to re-score the closed LAYA MMFakeBench test set.
37. **Discrepancies and unresolved disagreements:** Board pass (chair, 2026-12-05): proponent case (a new MMFakeBench result with named split, metric, and a typed attribution intermediate that moves the score, directly on RQ1 and RQ2) against the skeptic case (different split and decision rule, MLLM scale, test-set numbers that must not pull LAYA into re-scoring, garbled table rows). Outcome: register as a comparator candidate held at background, extraction partial and declared. Nothing from this paper is recorded as a settled comparator.
