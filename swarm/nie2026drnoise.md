# Extraction — DRNOISE: Benchmarking Deep Research Agents in Misleading Evidence Environments (protocol v1.1, §4.2)

1. **Study ID:** Nie2026drnoise
2. **Report ID and linked reports:** arXiv:2607.17291v2 (submitted 19 Jul 2026, revised 11 Oct 2026). Abstract page read in full 2026-11-28; body not read in this pass. v2 is the main source.
3. **Authors:** Jun Nie, Zhiqin Yang, Zhenheng Tang, Yonggang Zhang, Xiaowen Chu, Xinmei Tian, Bo Han.
4. **Year:** 2026 (v2).
5. **Title:** DRNOISE: Benchmarking Deep Research Agents in Misleading Evidence Environments
6. **Venue and publication type:** arXiv preprint, v2, posted before peer review.
7. **DOI or arXiv ID and link:** arXiv:2607.17291; https://arxiv.org/abs/2607.17291
8. **Extractor and date:** swarm chair, 2026-11-28 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Fields rest on the abstract only.
11. **Eligibility confirmation:** Meets I1 (original benchmark plus evaluation), I2 (RQ5 evidence retrieval and evidence drift), I3 as background (no LAYA benchmark), I4 (arXiv, 2026), I5 (English), I6 (abstract retrieved; full text available).
12. **Paper role:** Background. Basis: a deep-research-agent benchmark, not a multimodal misinformation benchmark and no LAYA dataset.
13. **Research question or stated aim:** Whether deep research agents preserve sound evidential standards when one ordinary-looking false document offering a direct conflicting answer is seeded into a searchable environment (Abstract).
14. **Method and design:** 100-task benchmark for answer recovery under misleading evidence. Each task has a unique gold answer supported by two corroborating indirect record chains; the paired noisy condition adds one plausible document stating a conflicting answer directly. Ten families of evidence operations. Trace analysis of agent behaviour (Abstract).
15. **System or model described:** Deep research agents in a shared agent framework; model names not given in the abstract. Inputs are searchable records and documents.
16. **Dataset(s) used:** DRNOISE, 100 tasks, created by the authors. No LAYA dataset.
17. **Dataset construction and labelling:** Gold answer per task supported by two corroborating indirect record chains; noisy condition adds one plausible conflicting document (Abstract). Further construction detail not reported in the text read.
18. **Evaluation split:** Paired clean and noisy conditions on the same tasks; split naming not reported in the abstract.
19. **Metrics and metric definitions:** Accuracy on answer recovery, clean versus noisy (Abstract).
20. **Threshold, abstention and decision rule:** No abstention in evaluation as reported in the abstract. Write: No abstention in evaluation (abstract).
21. **Headline results (as reported):** Among models with strong clean-task performance, the single seeded document causes 66 to 88 percentage-point accuracy drops. Generic verification prompts reduce but do not close the gap (Abstract). No per-model values in the abstract.
22. **Source of each headline result:** Abstract (v2) for all statements in field 21.
23. **Calibration results and method:** None reported in the abstract.
24. **Abstention and selective prediction results:** None reported in the abstract.
25. **Evidence retrieval: method and results:** Agents retrieve over a searchable environment containing truthful records plus the seeded false document. Trace finding, named verification inertia: agents often retrieve truthful records yet defer to the answer-like document without checking its claim against the underlying evidence (Abstract). No separate retrieval-quality metric in the abstract.
26. **Key points relevant to LAYA:** (Shown) Retrieving correct evidence does not protect a verdict when the system defers to a direct answer-like document; the failure is at reconciliation, not retrieval (Abstract). (Inference, labelled) For LAYA RQ5, a retrieval ablation that only measures whether evidence was retrieved misses this failure mode; whether retrieved evidence was reconciled against record-level support needs its own accounting. No LAYA number is measured or changed by this paper.
27. **Key points non-relevant but notable:** One seeded document, not a flooded corpus, is enough for the large drops reported; the attack surface is ordinariness, not volume (Abstract).
28. **Authors' stated conclusions:** Reliable deep research requires more than retrieval and citation; it requires active reconciliation of direct claims with record-level evidence (Abstract).
29. **Limitations stated by the authors:** None stated in the abstract beyond the scope of the setting.
30. **Limitations identified by the extractor:** Abstract-only read; per-model numbers, task construction detail and prompt conditions not read; 100 tasks is small, so the 66 to 88 point range cannot be treated as a precise effect size.
31. **Funding and conflicts of interest:** Not reported in the text read.
32. **Code, data and materials availability:** Not stated in the abstract read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Some concerns: range reported without per-model values in this pass. (b) Missing data — Some concerns: failed or abstained tasks not described in the abstract. (c) Measurement — Low concerns for the paired design: clean and noisy conditions differ by one document only, as described. (d) Leakage — Some concerns: contamination of the seeded documents not assessable on an abstract read. (e) Deviations — Some concerns: cannot be assessed on an abstract-only read.
34. **Overall quality judgement:** Some concerns. Supports use as an RQ5 design prior only; no number here is comparable to a LAYA number.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** None found in the text read. Board pass (chair, 2026-11-28): proponent case (clean paired design, one-document intervention, trace-level failure named) against the skeptic case (abstract-only, small task count, agent setting far from LAYA classifiers). Outcome: Background only, partial extraction declared. One scoped rule recorded: retrieval success and evidence reconciliation are separate checks; do not report one as the other.
