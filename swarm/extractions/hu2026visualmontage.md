# Extraction — VisualMontage: Manipulating the Beliefs of Vision-Language Agents with Authentic Image Sequences (protocol v1.1, §4.2)

1. **Study ID:** Hu2026visualmontage
2. **Report ID and linked reports:** arXiv:2611.34603v1 (abstract page read 2026-11-28). v1 is the main source.
3. **Authors:** Jinwei Hu, Lai Wei, Zhuoyun Li, Youcheng Sun, Yi Dong, Xiaowei Huang.
4. **Year:** 2026 (v1, submitted 25 Nov 2026).
5. **Title:** VisualMontage: Manipulating the Beliefs of Vision-Language Agents with Authentic Image Sequences
6. **Venue and publication type:** arXiv preprint, v1, under review per comments.
7. **DOI or arXiv ID and link:** arXiv:2611.34603; https://arxiv.org/abs/2611.34603v1
8. **Extractor and date:** swarm chair, 2026-11-28 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Fields rest on the abstract as read; detailed tables not read line by line.
11. **Eligibility confirmation:** Meets I1 (original benchmark, attack framework and evaluation), I2 (RQ5 evidence role and the secondary field question; multimodal misinformation threat model), I3 as background (no LAYA benchmark), I4 (arXiv, 2026), I5 (English), I6 (full text retrieved in part; partial status declared).
12. **Paper role:** Background. Basis: its own new benchmark of 544 target cases; no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** Whether coordinated posts that are each authentic, with locally faithful captions, can jointly induce a vision-language agent to accept an attacker-chosen target claim through its own reasoning, a threat the authors name visual cognitive collusion (Abstract).
14. **Method and design:** A benchmark of 544 target cases and 33.2K candidate images across eight domains, plus VisualMontage, a multi-agent attack framework using narrative planning, image selection and ordering, and caption assignment under iterative review. Identical attack feeds are shown to 12 vision-language models with no victim-specific optimization; modality effects, production-team components, and downstream defenses are examined.
15. **System or model described:** VisualMontage attack generator and the VLM agents under attack; the unit under test is a feed of posts, not a single image-text pair.
16. **Dataset(s) used:** The authors' new benchmark (field 14). No LAYA dataset.
17. **Dataset construction and labelling:** 544 target cases and 33.2K candidate images across eight application domains, per the abstract; construction detail beyond the abstract not read.
18. **Evaluation split:** Not stated in the text read.
19. **Metrics and metric definitions:** Mean attack success rate, share of generated feeds passing independent model-based validity auditing, and residual attack success rate after downstream review.
20. **Threshold, abstention and decision rule:** None for a detector; the measured decision is the victim agent accepting the target claim. No abstention rule is reported in the text read.
21. **Headline results (as reported):** Mean attack success 61.93 percent for proprietary models and 68.71 percent for open-weight models; 92.65 percent of generated feeds pass independent model-based validity auditing; residual attack success after downstream review ranges from 35.3 to 76.7 percent across configurations; captions improve model-rated posting naturalness while reducing attack success.
22. **Source of each headline result:** Abstract (arXiv page read 2026-11-28).
23. **Calibration results and method:** None reported in the text read.
24. **Abstention and selective prediction results:** None reported in the text read.
25. **Evidence retrieval: method and results:** No external retrieval; the evidence is the feed itself. The relevant point is structural: every item in the feed is authentic and locally faithful, so a per-item authenticity check passes each item while the joint set misleads.
26. **Key points relevant to LAYA:** (Shown, in its own domain) A misinformation effect can live at the level of an ordered set of individually true items, invisible to any verifier that scores items one at a time. (Inference, labelled) For RQ5, any LAYA verdict built from a multi-item evidence packet needs a joint-set check, because per-item support does not sum to set-level support.
27. **Key points non-relevant but notable:** The attack transfers across models with no victim-specific optimization, and validity auditing by a model passes most attack feeds, so a model-based audit is not an independent check of set-level misleadingness.
28. **Authors' stated conclusions:** The findings reveal a cognitive threat in social-media interpretation and motivate safeguards that assess how authentic posts jointly shape an agent's reasoning and conclusions (Abstract).
29. **Limitations stated by the authors:** None stated in the abstract as read beyond the scope of the setup.
30. **Limitations identified by the extractor:** Single preprint; attack success is not a detection score; validity auditing is model-based and may share the victim's failure mode; abstract-level read only.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Some concerns: identical feeds across models is a fair attack comparison, but target-case selection is not assessable from the abstract. (b) Missing data — Not assessable. (c) Measurement — Some concerns: the validity audit is model-based, not independent of the class of system under attack. (d) Leakage — Not assessable. (e) Deviations — Not assessable.
34. **Overall quality judgement:** Some concerns. A clearly scoped threat-model paper; supports use as an RQ5 and field-mapping prior only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** None in the text read. Board pass (chair, 2026-11-28): proponent case (a set-level threat that per-item verification cannot see by construction; identical feeds make the cross-model comparison clean) against the skeptic case (attack paper, no LAYA benchmark, model-based validity audit is not independent, abstract-level read). Outcome: Background only, partial extraction declared. One scoped rule recorded: a verdict built from a multi-item evidence packet must include a joint-set check; per-item support does not establish set-level support.
