# Extraction — An Experimental Study of Hybrid Retrieval, NLI and Open-source LLMs for Scientific Claim Verification (protocol v1.1, §4.2)

1. **Study ID:** Narayanan2026hybridfusion
2. **Report ID and linked reports:** arXiv:2611.03093v2 (v1 submitted 2 Nov 2026, v2 revised 12 Nov 2026; abstract page read 2026-11-28). v2 is the main source.
3. **Authors:** Lakshmi Narayanan P, Narenkarthik K, Naren Kumar C.
4. **Year:** 2026.
5. **Title:** An Experimental Study of Hybrid Retrieval, NLI and Open-source LLMs for Scientific Claim Verification
6. **Venue and publication type:** arXiv preprint, v2.
7. **DOI or arXiv ID and link:** arXiv:2611.03093; https://arxiv.org/abs/2611.03093
8. **Extractor and date:** swarm chair, 2026-11-28 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Fields rest on the abstract as read; detailed tables not read line by line.
11. **Eligibility confirmation:** Meets I1 (original experimental study), I2 (RQ3 abstention by agreement gating, RQ5 evidence retrieval), I3 as background (no LAYA benchmark), I4 (arXiv, 2026), I5 (English), I6 (full text retrieved in part; partial status declared).
12. **Paper role:** Background. Basis: text-only scientific claim verification on SciFact and CliniFact; no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** Whether a conservative fusion rule, labelling a claim Support or Contradict only when an NLI model and an LLM agree and defaulting to Not Enough Evidence otherwise, combines the strengths of both verifiers (Abstract).
14. **Method and design:** A benchmark of 2,035 claims built from SciFact and CliniFact (858 Support, 152 Contradict, 1,025 Not Enough Evidence). The top five sentences per claim are retrieved by a hybrid of semantic and lexical (BM25) retrieval and given to every verifier. A DeBERTa-v3-base-mnli-fever-anli NLI baseline is compared with Llama 3.1 8B, Qwen3 8B, and Mistral 7B, alone and under the agreement fusion rule, with an agreement and error analysis.
15. **System or model described:** Hybrid retrieval plus single-sentence NLI and multi-sentence LLM verifiers, and the agreement-gated fusion of the two.
16. **Dataset(s) used:** SciFact and CliniFact, combined into the authors' 2,035-claim benchmark. No LAYA dataset.
17. **Dataset construction and labelling:** Claim counts by label are given in field 14; construction detail beyond the abstract not read.
18. **Evaluation split:** The constructed benchmark as named; split detail not stated in the text read.
19. **Metrics and metric definitions:** Macro-F1 for the three-way verdict (Support, Contradict, Not Enough Evidence); retrieval comparison of hybrid against semantic-only and lexical-only retrieval.
20. **Threshold, abstention and decision rule:** The fusion rule is the abstention rule: disagreement between the NLI model and the LLM defaults the verdict to Not Enough Evidence, which is scored as a class, not dropped.
21. **Headline results (as reported):** Hybrid retrieval slightly outperforms either method alone. Qwen3 8B macro-F1 0.7937, Llama 3.1 8B 0.7204, Mistral 7B 0.6388, NLI baseline 0.3157. Fusion degrades every LLM, to 0.7392, 0.6730, and 0.5991 respectively, contrary to the authors' hypothesis; the error analysis shows disagreements often overturn correct LLM predictions.
22. **Source of each headline result:** Abstract (arXiv page read 2026-11-28).
23. **Calibration results and method:** None reported in the text read.
24. **Abstention and selective prediction results:** Fields 20 and 21. The Not Enough Evidence default is accounted for in the headline macro-F1, and in this test it cost performance rather than buying accuracy.
25. **Evidence retrieval: method and results:** Hybrid semantic plus BM25 retrieval of the top five sentences, slightly better than either alone; the same retrieved set is given to every verifier, so retrieval is held fixed while the verdict rule varies.
26. **Key points relevant to LAYA:** (Shown, in its own domain) An agreement gate is only as good as the weaker verifier on the decisive cases: gating a strong verifier by a weak one (NLI macro-F1 0.3157) overturned correct verdicts and lowered every fused score. (Inference, labelled) For RQ3, any LAYA agreement or second-verifier gate must report the overturned-correct rate on disagreements, not only the fused headline score.
27. **Key points non-relevant but notable:** The authors report a negative result against their own stated hypothesis, with the disagreement analysis that explains it; the class balance is heavily weighted to Not Enough Evidence (1,025 of 2,035), which shapes what the fusion default does.
28. **Authors' stated conclusions:** Fusion degrades performance, and NLI and LLM disagreements often result in correct LLM predictions being overturned (Abstract).
29. **Limitations stated by the authors:** The fusion hypothesis failing is stated plainly; no further limitations in the abstract as read.
30. **Limitations identified by the extractor:** Single preprint; the gating model is far weaker than the gated models, so the result bounds agreement gating with a weak gate, not agreement gating in general; text-only scientific claims; abstract-level read only.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Low concerns: label counts for the constructed benchmark are reported. (b) Missing data — Low concerns: the abstained class is scored, not dropped. (c) Measurement — Low concerns: macro-F1 over all three classes. (d) Leakage — Not assessable from the text read. (e) Deviations — Low concerns: the deviation from the hypothesis is reported as the result.
34. **Overall quality judgement:** Low to some concerns. A clean negative result with the mechanism shown; supports use as an RQ3 design prior only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** None in the text read. Board pass (chair, 2026-11-28): proponent case (a registered-style hypothesis, a fixed retrieval set, and a disagreement analysis that shows the mechanism) against the skeptic case (the gate was far weaker than the gated models, so the result does not condemn strong-gate designs; text-only task; abstract-level read). Outcome: Background only, partial extraction declared. One scoped rule recorded: an agreement gate must report its overturned-correct rate on disagreements and the gate's own score on the decisive class before any fused number is quoted.
