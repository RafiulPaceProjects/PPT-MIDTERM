# Extraction — CLEG: Where Sight Ends, Silence Begins: an Evidence-Sufficiency Discriminator for Vision-Language Models (protocol v1.1, §4.2)

1. **Study ID:** CLEG2026
2. **Report ID and linked reports:** arXiv:2612.07039 [cs.CV], submitted 2026-12-04 (arXiv abstract page read in full, 2026-12-14). Single report known.
3. **Authors:** Yuxuan Hu, Haojian Liang, Hao Wang, Xinyi Liu, Zijun Zhou, Shaohua Wang.
4. **Year:** 2026.
5. **Title:** Where Sight Ends, Silence Begins: CLEG, an Evidence-Sufficiency Discriminator for Vision-Language Models.
6. **Venue and publication type:** arXiv preprint (cs.CV), posted 2026-12-04.
7. **DOI or arXiv ID and link:** arXiv:2612.07039, https://arxiv.org/abs/2612.07039
8. **Extractor and date:** swarm chair, 2026-12-14 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract read in full on the arXiv page; body not read line by line.
11. **Eligibility confirmation:** Meets I1 (original system and evaluation), I2 (RQ3 abstention and selective prediction: a one-way evidence gate downgrades unsupported answers to UNKNOWN; RQ5-adjacent: evidence sufficiency is measured separately from the answerer, which stays frozen), I3 as background (no LAYA benchmark), I4 (2026), I5 (English), I6 (full text retrievable).
12. **Paper role:** Background. Basis: remote-sensing spatial reasoning on SpaceNet-8 and xBD-SoCal; no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** Whether a claim-level evidence-sufficiency gate placed behind a frozen VLM answerer can retain answers only when local visual evidence suffices, downgrading the rest to UNKNOWN, in observation settings where occlusion removes the evidence.
14. **Method and design:** CLEG (Claim-Level Evidence Gating) uses ClaimZoom for aperture-aligned local views and Aperture-Conditioned Witness Statistics (ACWS), aggregating multi-ring visibility, occlusion, geometric coverage, and context-residual cues. The gate is one-way: it can only downgrade a YES/NO answer to UNKNOWN, never upgrade. CLEG-Student distils the gate, which in full form uses pre-event imagery and prior maps, into a post-event-only module.
15. **System or model described:** CLEG and CLEG-Student gates behind frozen VLM answerers; exact answerer backbones not named in the abstract beyond zero-shot transfer across VLM backbones.
16. **Dataset(s) used:** SpaceNet-8 Germany; xBD-SoCal.
17. **Dataset construction and labelling:** Not extracted from the abstract read.
18. **Evaluation split:** Not stated in the abstract; coverage operating point of 80.00% reported for xBD-SoCal.
19. **Metrics and metric definitions:** Retention of clear samples, share of evidence-deficient submissions retained, answered error rate at a stated coverage, answered balanced accuracy (BAcc).
20. **Threshold, abstention and decision rule:** The gate retains YES/NO only when the witness statistics show evidence suffices; otherwise the answer is downgraded to UNKNOWN. Abstained items are accounted for through the coverage figure, not dropped silently.
21. **Headline results (as reported):** On SpaceNet-8 Germany, CLEG retains 99.13% of clear samples while suppressing evidence-deficient submissions to 3.95%. On xBD-SoCal at 80.00% coverage, answered error falls from 7.74% to 4.39% against answer-confidence baselines, and answered BAcc reaches 95.75% (95.24% with CLEG-Student), with zero-shot transfer across unseen disasters and VLM backbones.
22. **Source of each headline result:** Abstract, as read 2026-12-14.
23. **Calibration results and method:** None reported in the abstract. The gate is a sufficiency discriminator, not a calibration method.
24. **Abstention and selective prediction results:** Yes: coverage-stated selective prediction with answered error at 80.00% coverage (field 21). The abstention trigger is measured evidence sufficiency, not the answerer's own confidence, and the paper reports the failure of answer-confidence baselines at the same coverage.
25. **Evidence retrieval: method and results:** No retrieval. Evidence is local visual observation (aperture-aligned crops and witness statistics over the image itself), plus pre-event imagery and prior maps in the full model.
26. **Key points relevant to LAYA:** (Shown, in its own domain) A sufficiency gate that sits behind a frozen answerer and can only downgrade separates the sufficiency judgement from the verdict, and its gains are reported at a fixed coverage against the answerer's own confidence as the baseline selector. (Inference, labelled) For RQ3 and LAYA's sufficiency question, this is the cleanest published shape of the design LAYA would need: gate inputs measured from the evidence, answerer untouched, coverage stated beside every answered-set number.
27. **Key points non-relevant but notable:** The full gate leans on pre-event imagery and prior maps, a privileged input the Student variant removes by distillation; the task is spatial YES/NO under occlusion, far from claim verification.
28. **Authors' stated conclusions:** The framework lets VLMs "acknowledge ignorance rather than fabricate answers" under insufficient evidence and is offered as a foundation for downstream remote-sensing and general vision tasks (Abstract).
29. **Limitations stated by the authors:** None extracted from the abstract read.
30. **Limitations identified by the extractor:** Partial read; different task and modality conditions from misinformation verification; full model uses privileged pre-event inputs; split construction and per-backbone numbers not read.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Some concerns: two disaster benchmarks only. (b) Missing data — Not assessable from partial read. (c) Measurement — Low concerns on the abstract: coverage and answered error are reported together, with a confidence-baseline comparison at matched coverage. (d) Leakage — Not assessable; the pre-event inputs are declared, not hidden. (e) Deviations — Not assessable.
34. **Overall quality judgement:** Some concerns for transfer, driven by task distance and the partial read. Supports use as an RQ3 background prior only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** Board pass (chair, 2026-12-14): proponent case (a one-way, claim-level sufficiency gate behind a frozen answerer, with coverage-accounted selective results and a confidence-baseline comparison, is directly on RQ3 vocabulary and matches the shape of LAYA's open sufficiency question) against the skeptic case (remote-sensing spatial task, no LAYA benchmark, full gate uses privileged pre-event imagery, abstract-led read). Outcome: Background only, partial extraction declared. Scoped rule recorded: a sufficiency gate earns its claim only when its inputs are measured from the evidence available at decision time and every answered-set number carries its coverage.
