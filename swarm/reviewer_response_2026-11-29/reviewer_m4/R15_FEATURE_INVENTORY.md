# R15 feature inventory: the October frozen-feature files, 2026-11-29

Revision resolution plan, M4 open sub-item R15. The external
review asserts that the October transfer probe's frozen-feature
arrays survive in a local working folder, at these paths and
byte counts (quoted verbatim from the review):

- `data/processed/protocol/ncp_transfer_probe_v1/full/features.f32`,
  181,739,520 B
- `data/processed/protocol/ncp_transfer_probe_v1/pilot/features.f32`,
  27,895,680 B
- `data/processed/protocol/ncp_transfer_probe_v1/verite/features.f32`,
  1,538,160 B

with layout 576 pooled features plus 4 decision features per
row (580 float32 values), and an index of 71,072 train rows
plus 7,264 test rows for the full run.

## Verdict: not found on this VM

The arrays are not on this machine. Searches run 2026-11-29:

- `find /home/hatch -name 'features.f32'`: no results.
- `find /home/hatch -name '*.f32'`: no results. There is no
  float32 array file of any name anywhere under the home
  directory.
- `find /home/hatch -type d -name 'ncp_transfer_probe_v1'`:
  no results. The protocol directories that do exist here are
  `misinfo_run/data/processed/protocol/` (laya_vision_validation_v1,
  mmfakebench_val_grouped_split_v1, text_baseline_v1) and
  `misinfo_run/mainrun_artifacts/data/processed/protocol/`
  (newsclippings_finetune_v1), with copies under rehearsal_slice
  and mainrun_stage; none is the transfer probe.
- A root-wide `find / -name 'features.f32'` excluding /proc and
  /sys: no results. The file does not exist anywhere on this
  VM's filesystem.

## What the claim's arithmetic does and does not establish

The byte counts are internally consistent with the claimed
layout and index, verified here: (71,072 + 7,264) rows at 580
float32 values is 181,739,520 B exactly; 12,024 pilot rows is
27,895,680 B; 663 VERITE rows is 1,538,160 B. The study's own
surviving summary (`data_summaries/full_probe.json` in the
repository) records the same row counts: train 71,072, test
7,264, validation 7,024, VERITE 663. So the review's counts
describe the real October run. Consistency of counts is not
presence of files: on this VM the arrays themselves, and any
index file that would bind rows to items, do not survive.

## Where the files were, per the study's own record

The October full report's reproduce section
(`reports/transfer_probe/FULL_REPORT_ncp_transfer_probe_v1_2026-10-25.md`)
gives the working folder as a macOS path,
`/Users/rafiulhaider/Documents/windmill/`, with the run
directories `data/processed/protocol/ncp_transfer_probe_v1/pilot`,
`.../full`, and `.../verite` beneath it, matching the review's
claimed paths. That folder is on the owner's Mac, not on this
VM. Whether the arrays still exist there cannot be checked from
this VM; their location is therefore unresolved from here, and
the resolution is a check on that machine, not a search here.

## What survives on this VM instead

- `data_summaries/full_probe.json` and `pilot_probe.json`
  (repository): the machine-readable run summaries, including
  the test AUC 0.5983474566506239 at the selected lambda 0.001,
  the row counts above, an integrity gate recording 7,024
  validation rows checked against reference rows with 0
  unmatched, and source fingerprints: sha256 of
  `train_probe.py` (d71770dc...) and `score_probe_full.py`
  (d2a548f9...) as recorded at run time.
- `reports/transfer_probe/`: the pre-declared protocol
  (2026-10-25), the pilot report, and the full report.

## Consequence for E3 and the probe's grade

Row order and label mapping cannot be proven from this VM:
neither the feature arrays nor an index file survives here, so
the October probe's 0.598 stays at its recorded grade on this
machine, a pre-declared protocol with a stored machine-readable
summary, standing as a prior and not a recomputation. If the
arrays are confirmed on the Mac folder named above, the
recovery is recorded as a recovery, and E3's fresh
featurization is read against it; nothing in E3 may silently
substitute the October features unless its registered
representation and provenance match them.

## Checker

Checker: this agent run (Muse subagent, LAYA reviewer-response
desk pass, M4 feature-inventory job), 2026-11-29. Type: AI
check. Checked: the four filesystem searches above with their
exact scopes; the byte-count arithmetic against the claimed
layout and index; the surviving summary's row counts and
fingerprints; the October report's reproduce path. Artifact
signed off: reviewer_m4/R15_FEATURE_INVENTORY.md.
