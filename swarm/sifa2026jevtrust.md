# Extraction — Sifa2026jevtrust (protocol v1.1, §4.2)

1. **Study ID:** Sifa2026jevtrust
2. **Report ID and linked reports:** arXiv:2612.07552v1 (abstract page read in full 2026-12-15; full text not read this run). Single report known.
3. **Authors:** Rafet Sifa, Rajkumar Ramamurthy, Tobias Deußer, David Berghaus.
4. **Year:** 2026.
5. **Title:** When Can You Trust a Jev Probability? Typed Decision Models as Measurements
6. **Venue and publication type:** Preprint only (arXiv, cs.LG/cs.AI), submitted 4 Dec 2026.
7. **DOI or arXiv ID and link:** arXiv:2612.07552; https://arxiv.org/abs/2612.07552
8. **Extractor and date:** swarm chair, 2026-12-15 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract only; experiments, datasets and numeric tables not read.
11. **Eligibility confirmation:** Meets I1 (original study with own experiments), I2 through RQ1 (typed decision / System One models, Jev named) and RQ4 (calibration), I3 as background only (no LAYA benchmark named in the abstract), I4 (arXiv 2026), I5 (English), I6 (full text retrievable).
12. **Paper role:** Background. Basis: it studies training objectives for typed decision models in general; no NewsCLIPpings, VERITE or MMFakeBench result is reported in the abstract, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** Which supervised fine-tuning and reinforcement learning objectives yield calibrated probabilities from typed decision models such as Jev, so their outputs can be used as measurements (Abstract).
14. **Method and design:** Comparison of training objectives (cross-entropy, correctness-only reward, temperature scaling, Brier-score reward term) and input conditions (annotator disagreement, evidence removed) (Abstract).
15. **System or model described:** Typed decision models that restrict a language model's next-token distribution to declared answers, Jev named as the example (Abstract).
16. **Dataset(s) used:** Not named in the abstract read.
17. **Dataset construction and labelling:** Not reported in the abstract; single-label training is one condition studied.
18. **Evaluation split:** Not named in the abstract read.
19. **Metrics and metric definitions:** Calibration and right/wrong separation of confidence; exact measures not named in the abstract.
20. **Threshold, abstention and decision rule:** No abstention rule reported in the abstract; the studied output is the probability itself.
21. **Headline results (as reported):** Cross-entropy training grows overconfident as it fits labels; rewarding only correct answers puts all probability on one answer; temperature scaling largely fixes calibration in both cases, but after the correctness reward confidence no longer separates right from wrong answers; a Brier-score term in the reward keeps most of that separation. Models trained with a single label per example are hardly less confident where human annotators disagree than on clear inputs, and Jev and other decision models stay confident when evidence is removed from the input (Abstract).
22. **Source of each headline result:** Abstract for all statements in field 21.
23. **Calibration results and method:** See field 21; temperature scaling and a Brier-score reward term are the two calibration interventions studied (Abstract).
24. **Abstention and selective prediction results:** None reported in the abstract. The evidence-removal result is abstention-relevant: confidence does not fall when evidence is removed, so confidence alone cannot gate a decision on such models (Abstract; inference labelled in field 26).
25. **Evidence retrieval: method and results:** No retrieval system is studied; evidence removal is an input ablation (Abstract).
26. **Key points relevant to LAYA:** (Shown) A typed head's probability is a measurement only if calibrated on the collection it is applied to, and calibration method can destroy right/wrong separation even while fixing calibration error (Abstract). (Inference, labelled) Any LAYA use of a typed probability as a gate or a prevalence estimate needs both a calibration check and a separation check on its own split, plus an evidence-removal probe, before the number is trusted. No LAYA number is measured or changed by this paper.
27. **Key points non-relevant but notable:** The paper frames a typed question asked of every record as a probabilistic semantic predicate whose mean estimates prevalence, which makes calibration a population claim, not only a per-item one (Abstract).
28. **Authors' stated conclusions:** The paper concludes with requirements for using typed decisions as measurements and a list of open problems (Abstract).
29. **Limitations stated by the authors:** Not stated in the abstract read beyond the open-problems list.
30. **Limitations identified by the extractor:** Abstract-only read; datasets, splits and numeric effect sizes not read; no misinformation task in the abstract.
31. **Funding and conflicts of interest:** Not reported in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Some concerns: datasets not read. (b) Missing data — Some concerns: not addressed in the abstract. (c) Measurement — Low concerns for the qualitative claims: interventions and failure modes are named plainly. (d) Leakage — Some concerns: splits not read. (e) Deviations — Some concerns: cannot be assessed on an abstract-only read.
34. **Overall quality judgement:** Some concerns. Supports use as an RQ1/RQ4 design prior only; no number here is comparable to a LAYA number.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric or decision rule is shared with any LAYA result in the text read. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** Board pass (chair, 2026-12-15): proponent case (directly on Jev, pre-stated training-objective contrast, honest negative results on disagreement and evidence removal) against the skeptic case (abstract-only, no LAYA benchmark, numeric sizes unread). Outcome: Background only, partial extraction declared. One scoped rule recorded: a typed probability used as a measurement needs a calibration check and a right/wrong separation check on the target collection. No internal numeric discrepancies in the text read.
