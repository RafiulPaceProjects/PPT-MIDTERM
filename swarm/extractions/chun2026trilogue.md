# Extraction — TRILOGUE (protocol v1.1, §4.2)

1. **Study ID:** Chun2026trilogue
2. **Report ID and linked reports:** arXiv:2609.04452v2 (submitted 3 Sep 2026, revised 3 Nov 2026). Abstract page read in full 2026-11-28; body not read in this pass. Published at Findings of EMNLP 2026. v2 is the main source.
3. **Authors:** Chaewan Chun, Meruyert Aristombayeva, Jiyoung Choi, Mahjabin Nahar, Delvin Ce Zhang, Dongwon Lee.
4. **Year:** 2026 (v2; journal reference Findings of EMNLP 2026).
5. **Title:** TRILOGUE: A Trilingual Spoken Dialogue Fact-Checking Benchmark with Evidence and Paired Audio
6. **Venue and publication type:** Findings of EMNLP 2026 (peer reviewed); arXiv v2.
7. **DOI or arXiv ID and link:** arXiv:2609.04452; https://arxiv.org/abs/2609.04452
8. **Extractor and date:** swarm chair, 2026-11-28 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Fields rest on the abstract only.
11. **Eligibility confirmation:** Meets I1 (original benchmark plus baselines), I2 (RQ5 evidence retrieval; benchmark standing for spoken fact checking), I3 as background (no LAYA benchmark), I4 (2026), I5 (English), I6 (abstract retrieved; full text available).
12. **Paper role:** Background. Basis: spoken dialogue benchmark in English, Russian, and Kazakh; no LAYA dataset and no image-text pair task.
13. **Research question or stated aim:** Whether fact checking can be benchmarked end to end on spoken dialogue, where claims spread across speakers and turns and ASR errors distort the text (Abstract).
14. **Method and design:** New benchmark of source-grounded spoken dialogues with paired audio, ASR transcripts, and word-level timestamp alignments. Supports three tasks: claim check-worthiness detection, source-article evidence retrieval, and claim verification under claim-only, gold-evidence, and retrieved-evidence inputs. Baselines measure ASR degradation and cross-lingual transfer (Abstract).
15. **System or model described:** Benchmark paper; baseline systems not named in the abstract.
16. **Dataset(s) used:** TRILOGUE itself: nearly 12K dialogues, 187K turns, 390 hours of paired audio across three languages, including nearly 5K human-recorded Russian and Kazakh dialogue files. No LAYA dataset.
17. **Dataset construction and labelling:** Source-grounded dialogues with turn-level labels; detail beyond the abstract counts not reported in the text read.
18. **Evaluation split:** Not reported in the abstract.
19. **Metrics and metric definitions:** Not reported in the abstract beyond task names in field 14.
20. **Threshold, abstention and decision rule:** No abstention in evaluation reported in the abstract.
21. **Headline results (as reported):** Qualitative in the abstract: ASR degradation and cross-lingual transfer remain challenging, especially for Kazakh, while retrieved source evidence substantially narrows the gap to gold-evidence verification. No numeric headline in the abstract.
22. **Source of each headline result:** Abstract (v2) for all statements in field 21.
23. **Calibration results and method:** None reported in the abstract.
24. **Abstention and selective prediction results:** None reported in the abstract.
25. **Evidence retrieval: method and results:** Source-article evidence retrieval is a named task, and the verification task is run under claim-only, gold-evidence, and retrieved-evidence inputs; retrieved evidence substantially narrows the gap to gold evidence (Abstract). No separate retrieval quality number in the abstract.
26. **Key points relevant to LAYA:** (Shown) The gold-versus-retrieved evidence contrast is run as a first-class condition, the same contrast LAYA RQ5 needs stated for any retrieval claim (Abstract). (Inference, labelled) A modality-degradation axis (clean text versus ASR-distorted text) is a reminder that input corruption, not only evidence quality, moves verification scores; LAYA has no equivalent spoken axis and none is proposed from this paper.
27. **Key points non-relevant but notable:** First large multilingual spoken dialogue fact-checking benchmark with paired audio, per the authors; human-recorded files for the two lower-resource languages rather than synthetic audio only (Abstract).
28. **Authors' stated conclusions:** Spoken dialogue fact checking is now benchmarkable; ASR degradation and cross-lingual transfer, especially Kazakh, remain open (Abstract).
29. **Limitations stated by the authors:** None stated in the abstract.
30. **Limitations identified by the extractor:** Abstract-only read; no numeric results extracted; spoken dialogue setting is distant from LAYA image-text verification.
31. **Funding and conflicts of interest:** Not reported in the text read.
32. **Code, data and materials availability:** Not stated in the abstract read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Some concerns: not assessable on an abstract read. (b) Missing data — Some concerns: not assessable. (c) Measurement — Some concerns: metrics not in the abstract. (d) Leakage — Some concerns: not assessable. (e) Deviations — Some concerns: cannot be assessed on an abstract-only read.
34. **Overall quality judgement:** Some concerns. Background context for RQ5 only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** None found in the text read.
