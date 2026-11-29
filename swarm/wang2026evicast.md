# Extraction — EviCast: Forecasting Retrieval Gains Through Shared Response Calibration (protocol v1.1, §4.2)

1. **Study ID:** Wang2026evicast
2. **Report ID and linked reports:** arXiv:2611.02387v1 (abstract page read 2026-11-29). Single report known.
3. **Authors:** Yibo Wang, Jisheng Dang, Bimei Wang, Jiongpei Hou, Jingwen Zhao, Wenjun Ma, Fei Shen, Juncheng Li, Meng Wang, Qi Tian, Bin Hu, Tat-Seng Chua.
4. **Year:** 2026.
5. **Title:** EviCast: Forecasting Retrieval Gains Through Shared Response Calibration
6. **Venue and publication type:** arXiv preprint (cs.CL, cs.LG), submitted 2 Nov 2026.
7. **DOI or arXiv ID and link:** arXiv:2611.02387; https://arxiv.org/abs/2611.02387
8. **Extractor and date:** swarm chair, 2026-11-29 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract read in full; full methods, tables and transfer detail not read line by line.
11. **Eligibility confirmation:** Meets I1 (original method with its own results), I2 (RQ5 evidence retrieval, RQ4 calibration of retrieval value), I3 as background (no LAYA benchmark), I4 (arXiv, 2026), I5 (English), I6 (full text retrievable, read in part and declared).
12. **Paper role:** Background. Basis: HotpotQA and MuSiQue question answering, not NewsCLIPpings, VERITE, or MMFakeBench, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** Can the value of a retrieval configuration be forecast before large scale execution, from a generator response profile measured once on controlled evidence states?
14. **Method and design:** Interventional evidence-state decomposition. The generator response to controlled evidence states is measured once, then combined with each candidate retriever offline evidence-state distribution to forecast end to end net utility and its 95% lower bound. Binary and topology-aware (EviCast-T) instantiations, with a state-refinement analysis of when each is exact.
15. **System or model described:** EviCast and EviCast-T forecasting framework over RAG configurations; generator and retriever identities not read in this pass.
16. **Dataset(s) used:** HotpotQA and MuSiQue for the main frozen evaluations; a third dataset used for prospective transfer, not named in the abstract read.
17. **Dataset construction and labelling:** Established benchmarks; not read in detail in this pass.
18. **Evaluation split:** Frozen evaluations as reported; split detail not read in this pass.
19. **Metrics and metric definitions:** Forecast error in F1 points, decision correctness over retrieval configurations, diagnostic generation calls saved.
20. **Threshold, abstention and decision rule:** Deployment decision from the forecast net utility and its 95% lower bound; no verdict abstention in the LAYA sense.
21. **Headline results (as reported):** Correctly decides all 14 HotpotQA retrieval configurations with forecast error 2.75 F1 points while reducing diagnostic generation calls by 80%; lowest forecast error among seven predictors in the low-budget regime. EviCast-T correctly decides all 16 configurations on MuSiQue and HotpotQA and 23 of 24 after prospective transfer to a third dataset.
22. **Source of each headline result:** Abstract (arXiv page read in full, 2026-11-29).
23. **Calibration results and method:** Shared response calibration is the method itself: one shared profile replaces per-retriever calibration, and the paper states when shared calibration is statistically more efficient. No verdict calibration measure is reported in the abstract.
24. **Abstention and selective prediction results:** None reported in the text read.
25. **Evidence retrieval: method and results:** Core. Retrieval deployment depends on both evidence availability and the generator ability to convert evidence structure into stable net utility; terminal and bridge evidence complementarity is captured by EviCast-T.
26. **Key points relevant to LAYA:** (Shown, in its own setting) Retrieval value can be forecast from a once-measured evidence-state response profile, at 80% fewer diagnostic calls, and the forecast separates evidence availability from evidence use. (Inference, labelled) For RQ5, a LAYA retrieval lane could be screened on validation with a shared profile before any full run, provided the profile is measured on the target distribution and not carried across datasets.
27. **Key points non-relevant but notable:** Forecasting with a lower bound, rather than a point estimate alone, is the decision object; most RAG papers report only the executed configuration score.
28. **Authors' stated conclusions:** Retrieval deployment depends on both evidence availability and the generator ability to convert evidence structure into stable net utility.
29. **Limitations stated by the authors:** Not stated in the text read.
30. **Limitations identified by the extractor:** Abstract-only read; QA datasets, not multimodal veracity; forecast exactness conditions are stated by the authors and were not checked against the proofs in this pass; no abstention accounting.
31. **Funding and conflicts of interest:** Not reported in the text read.
32. **Code, data and materials availability:** Code available at a GitHub URL named in the abstract (link not verified live in this pass).
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Some concerns: abstract-only, configurations chosen by the authors. (b) Missing data — Cannot tell. (c) Measurement — Some concerns: F1 forecast error is plain, but per-configuration detail not read. (d) Leakage — Some concerns: frozen evaluations are claimed, not verified in this pass. (e) Deviations — Some concerns: partial read.
34. **Overall quality judgement:** Some concerns for its own claims; usable as an RQ5 design prior only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric set, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** None found in the text read. Board pass (chair, 2026-11-29): proponent case (forecast separates evidence availability from evidence use, decides all 14 and all 16 configurations in its own setting, and cuts diagnostic calls by 80%) against the skeptic case (abstract-only read, text QA only, no LAYA benchmark, no verdict calibration or abstention). Outcome: Background only, partial extraction declared. Scoped rule recorded: a retrieval lane is forecast on validation from a profile measured on that same distribution before a full run is priced; a profile measured on another dataset does not transfer as a forecast.
