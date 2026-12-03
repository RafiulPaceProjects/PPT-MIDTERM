# Extraction — Zhu2026EvidenceAssembly (protocol v1.1, §4.2)

1. **Study ID:** Zhu2026EvidenceAssembly
2. **Report ID and linked reports:** arXiv:2612.01400v1 (abstract page read 2026-12-03; full text not read). Single report known.
3. **Authors:** Genliang Zhu, Ziyuan Wang, Xiaobo Chen, Chu Wang.
4. **Year:** 2026.
5. **Title:** Time-Consistent Evidence Assembly for AI Agents
6. **Venue and publication type:** Preprint only (arXiv cs.AI), as read.
7. **DOI or arXiv ID and link:** arXiv:2612.01400; https://arxiv.org/abs/2612.01400v1
8. **Extractor and date:** swarm chair, 2026-12-03 (single extraction, dual extraction fallback declared per protocol sections 3.3 and 4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract only read; method, tables, and limitations not read.
11. **Eligibility confirmation:** Meets I1 (original system with own results), I2 through RQ5 (evidence assembly and retrieval quality) and RQ1 in part (typed answerability as a separate contract component), I3 as background only (no LAYA benchmark, no comparable split or metric), I4 (2026), I5 (English), I6 (full text retrievable, abstract read in this run).
12. **Paper role:** Background. Basis: domain is business records for AI agents, not misinformation verification, and no number can sit beside a LAYA number.
13. **Research question or stated aim:** Can retrieved records that are each valid still fail to support a common answer, and can a finite evidence contract separate temporal compatibility, typed answerability, and complete citation support?
14. **Method and design:** A finite evidence contract combining valid and knowledge times, source versions, dependencies, atomic groups, and completeness frontiers, with full or targeted acquisition. Two studies: an independently replayed controlled study, and a separate model study with two planners.
15. **System or model described:** Evidence contract and acquisition procedures (full and targeted trusted-metadata acquisition); model study uses two unnamed planners in the abstract.
16. **Dataset(s) used:** Controlled histories: 896 histories and 2,688 queries; frozen holdout 672 queries. Model study: 60 freshly selected histories, 140 pilot and 700 formal requests.
17. **Dataset construction and labelling:** Reference computed from the exact observable payload; unknown candidates preserved symbolically; public question parameters generated independently of hidden answers (abstract).
18. **Evaluation split:** Frozen holdout for the controlled study (abstract). No named benchmark split.
19. **Metrics and metric definitions:** Unsafe scalar answers, exact completion, complete contract matches (abstract; definitions not read in full text).
20. **Threshold, abstention and decision rule:** Not reported in the abstract read. The contract separates answerability from support, which is an abstention-adjacent design, but no abstention rule is stated in the text read.
21. **Headline results (as reported):** Controlled study, frozen holdout: full and targeted acquisition both produce zero unsafe scalar answers in 672 queries and equal 54.8 percent exact completion. Model study: 161 of 700 formal responses achieve complete contract matches; among 288 answerable conditions, 4 satisfy value, type, and every required support obligation. Targeted reads fall from 150 to 29 per planner with equivalent references in all 100 formal planner-root pairs.
22. **Source of each headline result:** Abstract, as read 2026-12-03.
23. **Calibration results and method:** None reported in the abstract read.
24. **Abstention and selective prediction results:** None reported in the abstract read.
25. **Evidence retrieval: method and results:** Retrieval is the subject: temporal compatibility, source versions, dependencies, atomic groups, and completeness frontiers govern whether retrieved records jointly support an answer. Targeted acquisition matches full acquisition on the reported holdout outcomes with far fewer reads (29 vs 150 per planner).
26. **Key points relevant to LAYA:** (Shown, in its own domain) Evidence sufficiency is not only about whether evidence exists: records can be individually valid yet temporally incompatible or jointly incomplete, and a completeness frontier makes that gap explicit. (Inference, labelled as such) For LAYA, whose probe evidence coverage is 64.3 percent, a frontier-style audit could separate items whose evidence is absent from items whose evidence is present but jointly incompatible; whether LAYA artifacts carry the version and time fields such an audit needs is an audit question, not an assumption.
27. **Key points non-relevant but notable:** Acquisition cost and answer safety separate cleanly in this study: targeted acquisition cuts reads by about four fifths with no reported safety loss, while generated answers still rarely satisfy the full contract (4 of 288 answerable conditions).
28. **Authors' stated conclusions:** The findings separate the operational value of evidence acquisition from the additional enforcement required for generated business answers (abstract).
29. **Limitations stated by the authors:** Not stated in the abstract read.
30. **Limitations identified by the extractor:** Abstract-only read; domain is business records, not misinformation; no benchmark, split, or metric that maps to LAYA; planner models unnamed in the abstract.
31. **Funding and conflicts of interest:** Not reported in the text read.
32. **Code, data and materials availability:** Not reported in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Cannot tell on an abstract read. (b) Missing data — Cannot tell. (c) Measurement — Some concerns: contract-match definitions not read. (d) Leakage — The design states public parameters were generated independently of hidden answers, a stated safeguard; full text not checked. (e) Deviations — Not assessable.
34. **Overall quality judgement:** Cannot fully judge on an abstract read. Supports use as a Background method note under RQ5 only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No LAYA benchmark is used and no result may sit beside a LAYA number. Cited only as an RQ5 method note on evidence completeness and temporal compatibility.
37. **Discrepancies and unresolved disagreements:** None in the text read. Board pass (chair, 2026-12-03): proponent case (completeness frontier and temporal compatibility are a concrete RQ5 design LAYA does not currently record, and the targeted-versus-full acquisition result is measured) against the skeptic case (business domain, abstract-only read, no misinformation task, so E1 wrong-task was argued). Outcome: Background only, partial extraction declared, RQ5 method note. The skeptic point is recorded: this paper informs evidence design only and settles no LAYA claim and no comparator number.
