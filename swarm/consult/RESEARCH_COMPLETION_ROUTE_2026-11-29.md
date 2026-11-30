# Research completion route, 2026-11-29

From the current record to one IEEE-format methods paper, with the
fixes, the experiments in run order, the owner decisions that gate
them, and the working model for the agents that do the grunt work.
Findings this route acts on: `swarm/consult/REVIEW_FINDINGS_2026-11-29.md`.
Nothing here lowers a registered bar or kill condition. Every item
that changes a registered text is marked OWNER and does nothing
until the owner adopts it.

## 0. The verdict, in four lines

1. The win is real: MMFakeBench +0.3983 [0.3853, 0.4109] on 9,999
   paired items, single closed read. Do not spend effort here
   beyond seed variance on validation.
2. The methods claim is not yet a result. Its instrument failed its
   own control, its repairs were fitted after the fact, its outward
   leg is K2-dead by construction, and its third leg has never been
   computed.
3. The scientific question with the most value left is ranking:
   choice-score AUC 0.4723 to 0.5437 on two datasets against 0.8372
   to 0.9302 on one, with a frozen-feature probe at 0.598 that
   nobody has connected to it.
4. Centre of gravity: one paper, "headlines that abstention and
   fitting can manufacture, and a ranking diagnosis that explains
   where they cannot help", built on an instrument validated against
   constructed controls.

## 1. The paper to build

Format: IEEEtran conference, 6 to 8 pages including references.
Base: `finals/paper/short/paper.tex`, already IEEEtran, 8 pages, 216
word abstract, 14 cited keys. The 36-page v0.5.0 (ICLR template,
289 word abstract) stays as the capstone record and is not the
submission.

Contributions, each with the evidence that must exist before it is
written:

| # | Contribution | Evidence required | Exists today |
|---|---|---|---|
| K1 | An abstention-accounting instrument (decided fraction, lost-correct, delivered risk) with a measured operating characteristic | F4 constructed controls; F2 self-restatement | no |
| K2 | Two documented ways a headline is manufactured: abstention collapse (Stage B, Arm W) and fit-space mismatch (tempered rescoring) | record 3.6, 5.3; TEMPERED_RESCORING | yes |
| K3 | Ranking diagnosis: the decision layer cannot create an ordering the scores lack | autopsy section 6; E3 frozen probe; E4 ranking arms | partly |
| K4 | Desk recoverability census: no per-item releases are documented for the frozen eight-system list | ACQUISITION_CENSUS; F10 human verification; acquisition-window results for any obtainability claim | provisional desk check only |

Section plan: I Introduction. II Related work (selective
classification, risk-coverage, calibration, preregistration,
benchmarks). III The instrument and its validation. IV Case study:
one model, three benchmarks, every headline restated. V Ranking:
diagnosis and the matched-control repair. VI Recoverability census.
VII Threats to validity. VIII Conclusion. Data and code availability.
Acknowledgments, with the AI-use disclosure IEEE requires.

## 2. Desk fixes, $0, before December 11

