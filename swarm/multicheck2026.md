# Extraction — MultiCheck2026 (protocol v1.1, §4.2)

1. **Study ID:** MultiCheck2026
2. **Report ID and linked reports:** arXiv:2508.05097 (HTML version read in part, 2026-12-03; abstract and closing sections read). Single report known. The HTML carries placeholder publication fields (DOI 10.1145/XXXXXXX.XXXXXXX, conference and ISBN fields unfilled), so no venue is settled from the text read.
3. **Authors:** Aditya Kishore (IISER Bhopal) and Gaurav Kumar, with further authors not fully listed in the text read.
4. **Year:** 2026 per the report header (arXiv identifier 2508.05097 indicates an August 2025 posting; the discrepancy is recorded in field 37, not resolved).
5. **Title:** MultiCheck: Strengthening Web Trust with Unified Multimodal Fact Verification
6. **Venue and publication type:** Preprint (arXiv HTML). Venue fields in the report are placeholders, so venue is Not settled.
7. **DOI or arXiv ID and link:** arXiv:2508.05097; https://arxiv.org/html/2508.05097. The DOI printed in the report is a placeholder and is not a usable identifier.
8. **Extractor and date:** swarm chair, 2026-12-03 (single extraction, dual extraction fallback declared per protocol sections 3.3 and 4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract, introduction summary and conclusion read; tables, splits and method detail not read in full.
11. **Eligibility confirmation:** Meets I1 (original system with its own evaluation), I2 through RQ1/RQ5-adjacent multimodal verification (text, image and OCR evidence), I3 as background only (no LAYA benchmark), I4 as a preprint, I5 (English), I6 (full text retrievable).
12. **Paper role:** Background. Basis: it reports on Factify-2 and Mocheg, not on NewsCLIPpings, VERITE or MMFakeBench, so no number from it can sit beside a LAYA number.
13. **Research question or stated aim:** Can a lightweight, interpretable system verify multimodal web claims jointly from text, image and OCR evidence, robust to noisy OCR and missing modalities, at low compute cost?
14. **Method and design:** A discriminative fusion system, not a generative or retrieval pipeline. A relational fusion module uses element-wise difference and product operations for explicit cross-modal interaction, plus a contrastive alignment objective separating supporting from refuting evidence. Evaluated under noisy OCR and missing modality conditions.
15. **System or model described:** MultiCheck; inputs text, image and OCR-rendered content; output a veracity class (5-class on Factify-2, 3-class on Mocheg).
16. **Dataset(s) used:** Factify-2 (5-class) and Mocheg (3-class), as named in the abstract.
17. **Dataset construction and labelling:** Not reported in the text read.
18. **Evaluation split:** Not reported in the text read.
19. **Metrics and metric definitions:** Macro-F1 named in the conclusion for both benchmarks; definition as reported only.
20. **Threshold, abstention and decision rule:** No abstention in evaluation as read. No threshold stated.
21. **Headline results (as reported):** The conclusion reports gains over baselines of 47% in macro-F1 on Factify-2 and 33% in macro-F1 on Mocheg, with no absolute macro-F1 values in the text read. Absolute values: Not reported in the text read.
22. **Source of each headline result:** Abstract and conclusion, as read 2026-12-03.
23. **Calibration results and method:** None reported in the text read.
24. **Abstention and selective prediction results:** None reported.
25. **Evidence retrieval: method and results:** No external retrieval as read; the evidence is the item's own text, image and OCR content. Robustness under noisy OCR and missing modality is claimed in the abstract without numbers in the text read.
26. **Key points relevant to LAYA:** (Shown, in its own setting) Explicit difference-and-product cross-modal interaction plus a contrastive support/refute objective is a small, typed, discriminative design, closer in spirit to LAYA's small-model stance than to generative verifiers. (Inference, labelled as such) Its missing-modality and noisy-OCR robustness claims are the kind of claim LAYA's own evidence-coverage accounting could test, but this paper supplies no comparable protocol for doing so.
27. **Key points non-relevant but notable:** The report is a cautionary example of claim inflation in this literature: relative gains of 47% and 33% are headlined with no absolute values beside them in the abstract or conclusion, and the publication record itself is left as placeholder text.
28. **Authors' stated conclusions:** The authors conclude that MultiCheck surpasses its baselines by a large margin on both benchmarks and is suitable for low-resource, energy-aware deployment.
29. **Limitations stated by the authors:** Not stated in the text read.
30. **Limitations identified by the extractor:** Partial read; no absolute headline values in the text read; no split, calibration or abstention reporting in the text read; placeholder DOI, conference and ISBN fields mean the publication status cannot be verified from the report; the year in the header and the arXiv identifier disagree.
31. **Funding and conflicts of interest:** Not reported in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Some concerns: only relative gains are headlined. (b) Missing data — Cannot tell on a partial read. (c) Measurement — Some concerns: macro-F1 named but absolute values and splits not in the text read. (d) Leakage — Cannot tell. (e) Deviations — Cannot tell.
34. **Overall quality judgement:** Some concerns, on a partial read. Supports use as Background only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** Factify-2 and Mocheg are not LAYA benchmarks, and the only numbers read are relative gains with no absolute values, splits or decision rule. No number from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** Year discrepancy (header 2026, arXiv identifier 2508) and placeholder publication fields, both recorded and unresolved. Board pass (chair, 2026-12-03): proponent case (a small discriminative typed design with explicit cross-modal interaction is a real design note for RQ1, and its robustness claims name conditions LAYA also faces) against the skeptic case (inflated relative-only claims, placeholder publication record, no LAYA benchmark, no calibration or abstention reporting). Outcome: Background only, partial extraction declared. The skeptic point is recorded: this paper settles no LAYA claim and no comparator number, and its gains must never be quoted without the words relative and no absolute values reported.
