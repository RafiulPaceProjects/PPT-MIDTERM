# Strict mode: proof runs, 2026-11-29

Revision resolution plan, M4 piece one (external reviewer item
R09). The defect: `auc_recompute.py` printed FILE ABSENT for a
missing input and still exited 0, so a failed verification read
as a passed one. The repair: a shared preflight
(`swarm/math_audits/strict_check.py`) that a recompute script
calls with its required inputs before loading any of them. With
`--strict` in the arguments, a missing input prints one
machine-readable JSON line with status "unavailable" and the
process exits 2 before any computation. Without `--strict` the
call is a no-op and every script behaves exactly as before; no
computed value changed anywhere.

## What was patched

- `auc_recompute.py`: full treatment. `--strict` as above, plus
  `--data-root PATH` (same relative layout under PATH), plus the
  default inventory mode preserved verbatim, including the FILE
  ABSENT lines and exit 0, for inventory use.
- `tempered_rescoring.py`, `recompute_scoring.py`,
  `mmfb_resim.py`: the same `--strict` preflight over their full
  required-input lists, inserted before the first load.

Assessed and not patched, with reasons:
`swarm/provenance/build_path_manifest.py` records a null hash
for an absent file by design, because absent files are its
subject; failing closed would break the inventory it exists to
produce. The deep-idea experiment scripts (`swarm/exp_a` to
`exp_e`) audit values recorded in their own code and write only
their own outputs; they take no stored-file inputs the pattern
could guard. The fix-execution sweep scripts are test harnesses
over the same stored files whose failures already surface as
exceptions with nonzero exits; the preflight pattern is
recorded here as available to them and was not retrofitted in
this pass.

## Proof runs (outputs in this directory)

1. `auc_recompute.py --strict` on the complete set: exit 0, and
   its output is byte-identical to the recorded
   `auc_recompute_out.txt` (diff clean). Values: Stage A 0.5160,
   scale probe 0.5164, winner validation 0.9302, winner test
   0.8372. (`auc_recompute_proof.txt`)
2. `auc_recompute.py --strict --data-root /tmp/auc_fixture`,
   the fixture being the same layout with the scale-probe input
   removed: exit 2, one JSON line naming the missing file.
   Inventory mode on the same fixture keeps the legacy
   behaviour, exit 0 with the FILE ABSENT line, shown in the
   same file.
3. All three patched scripts under an empty HOME (every input
   missing): each exits 2 with its JSON unavailable line before
   loading anything. (`strict_fail_fixtures.txt`)
4. `mmfb_resim.py --strict` on the complete set: exit 0; the
   output JSON it writes is hash-identical to the recorded
   `mmfb_resim_out.json` (sha256 fba80c2f...).
   (`mmfb_resim_strict_run.txt`)
5. `recompute_scoring.py --strict` on the complete set: ran to
   completion; its `recompute_out.json` (saved here) reproduces
   the recorded reads exactly, including the scale probe
   headline 0.0467 with 274 uncertain, CAL-1 raw ECE 0.1060 and
   tempered 0.3955, MMFakeBench test macro-F1 0.6020, and the
   VERITE held-out accuracies 0.285, 0.320, 0.325, 0.330.
   (`recompute_scoring_strict_run.txt`, `recompute_out.json`)
6. `tempered_rescoring.py --strict`: two results, both saved.
   Against the live tree it passes the preflight and then stops
   at its own control assertion (stageB P0), because the live
   `stageb_calib_fit.json` now carries the adopted raw-equivalent
   thresholds and the script's recorded-row control was written
   against the tempered originals; the identical failure occurs
   without `--strict`, so the patch is not its cause.
   (`tempered_rescoring_live_tree_run.txt`) Against a fixture
   whose two fit files are the preserved originals
   (`stageb_calib_fit.json.orig`, `wiki_calib_fit.json.orig`),
   it exits 0 and its results JSON is hash-identical to the
   recorded `tempered_rescoring_results.json` (sha256
   b01c5f49...). (`tempered_rescoring_orig_fixture_run.txt`)
   The live-tree behaviour is a pre-existing consequence of the
   adopted threshold convention, bridged by the preserved
   originals; it is reported here, not repaired, because
   changing which fit file the script reads would change what
   the script computes.

## Checker

Checker: this agent run (Muse subagent, LAYA reviewer-response
desk pass, M4 verifier job), 2026-11-29. Type: AI check.
Checked: the strict and inventory runs above against the
recorded outputs (diff for the AUC script, sha256 for the two
results JSONs, value-by-value spot reads for recompute_scoring);
the fail-closed fixtures for all four scripts; the unpatched
scripts' input patterns for the assessment above. Artifact
signed off: `swarm/math_audits/strict_check.py`, the four
patched scripts, and this proof directory.
