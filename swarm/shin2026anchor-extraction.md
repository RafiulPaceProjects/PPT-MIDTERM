# Extraction — Calibrating Answer Preferences with Evidence-Aware Rewards in Video Retrieval-Augmented Generation (protocol v1.1)

1. **Study ID:** Shin2026ANCHOR
2. **Report ID and linked reports:** arXiv:2612.03246v1 (abstract read in full on the arXiv abstract page, 2026-12-03; full text not read).
3. **Authors:** Jisu Shin, Yuho Lee, Taewon Yun, Seunghwan Bang, Hwanjun Song.
4. **Year:** 2026.
5. **Title:** Calibrating Answer Preferences with Evidence-Aware Rewards in Video Retrieval-Augmented Generation
6. **Venue and publication type:** arXiv preprint, cs.CV, submitted 2 Dec 2026; comments state under review.
7. **DOI or arXiv ID and link:** arXiv:2612.03246v1, https://arxiv.org/abs/2612.03246v1
8. **Extractor and date:** swarm chair, 2026-12-03 (single extraction, dual extraction fallback declared per protocol sections 3.3 and 4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract read in full from the primary arXiv page; tables, per-benchmark numbers and method detail not read.
11. **Eligibility confirmation:** Meets I1 (original system with its own results), I2 through RQ5 (retrieved evidence use) and RQ4 in part (preference calibration, not probability calibration), I3 as background (no LAYA benchmark named), I4 (arXiv, 2026), I5 (English), I6 (full text retrievable on arXiv; partial status declared).
12. **Paper role:** Background. Basis: Video-RAG question answering over long videos, no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** When ground truth evidence is retrieved but visually similar distractors come with it, why does single-pass generation still fail, and can preference calibration over sampled candidates fix the preference for the correct, evidence-grounded candidate?
14. **Method and design:** Controlled Video-RAG setup that always includes the ground truth evidence and varies only the number of distractor chunks. ANCHOR ranks candidates sampled for the same input by outcome-level correctness and by grounding in the annotated evidence, and reinforces the higher-ranked candidates. Tested on two backbones, an out-of-distribution benchmark, and agentic Video-RAG pipelines.
15. **System or model described:** ANCHOR, an evidence-grounded preference calibration framework applied to multimodal large language models in Video-RAG; backbone names not stated in the text read.
16. **Dataset(s) used:** Two Video-RAG benchmarks plus one out-of-distribution benchmark, names not stated in the text read. No LAYA dataset.
17. **Dataset construction and labelling:** Not reported in the text read.
18. **Evaluation split:** Not reported in the text read.
19. **Metrics and metric definitions:** Accuracy under varying distractor counts, single-pass versus sampled-candidate recovery. No numeric values in the text read.
20. **Threshold, abstention and decision rule:** No abstention rule reported in the text read. The decision change is preference ranking over sampled candidates, not a threshold.
21. **Headline results (as reported):** Single-pass accuracy declines as more chunks are retrieved even though the evidence is always present; sampling several responses often recovers the correct answer, so the correct answer is often among the candidates but is not the one preferred. ANCHOR consistently improves accuracy under distractors on two backbones without extra inference cost, and gains extend to an out-of-distribution benchmark and to agentic pipelines. No numbers in the abstract.
22. **Source of each headline result:** Abstract as read 2026-12-03.
23. **Calibration results and method:** Preference calibration only: candidates are ranked by correctness and evidence grounding and the higher-ranked are reinforced. No probability calibration measure (no ECE, no reliability plot) reported in the text read, so this paper does not support a probability-calibration claim under RQ4.
24. **Abstention and selective prediction results:** None reported in the text read.
25. **Evidence retrieval: method and results:** Retrieval is held fixed by design (evidence always included, distractor count varied), which separates retrieval success from generation preference: failure persists after perfect retrieval because the generator prefers a distractor-grounded candidate.
26. **Key points relevant to LAYA:** (Shown, in its own domain) Presence of correct evidence, and even presence of the correct answer among sampled candidates, does not guarantee the system prefers it. For LAYA this bears on RQ5 and on the D0 ranking read: a low choice-score AUC can reflect a preference or ranking failure over candidates that already contain the correct choice, which is a different diagnosis from the correct choice never being generated. (Inference, labelled as such) A candidate-presence audit on existing probe outputs would separate those two diagnoses before the registered ranking-fix arms run.
27. **Key points non-relevant but notable:** The failure grows with the number of retrieved chunks, so more retrieval can lower single-pass accuracy in this setup even with perfect evidence inclusion.
28. **Authors' stated conclusions:** ANCHOR improves accuracy under distractors without extra inference cost, with gains extending out of distribution and to agentic pipelines (Abstract).
29. **Limitations stated by the authors:** Not stated in the text read.
30. **Limitations identified by the extractor:** Partial read (abstract only); no numbers, benchmark names, splits, or backbone names in the text read; video QA task, not misinformation verification; preference calibration is not probability calibration and must not be cited as such.
31. **Funding and conflicts of interest:** Not reported in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Some concerns: benchmark and split detail not read. (b) Missing data — Cannot tell on a partial read. (c) Measurement — Low concerns on the design as described: the controlled distractor variation isolates the preference effect. (d) Leakage — Cannot tell on a partial read. (e) Deviations — Not assessable on a partial read.
34. **Overall quality judgement:** Some concerns, driven by the partial read and the absence of numbers in the abstract. Supports use as a Background method note under RQ5, and under RQ4 only with the preference versus probability scoping in field 23.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number. Its use is methodological: retrieval success and candidate presence must be separated from candidate preference before a ranking failure is attributed.
37. **Discrepancies and unresolved disagreements:** The title uses the word Rewards with no space before in in the arXiv listing (Rewardsin), a listing typo only. Board pass (chair, 2026-12-03): proponent case (a clean controlled design that holds retrieval fixed and shows the correct answer can be present among candidates yet not preferred, bearing directly on how LAYA should diagnose its D0 ranking read under RQ5) against the skeptic case (abstract only, no numbers, video QA not verification, and preference calibration must not be imported as probability calibration). Outcome: Background only, partial extraction declared, RQ5 method note with the RQ4 scoping in field 23. No LAYA claim is settled by this paper and no comparator number is recorded.
