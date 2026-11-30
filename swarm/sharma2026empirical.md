# Extraction — What Improves Multimodal Misinformation Detection? Answers from a Large-Scale Empirical Study (protocol v1.1, §4.2, 37 fields)

1. **Study ID:** Sharma2026empirical
2. **Report ID and linked reports:** ACL Anthology 2026.winlp-main.4, Proceedings of the 10th Widening NLP Workshop, pages 37–47, October 28, 2026 (PDF read 2026-11-29 swarm run). No other report linked.
3. **Authors:** Akshit Sharma, Prashant W. Patil (CVPR Lab, MFSDSAI, IIT Guwahati).
4. **Year:** 2026
5. **Title:** What Improves Multimodal Misinformation Detection? Answers from a Large-Scale Empirical Study
6. **Venue and publication type:** Workshop paper (WiNLP 2026, ACL proceedings).
7. **DOI or arXiv ID and link:** ACL Anthology ID 2026.winlp-main.4; https://aclanthology.org/2026.winlp-main.4.pdf
8. **Extractor and date:** swarm chair, 2026-11-29 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract, introduction, methodology, benchmark setup, and the modality-drop headline result read in full; the per-configuration result tables were read in summary form only.
11. **Eligibility confirmation:** Meets I1 (original large-scale empirical analysis), I2 (RQ2 benchmark standing on MMFakeBench; design-choice evidence bearing on RQ1 pipelines), I4, I5, I6. Fails I3 as a comparator for LAYA: it does not use the official MMFakeBench split (see field 18), so its MMFakeBench numbers cannot sit beside LAYA numbers.
12. **Paper role:** Background. Design-choice guidance at scale; not a comparator.
13. **Research question or stated aim:** Which design factors (vision encoder, text encoder, fusion level, classifier head, modality reliance) actually drive multimodal misinformation classification performance, and which trends survive benchmark shift. Four stated RQs: general performance trends, modality complementarity, component impact, benchmark-shift generalization.
14. **Method and design:** Controlled factorial study: 3,375 experiments = 675 in-domain evaluations + 1,350 modality-drop evaluations + 1,350 cross-dataset transfer evaluations, under one unified protocol, with confidence intervals and paired hypothesis tests.
15. **System or model described:** Frozen pretrained encoders with lightweight heads. Vision: ResNet-50, ViT-B/16, CLIP ViT-B/32, SigLIP, VGG-16. Text: BERT-base, DistilBERT, SBERT, CLIP-Text, SigLIP-Text. Fusion: early (feature), mid (score), late (decision). Heads: logistic regression, random forest, XGBoost.
16. **Dataset(s) used:** MMFakeBench (11,000 pairs), MiRAGeNews (15,000 pairs), VLDBench (31,339 pairs).
17. **Dataset construction and labelling:** Benchmarks used as published; no new labelling. MiRAGeNews: 841 records with missing images removed (673 train, 168 test), leaving 14,159.
18. **Evaluation split:** The authors construct their own 80/20 train-test partitions for all three datasets (MMFakeBench 8,800/2,200; MiRAGeNews 11,327/2,832 after cleaning; VLDBench 25,071/6,268). This is not the official MMFakeBench split and not LAYA's split.
19. **Metrics and metric definitions:** Macro-Precision, AUROC, Accuracy, reported as matched-comparison deltas with 95 percent confidence intervals and paired tests.
20. **Threshold, abstention and decision rule:** No abstention or selective prediction. Standard argmax classification from the lightweight head.
21. **Headline results (as reported):** Across all 675 matched comparisons, removing text reduces Macro-Precision by 4.83 points (95% CI [4.18, 5.53]), AUROC by 3.93 [3.65, 4.23], Accuracy by 5.78 [5.28, 6.31]; removing the image stream reduces them by 13.42 [12.20, 14.69], 12.08 [11.48, 12.66], and 16.93 [16.10, 17.79] points respectively. Full multimodal models significantly outperform both single-modality drop variants. Per-configuration MMFakeBench scores exist in the paper's tables but are not recorded here as comparators (see field 35).
22. **Source of each headline result:** Abstract; §2.3 benchmark setup; modality-drop results section (Table 3 discussion) as read in the ACL PDF this run.
23. **Calibration results and method:** None reported. Calibration is not an object of study.
24. **Abstention and selective prediction results:** None reported.
25. **Evidence retrieval: method and results:** No retrieved evidence. The image is treated as the accompanying evidence stream, and the modality-drop design measures what happens when that stream is removed: the image drop costs roughly three times the text drop on every metric.
26. **Key points relevant to LAYA:** (a) Independent large-scale confirmation that the image stream carries the larger share of the signal in this task family, which supports LAYA's image-side design attention. (b) A worked example of the protocol's comparability rule: a paper can report MMFakeBench numbers that still cannot be placed beside LAYA's, because the split is a self-made 80/20 partition rather than the official split. (c) Its paired, interval-reported modality-drop method is a clean template for ablation reporting.
27. **Key points non-relevant but notable:** Cross-dataset transfer evaluations (1,350) separate benchmark-stable findings from dataset-contingent ones; most design trends are partly dataset-contingent.
28. **Authors' stated conclusions:** Design choices in frozen-encoder pipelines (encoder pairing, fusion level, head) can dominate final results; the paper distils practical guidance on which choices help, when they fail silently, and what most shapes model behaviour.
29. **Limitations stated by the authors:** Not extracted in full this run (partial extraction); the frozen-encoder plus lightweight-head scope is stated in the methodology as the deliberate boundary of the study.
30. **Limitations identified by the extractor:** Self-constructed splits break comparability with every official-split result, including LAYA's; no calibration, abstention, or evidence-retrieval component, so it is silent on RQ3, RQ4, and RQ5; single extraction this run.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** Not stated in the text read this run.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection of reported result — Low concern: full factorial with intervals and paired tests, negative and contingent results reported. (b) Missing or dropped items — Low concern: MiRAGeNews missing-image removals counted and split by partition. (c) Measurement — Low concern for its own splits; high concern for any cross-paper comparison because the splits are self-made. (d) Leakage or contamination — Some concerns: a random 80/20 partition of a benchmark can place near-duplicate items on both sides; the paper's text read does not address this. (e) Deviations — Low concern: one unified protocol stated in advance of the results.
34. **Overall quality judgement:** Low to some concerns within its own design; usable as background on design choices and modality reliance only.
35. **Comparability verdict:** Not comparable (background only).
36. **Comparability scoping note:** Its MMFakeBench evaluation uses a self-constructed 80/20 partition (8,800/2,200), not the official split LAYA scored on, and its models are frozen-encoder pipelines with no typed decision, abstention, or calibration. No number from this paper may be placed beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** Board pass (chair, this run, required because the paper reports MMFakeBench numbers): the skeptic holds that a self-made split plus a different model class makes every score in the paper unusable as a comparator and a leakage risk through near-duplicates; the supporter holds that the scale (3,375 controlled runs, paired tests, intervals) makes its design guidance (image stream dominance, head and fusion effects) credible background. What survives: background only, comparability verdict not comparable, no number recorded into numbers_registry.

**Pass note:** Single extraction, desk work, $0. Source: ACL Anthology PDF (2026.winlp-main.4) read 2026-11-29.
