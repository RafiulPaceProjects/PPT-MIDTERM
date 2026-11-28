# Extraction — MiD-VLM: Detecting and Grounding Global Semantic Misinformation in Image-Caption Pairs (protocol v1.1, §4.2)

1. **Study ID:** Prasad2026midvlm
2. **Report ID and linked reports:** arXiv:2610.32967v1 (abstract page read 2026-11-28). v1 is the main source.
3. **Authors:** Tarunya Prasad, Bharatesh Chakravarthi.
4. **Year:** 2026 (v1, submitted 23 Oct 2026).
5. **Title:** MiD-VLM: Detecting and Grounding Global Semantic Misinformation in Image-Caption Pairs
6. **Venue and publication type:** arXiv preprint, v1.
7. **DOI or arXiv ID and link:** arXiv:2610.32967; https://arxiv.org/abs/2610.32967
8. **Extractor and date:** swarm chair, 2026-11-28 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Fields rest on the abstract as read; no table-level read.
11. **Eligibility confirmation:** Meets I1 (original system with its own results), I2 (RQ1 typed outputs: authenticity, manipulation type, grounded tokens; multimodal misinformation detection), I3 as background (no LAYA benchmark), I4 (arXiv, 2026), I5 (English), I6 (full text retrieved in part; partial status declared).
12. **Paper role:** Background. Basis: DGM4+ only; no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** Whether semantic misinformation, where an authentic image is paired with a caption that distorts its narrative, can be detected and grounded when the image shows no pixel-level manipulation signs (Abstract).
14. **Method and design:** One multimodal model evaluated on the DGM4+ validation split for three joint tasks: binary authenticity, manipulation-type identification, and token-level grounding of the misleading caption tokens.
15. **System or model described:** SigLIP image-text representations fused with DINOv2 visual scene features through a projection MLP, with Qwen2-VL-7B adapted by LoRA. Outputs are typed: authenticity label, manipulation type, and grounded caption tokens.
16. **Dataset(s) used:** DGM4+, validation split. No LAYA dataset.
17. **Dataset construction and labelling:** DGM4+ is described as designed to evaluate detection of global scene and semantic inconsistencies; construction detail not in the text read.
18. **Evaluation split:** Validation split only, as reported. No test-split result is reported in the text read.
19. **Metrics and metric definitions:** F1 for binary authenticity classification (averaging not stated in the text read). Metrics for manipulation type and grounding are not stated in the text read.
20. **Threshold, abstention and decision rule:** Not stated in the text read. No abstention in the evaluation as read.
21. **Headline results (as reported):** F1 0.9679 for binary authenticity classification on the DGM4+ validation split.
22. **Source of each headline result:** Abstract.
23. **Calibration results and method:** None reported in the text read.
24. **Abstention and selective prediction results:** None reported.
25. **Evidence retrieval: method and results:** None. No retrieval; the pair alone is judged.
26. **Key points relevant to LAYA:** (Shown, in its own domain) A single LoRA-adapted model can carry three typed outputs at once (verdict, distortion type, grounded tokens) on a semantic-inconsistency benchmark. (Inference, labelled) For RQ1, the typed-output bundle is the transferable design point, not the score: the only headline number is a validation-split F1 with its averaging unstated, and the authors themselves put precise token grounding in future work, so the grounding output is a design claim, not a measured result in the text read.
27. **Key points non-relevant but notable:** The paper frames the gap it targets as pixel-artifact detectors missing narrative-level distortion, the same authentic-image problem class as out-of-context misuse, on a different benchmark.
28. **Authors' stated conclusions:** Parameter-efficient adaptation of vision-language models is promising for detecting semantic inconsistencies, with further work needed on precise token-level grounding (Abstract).
29. **Limitations stated by the authors:** Precise token-level grounding needs further work (Abstract).
30. **Limitations identified by the extractor:** Validation split only in the text read; F1 averaging unstated; no per-task results for manipulation type or grounding in the text read; single preprint, abstract-level read.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Some concerns: validation split is the only reported split. (b) Missing data — Not assessable from the text read. (c) Measurement — Some concerns: F1 averaging unstated, and two of the three claimed tasks carry no number in the text read. (d) Leakage — Not assessable from the text read. (e) Deviations — Not assessable from the text read.
34. **Overall quality judgement:** Some concerns. Supports use as an RQ1 typed-output design prior only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** DGM4+ validation F1 shares no dataset, split, metric definition, or decision rule with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** None in the text read. Board pass (chair, 2026-11-28): proponent case (three typed outputs in one small adapted model is a clean RQ1 design point; authors scope their own grounding claim) against the skeptic case (validation-only headline, unstated averaging, unmeasured grounding). Outcome: Background only, partial extraction declared. One scoped rule recorded: a typed-output bundle counts as measured only for the outputs that carry a number on a named split; the rest are design claims.