| ID | Fix | Done when | Tier | Gate |
|---|---|---|---|---|
| F1 | Number reconciliation. CAL-1 0.1060, validation AUC 0.9302, receipt-only tune 0.7389 labelled, applied-rule rows labelled in every paper sentence | errata appended (done today for the record and the ranking registration); paper two cites only stored-file values; `finals/paper/tools/verified_numbers.json` sources each value to a manifest file and hash, not to a finding's prose (today it allowlists 0.1056) | worker sweep, lead edit | none |
| F2 | Self-restatement of the MMFakeBench headline: 0.6020 forced choice beside decided fraction 0.6374, lost-correct 2,059, headline 0.4070, and the 1 dropped item of 10,000 disclosed against design-pass part (b) | one table in paper two, numbers from `math_audits/mmfb_resim_out.json` | lead | none |
| F3 | Record K2 as met by construction under Amendment 1 and move the lead as K2 prescribes | owner decision note filed beside DECISION_CONTROL | lead drafts | OWNER |
| F4 | Constructed controls for legs 1 and 2, from stored Stage A and Stage B rows: (a) oracle abstention on the 44 items whose choice label is wrong (lost-correct 0 by construction); (b) random abstention at the matched 44 items, 1,000 draws (expected loss about 22.6); (c) a collapse ladder forcing f = 0.0, 0.1, ..., 1.0 of gold-falsified labels to pristine-and-decided. Report each leg's firing rate across the ladder as an operating characteristic, under both threshold conventions | script plus results JSON beside L0; registered as the instrument's validation protocol before it runs; survival line 2.00 points and leg 2 bar unchanged | analyst | OWNER registers, then desk |
| F5 | Ranking registration repairs (section 4 below) | amendment text filed before any arm trains | lead drafts | OWNER |
| F6 | Intervals on every AUC (DeLong for single reads, paired resampling for differences) and a risk-coverage curve with AURC for every abstaining arm | added to the autopsy tables and paper two | analyst | none |
| F7 | Deep idea made falsifiable: two humans blind-classify the 57 map failures and the mistakes.md entries as name-quantity mismatch or not, against a share fixed before rating | registration filed; rating done by two people | humans | OWNER |
| F8 | Bibliography: add Chow 1970, Geifman and El-Yaniv 2017, El-Yaniv and Wiener 2010, Hanley and McNeil 1982, DeLong et al. 1988, Efron and Tibshirani 1993, Angelopoulos and Bates, Burges et al. 2005, Nosek et al. 2018; merge the duplicate MMFakeBench, NewsCLIPpings and VERITE keys; check the VERITE and Pineau years and the LoRA venue | bib compiles, every added entry verified against its source by a person | worker list, human verify | none |
| F9 | IEEE format: IEEEkeywords block, Method and Results headings, data and code availability statement, acknowledgments with AI-use disclosure, the double-blind sentence removed or the byline removed | short paper compiles clean | lead | none |
| F10 | Extraction dual human check (fields 16 to 25, 33 to 36) for the 8 census systems only | two readers sign the census rows | humans | none |

## 3. GPU sessions, in run order

All on the NRP hub, $0. The MMFakeBench test split stays closed in
every step. Before any run: file the 2026-11-29 pod chain capture
and pull the W1 checkpoint (CLAUDE.md queue).

### Session 1, about 5 hours

| Order | Run | Why first | Time | Registration |
|---|---|---|---|---|
| 1 | E-F: pass-1 re-judge of the 300 probe on this runtime, per-item deviations printed | measures the floor every later bar is judged against | 10 min | registered (DEEP_IDEA E-F) |
| 2 | E1: re-judge the MMFakeBench winner on the 105 tune items, write per-item predictions | settles 0.7389 against 0.6261; the selection claim of paper one rests on it | 5 min | new, OWNER; tune is outside the test closure |
| 3 | D0: k = 4 option-order permutations on the 300 probe, Stage A checkpoint | the registration's own diagnostic; order noise against absence | 15 min | registered |
| 4 | E3: frozen-feature probe at matched items. Featurize the 2,001 ranking-fix items, the 300 probe and the 7,024 validation rows with the frozen base model; fit (i) logistic and (ii) pairwise logistic heads on identical features | decides objective against representation at the linear level, cheaper than three fine-tunes; prior from October: AUC 0.598 at 71,072 items | about 40 min featurize, minutes to fit | new, OWNER, registered before featurizing |
| 5 | E4: ranking arms R1, C1, R2 under the amended registration | the constructive half of the paper | about 3.5 h with validation judging | registered plus F5 amendment |

Reading rule for E3 against E4, fixed now: compare the heads using
the paired AUC-difference interval. If the interval is entirely
above zero, the pairwise objective improves ranking on these frozen
features; if it covers zero, the comparison is inconclusive.
Report both heads' achieved AUC without claiming a representation
ceiling or an upper bound for R1, which fine-tunes the encoder.
E4 and the vision-tower trigger remain as registered.

### Session 2, after December 11

| Run | Purpose | Time | Registration |
|---|---|---|---|
| Route B: two extra seeds of the winner recipe, validation and tune only, per-item files written | seed variance without touching test | about 1 h | draft exists, OWNER |
| Loop test and sufficiency race | already registered; file the verdicts | as registered | registered |
| VERITE ranking arm | the registration's own trigger after E4 lands; fresh group-aware split | about 1 h | to be written in the same shape |
| Similarity audit, VERITE leg first | CLIP similarity reached 0.807 on VERITE in CALM-MM; the cheapest test of whether ranking information exists | one network window | registered, blocked on the encoder download |

