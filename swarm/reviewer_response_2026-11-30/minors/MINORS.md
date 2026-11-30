# Second-round minors: disposition, 2026-11-29

One entry per minor in the second-round referee report
(reviews/2026-11-30/REFEREE_REPORT_ROUND2_2026-11-29.md).
Minor 1 (poster PENDING fallback) is handled with the MJ6
poster rebuild and is recorded in the poster build notes and
in mj6/RESULTS.md's companion note in this folder's parent
pass; the rest are here.

## Minor 2: strict mode is now the default. DONE

`swarm/math_audits/strict_check.py` is inverted: the fail-closed
preflight is active unless `--inventory` is passed, which
selects the permissive inventory behaviour the scripts had
before the check existed. `--strict` remains accepted and means
what the default already does. `auc_recompute.py` carried its
own inline copy of the flag logic; it now reads
`strict = "--inventory" not in argv`. `mmfb_resim.py` uses the
shared preflight and its comment is updated.

Fixture proof (`strict_fixture_output.txt` beside this file,
run 2026-11-29):
- auc_recompute.py with a missing data root, default: exit 2
  with the JSON unavailable line. With `--inventory`: exit 0,
  FILE ABSENT lines, the old behaviour.
- mmfb_resim.py with HOME pointed at an empty directory,
  default: exit 2 at the preflight. With `--inventory`: the
  preflight passes and the script proceeds to its loads (and
  fails there, the pre-check behaviour).
- auc_recompute.py on the complete real set, default: exit 0,
  values unchanged (0.5160, 0.5164, 0.9302, 0.8372, all as
  recorded).

## Minor 3: duplicated repaired code. DONE

One canonical copy each, in
`swarm/reviewer_response_2026-11-29/reviewer_m2/`:
LAYA_Colab_Runs_REPAIRED.ipynb (sha256 72c7e767...) and
run_run2_fixed_repaired.py (sha256 37705ec5...). The other
locations (swarm/colab/ for the notebook,
swarm/pod_capture_2026-11-29/ for the runner) held
byte-identical copies, verified by hash before replacement,
and now hold pointer files naming the canonical path and hash.
`check_repaired_copies.py` beside this file verifies the
canonical hashes and that no diverged copy exists anywhere in
the tree; it passes (run 2026-11-29).

## Minor 4: receipt provenance. ADOPTED AS SPEC

The fields the referee names (library commit, torch and
transformers versions, input-file hashes) are in the receipt
spec the MJ3 amendment added to the ranking registration, and
are the study's standing receipt requirement from 2026-11-29.
No stored receipt was rewritten: receipts are records, and a
rewritten receipt would be a falsified one. The MJ3 errata
reconstructs the one quantity (samples seen) the old receipts
could not state.

## Minor 5: the misleading LR docstring. RECORDED, NOT EDITED

The `_train_soft_ce` docstring (study trainer,
`finals/code/laya_trainer.py`, line 298) describes the LR shape
as the "1.0 -> 0.55 -> held shape of train()". The formula both
paths use is f = 0.1 + 0.45 * (1 + cos(pi * progress)), which
decays monotonically from 1.0 at progress 0 to 0.1 at
progress 1; 0.55 is only the midpoint value at progress 0.5,
and nothing is held. Known misdescription, recorded here per
the desk order for this pass; the correct decay is 1.0 to 0.1.
The library's own train() docstring describes the same shape
correctly ("cosine decay to 10%").

## Minor 6: selection uncertainty. DONE, WITH ONE GAP STATED

Sign test for the 6-of-6 ablation claim: two-sided p = 0.03125,
verified by exact computation (`auc_intervals.py` beside this
file), and now printed in the paper's results paragraph beside
the claim. Paired tune interval between the top two
configurations (0.7389 against 0.7187): NOT computable, because
the per-item tune predictions do not survive (the tune reads
are receipt-grade, the same gap E1 exists to close). The paper
now says so beside the margin, with the referee's translation:
the two reads differ by about two items' worth of tune
outcomes on 105 items.

## Minor 7: bibliography. DONE

Duplicates merged: the lowercase arXiv duplicates of the
MMFakeBench, NewsCLIPpings and VERITE entries are removed
(they were cited nowhere; the kept entries absorb their venue
notes). Years fixed: VERITE's journal entry is the
International Journal of Multimedia Information Retrieval,
volume 13, year corrected to 2024; Pineau's JMLR entry year
corrected to 2021 (volume 22); LoRA is now the ICLR 2022
version. Added and cited in the paper: Chow 1970 and Geifman
and El-Yaniv 2017 (abstention section), Hanley and McNeil 1982
and DeLong 1988 (first DeLong interval), Burges 2010
(learning-to-rank, screen ranking paragraph). The yang2023rlcd
entry's note is relabelled with the MJ2 resolution: the
library's objective is not Yang et al.'s method.

## Minor 8: intervals on AUCs. DONE

DeLong intervals computed from the stored per-item files
(`auc_intervals.py`, `auc_intervals_out.json` beside this
file) and printed in the paper:
- NewsCLIPpings trained screen AUC 0.529, interval
  [0.515, 0.542] (7,024 stored validation rows).
- Confirmation screen ranking: W1 0.5744, interval
  [0.503, 0.646]; control 0.4308, interval [0.360, 0.501]
  (stored G12 capture, 300 items; the gap orientation
  reproduces both recorded AUCs to the digit).
- Phase 3 W1 screen AUC 0.8730, interval [0.831, 0.915]
  (stored capture, 300 items).
One AUC carries a stated gap instead of an interval: the tune
screen read of 0.8215, because the surviving per-item capture
reads 0.8193 and does not reproduce the recorded evaluation;
the paper says so beside the number rather than attaching an
interval from a file that reads differently.

## Minor 9: IEEE format. DONE FOR THE SHORT PAPER

Added to the short paper: an IEEEkeywords block; a Data and
Code Availability section; an Acknowledgment section carrying
a marked PLACEHOLDER for the AI tool use disclosure, awaiting
the authors' wording (no disclosure text was invented). The
v0.5.0 items (the double-blind sentence at line 668 against
the printed byline, and the 289-word abstract) are recorded
here as known for the full paper's revision; they are not
fixed tonight, because v0.5.0 is closed and final.

## Minor 10: stale CLAUDE.md state. VERIFIED FIXED AT HEAD

The referee read main at e339a1b. At the current head the
Current state section's unsolved ledger already reads "the
loop test (H-H) is resolved, NOT SUPPORTED in both arms,
verdict filed in the 2026-11-29 pod capture", and the queue
below it marks the pod capture DONE with the same verdicts.
The stale wording was superseded by the same evening's
refresh commits (the poster and desk-pass commits) after the
referee's snapshot. No edit was needed; the consistency the
referee asked for is verified present, line 55 against
line 88 of CLAUDE.md.

Checker: Muse (AI check), 2026-11-29.
