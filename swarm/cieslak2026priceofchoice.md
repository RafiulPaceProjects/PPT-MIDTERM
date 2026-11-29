# Extraction — The Price of Choice in Selective Prediction (protocol v1.1, §4.2)

1. **Study ID:** Cieslak2026priceofchoice
2. **Report ID and linked reports:** arXiv:2610.29067v1 (HTML read 2026-11-29, abstract, introduction, audit problem, and main theorem statements read). Single report known.
3. **Authors:** Daniel Cieslak, Andrzej Czyzewski.
4. **Year:** 2026.
5. **Title:** The Price of Choice in Selective Prediction
6. **Venue and publication type:** arXiv preprint.
7. **DOI or arXiv ID and link:** arXiv:2610.29067; https://arxiv.org/html/2610.29067v1
8. **Extractor and date:** swarm chair, 2026-11-29 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract, introduction, problem setup, and headline theorems read; proofs and the full experiment section not read line by line.
11. **Eligibility confirmation:** Meets I1 (original analysis with its own results), I2 (RQ3 abstention and selective prediction), I3 as background (no LAYA benchmark), I4 (arXiv, 2026), I5 (English), I6 (full text retrieved).
12. **Paper role:** Background. Basis: a theory and audit paper about selective classifiers in general, with VLM-judge and frozen-classifier experiments; no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** What does it cost, in audit samples, to refute a vendor claim that some rule from a predeclared menu of acceptance rules meets a coverage and risk contract, and how close is the natural intersection-union test (IUT) to the best valid audit?
14. **Method and design:** The claim is existential over a menu (a threshold, or a union of K score intervals). The audit must rule out every permitted rule at once. The paper proves a minimax sample-size law, a barrier for certificates that never reject while some rule looks feasible on the audit data (empirical-feasibility consistent, EFC), and conditions under which a reference-free audit can do better. Simulations and held-out experiments on VLM judges and frozen classifiers test the hiding behaviour.
15. **System or model described:** No new classifier; an audit procedure (exact IUT with Clopper-Pearson bounds) and a family of comparison certificates.
16. **Dataset(s) used:** Simulations; three contemporary VLM judges in split-specific confidence-gate families; a multi-annotator target (Polaris); frozen image and multimodal classifiers. Sizes as reported in the abstract and introduction.
17. **Dataset construction and labelling:** Not applicable in the LAYA sense; audit samples are score and binary-loss pairs from frozen systems.
18. **Evaluation split:** Contracts selected on audit-A are tested on untouched audit-B in the held-out experiments; that separation is the design point.
19. **Metrics and metric definitions:** Coverage (fraction accepted), selective risk (error among accepted), contract floors (coverage at least kappa, risk at most alpha), and audit sample size needed for a valid refutation at a stated gap.
20. **Threshold, abstention and decision rule:** The acceptance rule itself is the object under audit; a rule is a threshold or a union of K score intervals, predeclared as a menu before the audit sample is seen.
21. **Headline results (as reported):** Minimax audit size for K-interval menus scales as K times (1 minus kappa) over kappa, divided by gamma squared, up to logarithmic factors, and the exact IUT attains it. In simulation with K equals 4, the raw menu cost varies 7.7-fold between coverage 0.5 and 0.95; after the theorem-motivated normalization the endpoints differ by about 5 percent. On three VLM judges, all 60 split-specific confidence-gate families show positive exact-hiding windows, and 28 of 30 contracts chosen on audit-A remain hidden on untouched audit-B; on the cleaner Polaris target hiding is narrower and transfers in 3 of 10 resplits.
22. **Source of each headline result:** Abstract, introduction, and Table 1, as read.
23. **Calibration results and method:** None. This is an audit paper, not a calibration paper.
24. **Abstention and selective prediction results:** The hiding result in field 21 is the selective-prediction result: a contract that looks attainable under a menu on one sample can remain unrefuted on a fresh sample even when no single named rule was ever certified.
25. **Evidence retrieval: method and results:** None. Not a retrieval paper.
26. **Key points relevant to LAYA:** (Shown, in its own setting) An existential claim over a menu of abstention rules is much weaker than a claim about one named rule, and its audit cost grows with menu size and with the abstention odds. (Inference, labelled) For RQ3 this supports a LAYA reporting rule: an abstention result should name the single rule and the split it was selected on, and be audited on an untouched split; a result stated as some threshold in a family meeting a coverage-risk contract carries a hiding window that must be reported, not hidden.
27. **Key points non-relevant but notable:** Validity of the IUT costs nothing (no multiplicity correction), but power does: the price is in sample size, not in the level. Richness is cheap at high coverage floors and expensive at low ones.
28. **Authors' stated conclusions:** Use the exact IUT; budget for the menu with the abstention-odds law; family-level audits matter in practice because individually failing gates can hide through feasible mixtures.
29. **Limitations stated by the authors:** The minimax law holds in a stated small-gap, large-menu regime with an interior risk target; outside that regime the constants and rates are not claimed. Recorded from the theorem conditions in the text read.
30. **Limitations identified by the extractor:** The empirical hiding evidence is on VLM judges and frozen classifiers, not on a misinformation verifier; the transfer to LAYA is by analogy on the audit structure, not by a shared experiment.
31. **Funding and conflicts of interest:** Not reported in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Low concerns for the theory; the empirical families are stated. (b) Missing data — Some concerns: proofs and full experiment detail not read in this pass. (c) Measurement — Low concerns: coverage and risk are defined exactly. (d) Leakage — Low concerns: the audit-A versus audit-B separation is the paper's own control, and it is what produces the hiding result. (e) Deviations — Some concerns: headline rates are regime-conditional, and quoting them without the regime would overstate them.
34. **Overall quality judgement:** Low to some concerns for its own claims; usable as an RQ3 audit-design prior only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric set, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** None found in the text read. The regime conditions on the minimax law (field 29) are a quoting restriction, not a discrepancy. Board pass (chair, 2026-11-29): proponent case (exact definitions, untouched-split audit design, regime stated up front) against the skeptic case (empirical base is judges and frozen classifiers, not verifiers; rates are regime-conditional). Outcome: Background only, partial extraction declared. Scoped rule recorded: abstention claims name one rule and its selection split, and are audited on an untouched split; menu-existential claims report their hiding window.
