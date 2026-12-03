# Extraction — Omote2026PostCentric (protocol v1.1, §4.2)

1. **Study ID:** Omote2026PostCentric
2. **Report ID and linked reports:** arXiv:2612.03561v1 (abstract page read 2026-12-03; full text not read). Single report known. Comments on the arXiv page: accepted for presentation at ICICT 2027.
3. **Authors:** Kazumasa Omote, Masahiro Mimura.
4. **Year:** 2026.
5. **Title:** A Post-Centric Authenticity Verification System for Countering Misinformation on Social Media
6. **Venue and publication type:** Preprint (arXiv cs.CR), accepted for presentation at the 10th International Conference on Information and Computer Technologies (ICICT 2027), per the report's comments field.
7. **DOI or arXiv ID and link:** arXiv:2612.03561; https://arxiv.org/abs/2612.03561v1; DOI 10.48550/arXiv.2612.03561 as listed on the abstract page.
8. **Extractor and date:** swarm chair, 2026-12-03 (single extraction, dual extraction fallback declared per protocol sections 3.3 and 4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract only read; method, evaluation detail, and limitations not read.
11. **Eligibility confirmation:** Meets I1 (original system with its own evaluation), I2 only in part, through the provenance side of RQ5 (evidence origin and identity, not retrieval for verification), I3 as background only (no LAYA benchmark, no detection result), I4 (2026), I5 (English), I6 (full text retrievable, abstract read in this run).
12. **Paper role:** Background. Basis: the system verifies who posted content, not whether content is true; it reports no detection or verification accuracy on any benchmark, so no number can sit beside a LAYA number.
13. **Research question or stated aim:** Can the legitimate poster of social media content be verified when malicious users repost, modify, or fabricate content, including content attributed to a public figure?
14. **Method and design:** A post-centric provenance model in which the unit of identification is the combination of platform, poster account, and content. An environment-bound non-fungible token records the association between the legitimate poster and the posting environment in an immutable Provenance Domain. A verifier can find the corresponding token and check the association without knowing the token ID in advance. The system was evaluated on the XDC Network mainnet, a public layer-1 blockchain.
15. **System or model described:** Post-centric authenticity verification system; provenance model plus environment-bound NFT records on the XDC Network; verifier lookup by content association rather than by token ID.
16. **Dataset(s) used:** None named in the abstract read. The evaluation is a live mainnet deployment measurement, not a benchmark dataset.
17. **Dataset construction and labelling:** Not reported in the abstract read. No labelled detection dataset is described.
18. **Evaluation split:** None. No train, dev, or test split applies to the result reported in the abstract.
19. **Metrics and metric definitions:** One metric in the abstract: mean time from sending a lookup request to receiving the result, with one NFT per content hash. No accuracy, F1, or error metric is reported in the abstract read.
20. **Threshold, abstention and decision rule:** Not reported in the abstract read. The verification outcome is an association check (match or no match); no abstention rule is stated.
21. **Headline results (as reported):** Mean lookup time 228 ms on the XDC Network mainnet with one NFT per content hash. No detection or verification accuracy result is reported in the abstract.
22. **Source of each headline result:** Abstract, as read 2026-12-03.
23. **Calibration results and method:** None reported.
24. **Abstention and selective prediction results:** None reported.
25. **Evidence retrieval: method and results:** No retrieval for verdict support. The provenance lookup is the retrieval-like step: a verifier identifies the token associated with a piece of content and checks its recorded poster association, at a reported mean latency of 228 ms.
26. **Key points relevant to LAYA:** (Shown, in its own domain) Poster identity can be treated as a separate, checkable provenance record, keyed by a typed triple of platform, account, and content, instead of being inferred from content. (Inference, labelled as such) LAYA records evidence coverage and completeness but does not record whether the origin identity of an item is checkable; a provenance-identity axis would be a new audit dimension, not a correction to any existing LAYA number.
27. **Key points non-relevant but notable:** Part of the field is moving from judging content to authenticating origin: this system answers "did this account post this" and says nothing about whether the post is true. An authentic post can still be false, so provenance verification and veracity verification solve different halves of the problem and neither substitutes for the other.
28. **Authors' stated conclusions:** The authors propose the system for verifying the legitimate poster of SNS content and report the mainnet lookup latency as the evaluation result in the abstract; no broader conclusion is stated in the text read.
29. **Limitations stated by the authors:** Not stated in the abstract read.
30. **Limitations identified by the extractor:** Abstract-only read; no accuracy evaluation of the verification itself (false accepts, false rejects, coverage of real posts) is reported in the abstract; adoption depends on posters enrolling their posting environment, which the abstract does not address; latency on one chain at one NFT-per-hash setting is the only quantitative result.
31. **Funding and conflicts of interest:** Not reported in the text read.
32. **Code, data and materials availability:** Not reported in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Cannot tell on an abstract read. (b) Missing data — Cannot tell; no count of lookups or failures is given in the abstract. (c) Measurement — Some concerns: a single latency mean with no spread, load, or sample size in the abstract. (d) Leakage — Not applicable to a systems latency measurement. (e) Deviations — Not assessable.
34. **Overall quality judgement:** Cannot fully judge on an abstract read. Supports use as a Background note on provenance and field direction only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No LAYA benchmark is used and the only number (228 ms lookup latency) is a systems measurement that may never sit beside a LAYA detection number. Cited only as a provenance method note adjacent to RQ5 and as field-27 signal.
37. **Discrepancies and unresolved disagreements:** None in the text read. Board pass (chair, 2026-12-03): proponent case (poster provenance is a real, separable check with a typed identity triple, and it marks where part of the field is heading) against the skeptic case (no detection or veracity task, no benchmark, no accuracy result, blockchain systems paper, so E1 wrong-task was argued). Outcome: Background only, partial extraction declared, provenance note adjacent to RQ5. The skeptic point is recorded: this paper settles no LAYA claim and no comparator number, and authenticity of origin must never be reported as evidence of truth.
