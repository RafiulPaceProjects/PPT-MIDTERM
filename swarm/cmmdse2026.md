# Extraction — CMM-DSE: Cross-Modal Consistency-Guided Multimodal Fake News Detection via Dempster-Shafer Evidential Reasoning (protocol v1.1, §4.2)

1. **Study ID:** CMMDSE2026
2. **Report ID and linked reports:** MDPI Future Internet 18(12) 660, published 2026-12-01 (publisher abstract page read in full, 2026-12-14). Single report known.
3. **Authors:** Not extracted from the abstract page read in this pass.
4. **Year:** 2026.
5. **Title:** CMM-DSE: Cross-Modal Consistency-Guided Multimodal Fake News Detection via Dempster-Shafer Evidential Reasoning.
6. **Venue and publication type:** Future Internet (MDPI), journal article, published 2026-12-01.
7. **DOI or arXiv ID and link:** https://www.mdpi.com/1999-5903/18/12/660 (volume 18, issue 12, article 660, as shown in the publisher URL).
8. **Extractor and date:** swarm chair, 2026-12-14 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract read in full on the publisher page; body not read line by line.
11. **Eligibility confirmation:** Meets I1 (original system and evaluation), I2 (RQ4 calibration and uncertainty: an evidential uncertainty score and a modality-conflict score for every prediction; also cross-modal consistency, a LAYA-adjacent signal), I3 as background (no LAYA benchmark), I4 (2026), I5 (English), I6 (full text retrievable).
12. **Paper role:** Background. Basis: FakeNewsNet PolitiFact only; no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** Whether an explicit cross-modal consistency check plus Dempster-Shafer evidential fusion, which outputs an uncertainty score per prediction, improves multimodal fake news detection over point-estimate detectors.
14. **Method and design:** Three components: a cross-modal consistency module projecting text and visual embeddings into a shared space for an explicit cosine-alignment feature; a Dempster-Shafer fusion layer parameterising modality evidence as Dirichlet concentrations, quantifying inter-modality conflict and giving an evidential uncertainty score per prediction; and a 2D FFT spectral branch on the vision representation. Auxiliary modality losses keep both encoders contributing.
15. **System or model described:** CMM-DSE with DeBERTa-v3-base text encoder and ViT-base-patch16-224 image encoder, fused with BLIP image captions.
16. **Dataset(s) used:** Deduplicated FakeNewsNet PolitiFact, 695 articles.
17. **Dataset construction and labelling:** Deduplication applied by the authors; detail beyond the abstract not read in this pass.
18. **Evaluation split:** Fixed stratified split with a 70-article test set; three training seeds.
19. **Metrics and metric definitions:** Accuracy and macro-F1, reported as mean plus spread over three seeds; exact McNemar test against baselines.
20. **Threshold, abstention and decision rule:** No abstention rule reported in the abstract. The evidential uncertainty and modality-conflict scores are outputs, not a stated decision rule.
21. **Headline results (as reported):** 93.81 ± 0.83% accuracy and 93.81 ± 0.83% macro-F1 over three seeds (94.29% / 94.28% for seed 42), comparable to a fine-tuned DeBERTa-v3 text baseline (93.28 ± 2.23% macro-F1) and a naive concatenation baseline (92.36 ± 2.18%); differences not statistically significant (exact McNemar p > 0.05 for every seed).
22. **Source of each headline result:** Abstract, as read 2026-12-14.
23. **Calibration results and method:** An evidential uncertainty score is produced per prediction; no calibration measure (no ECE, Brier, or reliability plot) is reported in the abstract.
24. **Abstention and selective prediction results:** None reported in the abstract.
25. **Evidence retrieval: method and results:** None. Retrieved evidence plays no role; BLIP captions are generated, not retrieved.
26. **Key points relevant to LAYA:** (Shown, in its own domain) A per-prediction uncertainty score and an inter-modality conflict score can be produced by construction from evidential fusion, and the authors report the honest null that the full system does not beat a text-only baseline on a small test set. (Inference, labelled) For RQ4, an uncertainty output is not a calibration result: LAYA should not treat any evidential score as calibrated until a calibration measure and a coverage trade-off are actually run, which this paper, on the abstract read, does not do.
27. **Key points non-relevant but notable:** Post hoc explanations via SHAP (with a stability check), Grad-CAM, LIME, and CLS attention heatmaps; the FFT spectral branch targets frequency-domain image artefacts.
28. **Authors' stated conclusions:** CMM-DSE addresses the two named limits (no explicit cross-modal verification, point-estimate predictions) and attains accuracy comparable to the baselines while also outputting uncertainty and conflict scores (Abstract).
29. **Limitations stated by the authors:** None extracted from the abstract read beyond the reported non-significance against baselines.
30. **Limitations identified by the extractor:** Partial read; 70-article test set is very small, so the headline accuracy carries wide uncertainty; single dataset; uncertainty score never validated as calibration or used for abstention in the abstract.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Some concerns: one small deduplicated benchmark. (b) Missing data — Not assessable from partial read. (c) Measurement — Some concerns: accuracy on 70 test items; the non-significant McNemar result is reported honestly. (d) Leakage — Not assessable. (e) Deviations — Not assessable.
34. **Overall quality judgement:** Some concerns for transfer, driven by the small test set and the partial read. Supports use as an RQ4 background prior only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** Board pass (chair, 2026-12-14): proponent case (per-prediction evidential uncertainty plus a modality-conflict score is directly on RQ4 vocabulary, and the paper reports its null against baselines honestly) against the skeptic case (70-item test set, single dataset, uncertainty output never shown to be calibrated or to drive abstention, abstract-led read). Outcome: Background only, partial extraction declared. Scoped rule recorded: an uncertainty output is not a calibration result until a calibration measure is run.
