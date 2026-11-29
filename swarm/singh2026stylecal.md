# Extraction — A Layer-wise Study of How Style Rewriting Breaks the Calibration of Zero-Shot LLM Fake-News Detectors (protocol v1.1, §4.2)

1. **Study ID:** Singh2026stylecal
2. **Report ID and linked reports:** arXiv:2611.11239v1 (abstract and a publisher summary read 2026-11-29). Single report known. Not to be confused with Singh2026bokbo, Singh2026communityfact, or Singh2026trustaware, which are different studies already in sources.
3. **Authors:** Prabhjot Singh, Praney Goyal, Raksha Sharma.
4. **Year:** 2026.
5. **Title:** A Layer-wise Study of How Style Rewriting Breaks the Calibration of Zero-Shot LLM Fake-News Detectors
6. **Venue and publication type:** arXiv preprint (cs.CL), submitted 8 Nov 2026.
7. **DOI or arXiv ID and link:** arXiv:2611.11239; https://arxiv.org/abs/2611.11239
8. **Extractor and date:** swarm chair, 2026-11-29 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract read in full via the publisher summary; layer-wise tables and full methods not read line by line.
11. **Eligibility confirmation:** Meets I1 (original analysis with its own results), I2 (RQ4 calibration of veracity verdicts), I3 as background (no LAYA benchmark), I4 (arXiv, 2026), I5 (English), I6 (full text retrievable, read in part and declared).
12. **Paper role:** Background. Basis: text-only fake-news benchmarks (PolitiFact, LUN, GossipCop as named in the summary read); no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** What happens to the confidence of zero-shot LLM fake-news detectors when an article style, but not its facts, is rewritten, and where inside the network does the change form?
14. **Method and design:** Layer-wise logit-lens tracing of prediction and confidence in three model families (LLaMA-3-8B, Qwen2.5-7B, Mistral-7B) on three fake-news benchmarks, comparing original articles with style-rewritten versions split into reliable (sober, neutral) and unreliable (sensational, emotionally charged) styles.
15. **System or model described:** Zero-shot LLM detectors, as above; no training or adaptation described in the text read.
16. **Dataset(s) used:** Three fake-news benchmarks, named in the summary read as PolitiFact, LUN, and GossipCop; sizes not extracted in this pass beyond a note that PolitiFact is small.
17. **Dataset construction and labelling:** Established benchmarks plus style rewrites; rewrite generator is a single model in the design as summarised, which the summary flags as a generality limit.
18. **Evaluation split:** As reported; split detail not read in this pass.
19. **Metrics and metric definitions:** Accuracy and expected calibration error (ECE, with maximum calibration error also used in the layer-wise analysis, per the summary read), tracked per layer.
20. **Threshold, abstention and decision rule:** No abstention in evaluation in the text read; stated confidence is the safety signal under test.
21. **Headline results (as reported):** On original articles the models settle on an answer, briefly become overconfident, then correct confidence in the final layers. Style rewriting breaks that correction: accuracy falls to 0.56 to 0.69 of the original value, and under the strongest attack falls below chance in all nine model-dataset pairs, while confidence stays high and ECE rises by 0.23 to 0.35. Nearly all damage comes from sensational or emotionally charged rewrites; sober, neutral rewrites leave calibration largely intact, with non-overlapping effect ranges.
22. **Source of each headline result:** Abstract and the publisher summary core-claim section, read 2026-11-29.
23. **Calibration results and method:** This is the paper core result, in field 21: a late-layer confidence-correction phase exists on original inputs and is suppressed by unreliable style rewrites.
24. **Abstention and selective prediction results:** None reported in the text read; the practical claim is that confidence thresholds are unsafe as a safety signal under possible style manipulation.
25. **Evidence retrieval: method and results:** No retrieval.
26. **Key points relevant to LAYA:** (Shown, in its own setting) Calibration measured on clean inputs does not survive a style-only change to the input, even though the facts are unchanged, and the failure is concentrated in sensational style. (Inference, labelled) For RQ4, a LAYA calibration claim needs a style-stratified check on validation: a single pooled ECE on unmanipulated items does not support a claim that confidence can gate decisions on incoming items of unknown style.
27. **Key points non-relevant but notable:** The authors name the control that would settle their own specificity claim (the same rewrites under a topic-classification prompt) and state plainly that they did not run it; that honesty pattern is worth copying.
28. **Authors' stated conclusions:** An LLM confidence about veracity cannot be trusted as a safety signal when an article style may have been manipulated.
29. **Limitations stated by the authors:** The central stated limit, in the text read: the authors cannot exclude that unreliable rewrites are simply more out-of-distribution and would degrade any task, not veracity specifically; separating that needs a same-articles control task, which they name as the most important future experiment.
30. **Limitations identified by the extractor:** The veracity-specific reading is therefore unproven on the paper own terms; the practical warning survives either explanation, but the mechanism claim does not. Single rewrite generator; small PolitiFact cell; no per-class confusion matrix in the text read, so below-chance behaviour could be one-sided error rather than inversion; partial read.
31. **Funding and conflicts of interest:** Not reported in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Some concerns: nine model-dataset pairs are stated, but abstract-level reporting only in this pass. (b) Missing data — Cannot tell. (c) Measurement — Some concerns: ECE binning detail not read; below-chance claim rests on interval bounds as summarised. (d) Leakage — Low to some concerns: zero-shot setting as stated. (e) Deviations — High concern for the specificity claim only, by the authors own stated missing control; the descriptive calibration result is not affected in the same way.
34. **Overall quality judgement:** Some concerns for its own descriptive claims; High concern for any veracity-specific mechanism claim, per field 37.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** Text-only fake-news benchmarks with zero-shot LLM detectors share no dataset, split, metric set, or decision rule with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** Board pass (chair, 2026-11-29): proponent case (consistent pattern across three families and three datasets, non-overlapping reliable versus unreliable style ranges, late-layer correction located by a stated method) against the skeptic case (the authors own missing OOD control means the effect may be task-general, single rewrite generator, partial read). Outcome: Background only, partial extraction declared, and the specificity claim is quarantined: only the descriptive result (style rewriting breaks calibration, concentrated in sensational style) is recorded as settled. Scoped rule recorded: calibration is reported per input-style stratum on validation, never only pooled, before confidence is used to gate any decision.