VERITE, stated now so it is not discovered later: out-of-context
AUC is inverted (approximate z -2.65 TRANSFER, -2.95 ADAPTED), so the
VERITE question is alignment, not creation. A desk read of per-class
AUC with DeLong intervals on the clean 1,001-row BASE and TRANSFER
reads goes into the VERITE registration as its prior. Any sign flip
is a diagnostic, never a claimed result.

## 4. Ranking registration repairs (OWNER, before E4)

None of these lowers a bar.

1. Gate 1 clause 3, as intended: the interval for AUC(R1) excludes
   0.5.
2. The two unassigned outcomes get names before the run: OBJECTIVE
   EFFECT BELOW LINE (R1 beats C1 with the interval excluding 0, R1
   under 0.70): reported as an objective effect, not a fix.
   RANKING WITHOUT ATTRIBUTION (R1 at or above 0.70, interval
   against C1 covering 0): reported as ranking present, objective
   not isolated.
3. Matched signal: both R1 and C1 train on choice-form records only,
   in class-balanced batches of 4 (2 falsified, 2 pristine, so 4
   cross-class pairs per step for R1); pairs per step are logged.
   C1 sees the identical batch stream.
4. Gate 2 becomes threshold-free: fixed-coverage accuracy at the
   comparator's decided fraction, read under the delta decide rule,
   because a ranking-only score has no anchored 0.5 cut. The leg 2
   worsening line of more than 2 of 300 items stands.
5. Cite the October frozen-feature probe (AUC 0.598) as the prior
   in section 1.

## 5. Owner decisions, in priority order

1. F3: record K2 as met by construction.
2. F5: adopt the ranking repairs.
3. F4: register the constructed-control protocol.
4. E1 and E3: register the tune re-judge and the frozen-feature
   probe.
5. Route B: approve seed variance on validation.
6. Authorship and AI-use disclosure wording for the IEEE paper.

The fix ledger's 12 standing owner-decision items (the delta-layer
package and its parts) can wait until after December 11; none of
them blocks the paper.

## 6. The agent working model

Three tiers, one rule: a worker's report is a draft until the lead
has checked it against the files.

| Tier | Does | Never does |
|---|---|---|
| Lead | decisions, registrations, final prose, reading every worker report | delegates a judgement |
| Analyst | scripts, recomputes, statistics, constructed controls | edits a registered text |
| Worker (small, fast model) | sweeps for numbers and phrases, bibliography and format audits, status boards, tables from JSON, cross-document consistency | writes to the repository; counts as a human reader for F7 or F10 |

Verification rule: the lead re-checks at least two claims per worker
report at file and line before using it, and logs the miss rate.
First use, 2026-11-29: four worker reports (number sweep, IEEE
format audit, citation gaps, registration board), nine claims
re-checked, one false (a claimed wrong path for Amendment 204 in
CLAUDE.md; the file exists at the path CLAUDE.md gives). The miss
was caught before it reached any document.

Standing worker jobs for this route: F1 sweep after every paper
edit; F8 bibliography diff; F9 format check before every build;
the status board refreshed after every GPU session.

## 7. Calendar

| Dates | Work |
|---|---|
| Nov 30 to Dec 2 | owner decisions 1 to 4; F1, F2, F6, F8, F9 at the desk |
| Dec 2 to Dec 4 | GPU session 1; F4 runs on stored rows once registered |
| Dec 5 to Dec 9 | paper two drafted from the short paper; poster built from the same tables |
| Dec 10 | freeze; worker sweep plus lead read-back on every number |
| Dec 11 | SARD |
| Dec 12 onward | session 2; full submission draft with seeds, VERITE and the similarity leg |

## 8. Risks

| Risk | Effect | Mitigation |
|---|---|---|
| E4 lands under 0.70 | no constructive half | E3 sets expectations first; the named middle outcome is still a result |
| F4 shows leg 2 cannot separate benign from harmful abstention | K1 weakens to a reporting standard | report the operating characteristic as the result; that is the honest K1 |
| Hub token still failing | session 1 slips | browser session route per CLAUDE.md; E-F, E1 and D0 need under 30 minutes and go first |
| Per-item files exist only on the working VM | nobody outside can reproduce | hashes are in PATH_MANIFEST; state in the availability statement which files the data licences forbid releasing and how to regenerate them |
