# Extraction — Zuse: A Decision Model for European Languages (protocol v1.1, §4.2)

1. **Study ID:** Imam2026zuse
2. **Report ID and linked reports:** arXiv:2611.06238v1 (HTML read 2026-11-29). Single report known.
3. **Authors:** Umair Mehmood Imam (Bineric AI; OsloMet affiliation lines as printed).
4. **Year:** 2026.
5. **Title:** Zuse: A Decision Model for European Languages
6. **Venue and publication type:** arXiv preprint, November 2026.
7. **DOI or arXiv ID and link:** arXiv:2611.06238; https://arxiv.org/html/2611.06238v1
8. **Extractor and date:** swarm chair, 2026-11-29 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract, introduction, related work, model, data and setup sections read; full results tables not read line by line.
11. **Eligibility confirmation:** Meets I1 (original system with its own results), I2 (RQ1 typed decisions, RQ4 calibration, RQ3 selective prediction via automatable share), I3 as background (no LAYA benchmark), I4 (arXiv, 2026), I5 (English), I6 (full text retrievable, read in part and declared).
12. **Paper role:** Background. Basis: European language decision suite, not NewsCLIPpings, VERITE, or MMFakeBench, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** Does the decision model design carry across European languages, and what governs calibration and automation there?
14. **Method and design:** Three decision models (4B, 9B, 27B) training a low-rank adapter and a pointer head on frozen open-weight bases. Evaluated on an 11-source European suite (20,044 rows, 9 task groups, 27 languages) excluded from training but used for model selection, plus English public suites and a 210-language reach check.
15. **System or model described:** Zuse family on Qwen bases; one temperature fitted on a development set by minimising negative log-likelihood; permutation-consistency training term; none-of-the-above and injection augmentations.
16. **Dataset(s) used:** European suite sources include Belebele, SIB-200, multilingual MMLU, Norwegian knowledge sets, sentiment, Swiss court judgments, MInDS-14, ScaLA, a German retrieval set and French yes/no questions; Transfer v4/v9, SemIf, When2Call for English.
17. **Dataset construction and labelling:** Established benchmarks; training data sources, composition and size are not disclosed by the author and are treated as commercially sensitive.
18. **Evaluation split:** European suite is a development set that also guided model selection, stated plainly by the author; English test splits were scored on five 27B checkpoints alongside flagship decisions, so independence from selection cannot be claimed.
19. **Metrics and metric definitions:** Accuracy, multiclass Brier score, ECE over 15 equal-width bins, and the automatable share at a 5% error budget (auto@5), defined as an in-sample risk-coverage point with the threshold chosen on the rows scored.
20. **Threshold, abstention and decision rule:** Automation by confidence ranking at a stated error budget; the paper itself states thresholds chosen in-sample do not transfer between splits.
21. **Headline results (as reported):** Zuse-27B reaches 87.5% accuracy on the European suite with pooled ECE 0.016 and 0.035 when weighted per source. Miscalibration is structured by task rather than language: across sources the confidence gap spans -0.07 to +0.09, with knowledge tasks overconfident and acceptability judgements underconfident at all three sizes, so one fitted temperature cannot correct both. The automatable share at a 5% error budget follows chance-corrected skill (Spearman 0.97 over 33 source and model pairs) more closely than raw accuracy (0.91). A threshold set on one split gives 8.9% error against a 5% budget on the other split. Languages outside the base documented list trail by 23 to 28 points at every size.
22. **Source of each headline result:** Abstract and Sections 5 to 6 as read on the arXiv HTML page, 2026-11-29.
23. **Calibration results and method:** Core. Pooled ECE understates per-source ECE by about a factor of two; miscalibration direction differs by task, so a single temperature is the wrong repair shape.
24. **Abstention and selective prediction results:** Automatable share reported as an in-sample upper bound only, with non-transfer of thresholds shown directly.
25. **Evidence retrieval: method and results:** None, apart from one German retrieval source inside the suite, near ceiling for all models.
26. **Key points relevant to LAYA:** (Shown, in its own setting) For typed heads, calibration error is per-source and per-task, not pooled; a pooled ECE can look sound while individual sources run overconfident and underconfident in opposite directions. (Inference, labelled) For RQ4, LAYA calibration should be reported per dataset and per task stratum, and any automation threshold should be treated as split-bound until it is certified on a separate split.
27. **Key points non-relevant but notable:** Training-data pitfalls with diagnostics: label-word collision between topic schemes, and an injection augmentation that taught a shortcut, detected because accuracy rose under attack.
28. **Authors' stated conclusions:** The decision model design carries across European languages; calibration and automation are governed by task and by the base model, not by language on parallel items.
29. **Limitations stated by the authors:** Training data not disclosed; European suite used for model selection; single-seed post-hoc analyses; seeds for retraining noise checks unconfirmed.
30. **Limitations identified by the extractor:** Partial read; development-set headline means the 87.5% figure is a fitted read in LAYA terms and must never be quoted as a held-out result; no LAYA benchmark; no verdict abstention accounting in the LAYA sense.
31. **Funding and conflicts of interest:** Author is founder of the company offering the model; stated on the paper.
32. **Code, data and materials availability:** Model can be tried at the company site named in the paper; training data not disclosed.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — High concerns for the headline: suite guided selection. (b) Missing data — Cannot tell. (c) Measurement — Low concerns: metrics and the in-sample nature of auto@5 are defined plainly. (d) Leakage — Some concerns: two Transfer sources may share origin with training data, row-level overlap not confirmed, effect stated at about one point. (e) Deviations — Some concerns: partial read.
34. **Overall quality judgement:** High concerns for its headline accuracy as a held-out claim; usable as an RQ1 and RQ4 design prior, where its self-reported limits are the valuable part.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric set, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** None found in the text read. Board pass (chair, 2026-11-29): proponent case (per-source calibration structure and threshold non-transfer are shown with numbers in its own setting, and the author states the selection role of the suite plainly) against the skeptic case (partial read, headline is a development-set read, training data undisclosed, commercial interest). Outcome: Background only, partial extraction declared. Scoped rule recorded: pooled calibration is never reported alone for a typed head; per-source values and a separate-split threshold check come first.
