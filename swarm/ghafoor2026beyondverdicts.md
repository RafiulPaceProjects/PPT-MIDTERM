# Extraction — Beyond Verdicts: A Graph-Based Analysis of Human and LLM Reasoning in Scientific Fact-Checking (protocol v1.1, §4.2)

1. **Study ID:** Ghafoor2026beyondverdicts
2. **Report ID and linked reports:** arXiv:2608.23047 (HTML read 2026-11-28; no other report linked).
3. **Authors:** Abdul Ghafoor, Muhammad Arslan Manzoor, Yufang Hou.
4. **Year:** 2026.
5. **Title:** Beyond Verdicts: A Graph-Based Analysis of Human and LLM Reasoning in Scientific Fact-Checking
6. **Venue and publication type:** arXiv preprint (Interdisciplinary Transformation University Austria).
7. **DOI or arXiv ID and link:** arXiv:2608.23047; https://arxiv.org/html/2608.23047
8. **Extractor and date:** swarm chair, 2026-11-28 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract, introduction and method sections read; full results tables not read line by line.
11. **Eligibility confirmation:** Meets I1 (original framework and evaluation with its own results), I2 (RQ1 typed structured outputs and RQ5 evidence use in fact checking), I3 as background (no LAYA benchmark), I4 (arXiv, 2026), I5 (English), I6 (full text retrieved).
12. **Paper role:** Background. Basis: scientific fact checking on MissciPlus, text only; no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** Whether LLMs reach a fact checking verdict through the same reasoning path as human experts, and whether a divergent path is still grounded, relevant, and sufficient.
14. **Method and design:** Typed reasoning graphs link claim, study context, study findings, fallacy-supporting premises, and fallacy labels. Graphs are decomposed into fallacy-specific sub-graphs, aligned one to one against human references; non-aligned sub-graphs are validated for grounding, relevance, and sufficiency. 84 false claims from MissciPlus; GPT-5, Claude Opus 4.7, and Qwen3-32B across prompt and evidence settings.
15. **System or model described:** No new verdict model. The contribution is an evaluation framework: GPT-5 as graph constructor with verbatim span extraction, and three LLM judges scoring semantic alignment.
16. **Dataset(s) used:** MissciPlus (84 false claims with cited studies). No LAYA dataset.
17. **Dataset construction and labelling:** As reported by MissciPlus; not re-extracted here.
18. **Evaluation split:** The 84-claim evaluation set as reported; no train or tune use described in the text read.
19. **Metrics and metric definitions:** Verdict failure rate, human-aligned reasoning rate at sub-graph level, and validation rates for grounded, relevant, and sufficient non-aligned paths.
20. **Threshold, abstention and decision rule:** Verdict space includes Not Enough Information and No Response; alignment requires same fallacy type plus a semantic similarity score of at least 3 of 5 by majority or median of three judges.
21. **Headline results (as reported):** Even under full-study evidence with the detailed prompt, human-aligned reasoning was a minority: 32.1% for GPT-5, 8.3% for Claude Opus 4.7, and 15.5% for Qwen3-32B. Qwen3-32B had the lowest verdict failure rate; many non-aligned paths were still valid after validation (Abstract; Introduction; Section 4 as cited in the text read).
22. **Source of each headline result:** Abstract and Introduction summary of Section 4, as read 2026-11-28.
23. **Calibration results and method:** None reported.
24. **Abstention and selective prediction results:** None reported as selective prediction; Not Enough Information is a verdict option, not a scored abstention rule.
25. **Evidence retrieval: method and results:** Evidence is the cited study itself, given in prompt and evidence settings; retrieval quality is not measured separately. The measured gap is between verdict correctness and reasoning path quality.
26. **Key points relevant to LAYA:** (Shown, in its own domain) Verdict accuracy overstates reasoning quality: a correct verdict can rest on a path that is ungrounded, irrelevant, or insufficient. (Inference, labelled) For LAYA, a typed verdict alone does not audit the reasoning behind it; a structured path check, even a small one, is a separate evaluation target from the headline score.
27. **Key points non-relevant but notable:** Non-alignment is not automatically error: valid alternative reasoning paths exist and are common, so alignment rate alone would also mislead if read as an accuracy figure.
28. **Authors' stated conclusions:** Such systems should remain explanation aids rather than standalone arbiters, since grounding and sufficiency judgements often need domain expertise (Introduction, as read).
29. **Limitations stated by the authors:** Code and data to be released on acceptance; domain expertise needed for validation, as read. Fuller limitation text not extracted in this partial read.
30. **Limitations identified by the extractor:** Partial read; small set (84 claims, all false, so no true-claim control); text-only scientific claims, no image or multimodal element; graph construction and judging both rely on the evaluated model families.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** To be released on acceptance, per the paper footnote.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Some concerns: all-false claim set. (b) Missing data — Not assessable from the partial read. (c) Measurement — Some concerns: alignment rests on LLM judges from the evaluated families. (d) Leakage — Not assessable. (e) Deviations — Not assessable.
34. **Overall quality judgement:** Some concerns, driven by the small all-false set and the partial read. Supports use as a process-evaluation prior only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** None in the text read. Board pass (chair, 2026-11-28): proponent case (verdict versus reasoning dissociation is a direct warning against reading a typed verdict as an audited verdict) against the skeptic case (84 all-false text claims, judge circularity, partial read). Outcome: Background only, partial extraction declared. Scoped rule recorded: a LAYA verdict score is not a reasoning audit; the two are reported separately.
