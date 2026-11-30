# Claim map resolution, 2026-11-29 (desk pass 3)

The claim map (`CLAIM_MAP.md`, same directory) closed with two
open flags: one orphan claim (S11) and one pooled claim in two
wordings (S8 in the short paper, R2 in the final record). The
external reviewer's updated assessment of 2026-11-29 (19:58 ET,
main checked at e339a1b) states: "Resolve these before calling
M5 closed." This file resolves both, by documentation only. No
recorded value was edited anywhere in this resolution: the
orphan is resolved by replacement in the paper's wording, the
pooled claim by de-pooling, and the final record carries a
dated erratum appended at its end, its existing lines
unaltered.

## 1. The orphan (S11): resolved by replacement

As stated, the claim was: a metadata rule "reaches 0.9150
macro-F1 on the MMFakeBench tune split", with a companion
figure of 0.8510 macro-F1 on the official test split in the
warnings section. Math audit 1 found no stored variant that
reproduces 0.9150 as macro-F1 (all-validation 0.8974,
development 0.9405, confirmation 0.9059, tune-105 0.9692), so
the figure as stated had no carrying artifact and is retired:
it is to be cited nowhere. Verified in this pass: neither
0.9150 nor 0.8510 appears in `finals/paper/short/paper.tex`.

The replacement, which now stands in the short paper (desk
pass 2, Job 7; `WORDING_DIFF.md` items 18, 19, and 20): a rule
reading only the two provenance fields `text_source` and
`image_source` reaches accuracy 0.9500 on the full MMFakeBench
validation population, and 13 of the 14 source pairs are
label-pure. Exact locations in `finals/paper/short/paper.tex`:

- Abstract: "a metadata leakage warning on MMFakeBench (a rule
  reading only two provenance fields reaches accuracy 0.9500
  on the full validation population)".
- Part I, subsection "Calibration, and a leakage ceiling",
  closing paragraph: "a rule that reads only the two
  provenance fields text_source and image_source reaches
  accuracy 0.9500 on the full MMFakeBench validation
  population, and 13 of the 14 source pairs are label-pure.
  That metadata leakage is reported as a benchmark warning,
  not a model result".
- Contribution 2 (Warnings for Benchmark Users), item
  "Metadata leakage ceiling.": the same verified form, closing
  "Any MMFakeBench number reported without a metadata ban
  should be read against that leakage."

The verifying entry is `reviewer_m4/BUNDLE_MANIFEST.md`,
Missing entry 22 ("Metadata leakage ceiling 0.9150
macro-F1"), which records that the 0.9150 figure could not be
reproduced from any stored variant while "the all-val rule
accuracy 0.9500 does reproduce". The same verification is
recorded in the claim map itself, row S11. One wording note:
the word "ceiling" survives only as the name of the warning
(the subsection heading and the warning item's title); no
number attaches to it, and the retired figure is the number
as stated, not the warning, whose justification the verified
form carries.

## 2. The pooled claim (S8 / R2): resolved by de-pooling

As flagged, one underlying claim stood in two pooled wordings:
the short paper's thesis sentence, "adaptation gains are
dataset-conditional", spanning three datasets and two claim
kinds (adaptation and transfer) as if it were one measurement;
and the final record's section 7, claim 2, whose closing
sentence carries the same pooled wording. The claim has no
measurement of its own; it is carried jointly by the separate
rows S1, S4, S5, S7, and S15.

The de-pooled wording as it now stands in the short paper
(desk pass 2, Job 7; `WORDING_DIFF.md` items 9, 10, and 11),
quoted exactly:

- Abstract: "The gain is specific to that dataset." The
  dataset-by-dataset reads follow it in the same paragraph
  (NewsCLIPpings null, VERITE transfer near-flat), each on its
  own population and metric.
- Introduction: "The summary the separate results support,
  stated here as a summary and never as a pooled measurement,
  is that adaptation gains are dataset-conditional."
- Conclusion: "Read dataset by dataset and never pooled, the
  adaptation gains in this study are dataset-conditional, and
  the recipe works where misinformation has a style and fails
  where it has only a fact."

On the record side, a dated erratum was appended to
`~/workspace/misinfo_run/LAYA_FINAL_RECORD.md` under a new
"## Errata" section at the end of the file (2026-11-29),
stating that claim 2's closing sentence pooled adaptation and
transfer reads across three datasets in one wording and is
superseded by the de-pooled wording above, with pointers to
this file and to the wording diff. The erratum is append-only;
no existing line of the record was altered, and claim 2's
component reads stand as written.

The claim survives only in this form: a labelled summary of
its separate rows, never a pooled result.

## Counts after resolution

Orphan claims: 0 open (1 resolved by replacement). Pooled
claims: 0 open (1 underlying claim in 2 wordings, resolved by
de-pooling in the paper and by erratum in the record). Both
flags remain visible in `CLAIM_MAP.md` as history, under its
resolution banner. Whether M5 is now closed is the reviewer's
call; this file is the resolution evidence submitted for that
call.

## Checker

Checker: this agent run (Muse subagent, LAYA reviewer-response
desk pass 3, Job A), 2026-11-29. Type: AI check. Checked: the
replacement wording at its three paper locations against
`WORDING_DIFF.md` items 18 to 20 and the current paper text;
the verifying entry against `reviewer_m4/BUNDLE_MANIFEST.md`
entry 22; the de-pooled wording quoted from the current paper
text; the record erratum appended without altering any
existing line (append at end of file only); a full-text search
confirming 0.9150 and 0.8510 no longer appear in the short
paper. Artifact signed off:
reviewer_m5/CLAIM_MAP_RESOLUTION.md.
