# Held-out sweep of the short paper, 2026-11-29 (desk pass 3)

The reviewer's updated assessment (2026-11-29, 19:58 ET)
asks that the final paper carry no remaining unqualified
"held-out" claims. This sweep covers
`finals/paper/short/paper.tex` in full: every use of
"held-out", "held out", "unseen", and every test-split or
validation-population claim, each checked against the M1
ledger (`EXPOSURE_LEDGER.md`, same directory; the ledger file
the task brief calls the population ledger). Rule applied:
every validation-population claim must name its population
(mixed full validation, disjoint confirmation, tune,
calibration, or a named frozen carve) or carry its
qualification in the same sentence. Result: 15 instances,
13 pass as written, 2 fixed in this pass. Line numbers are
the paper's lines before this pass's edits.

## Instances

1. Abstract (line 22), test claim. "reaches 0.6020 macro-F1
   on the official MMFakeBench test split, scored exactly
   once by the winner (the split had been read in full a
   month earlier on the pretrained base checkpoint only,
   under a declared diagnostic barred from selection)".
   Population named (official test split); the October
   exposure is qualified in the same sentence. PASS. Ledger
   basis: exposure timeline (the one earlier full read was
   the base checkpoint under a declared diagnostic, barred
   from selection).

2. Protocol (line 56), test and calibration claims. "the
   MMFakeBench test split scored exactly once, by the frozen
   winner, after selection", with the full exposure
   parenthesis; "calibration fitted only on a reserved
   calibration split". Populations named. PASS.

3. Win section (line 81), test claim. "On the official test
   split, scored exactly once by the winner on 9,999 paired
   rows (the split's one earlier full read was the base
   checkpoint under that declared diagnostic)". PASS, as
   instance 1.

4. Win section (line 81), validation claim. FIXED. Before:
   "its validation-to-test accuracy gap (0.7690 against
   0.6130) is consistent with selection on a 105-item tune
   split". The 0.7690 is the winner's accuracy on the full
   1,000-item validation population, whose composition the
   ledger establishes as mixed (490 items trained the
   winner, 105 selected it, 105 fitted the calibration
   temperature, 300 are the disjoint confirmation slice);
   the sentence named no population. After: "its
   full-validation-to-test accuracy gap (0.7690 against
   0.6130)", naming the full validation population, the
   paper's own term for that population elsewhere. The
   baseline's 0.2079 "on validation" later in the same
   sentence reads on the population just named. Ledger
   basis: roster identity section (development 700 plus
   confirmation 300, pairwise overlaps zero) and the CAL-1
   identity recomputation.

5. Calibration paragraph (line 143). "the same fitted
   temperature (T=8.4214) applied to the full validation
   population worsens ECE from 0.1060 to 0.3955. That
   population is mixed, not held out: of its 1,000 items,
   490 trained the winner, 105 selected it, and 105 fitted
   the temperature. On the disjoint confirmation 300, the
   only slice used for none of the three, the same
   comparison reads 0.2143 to 0.2506." Also in the same
   paragraph: "On the reserved calibration split, fitted
   scaling reduces expected calibration error from 0.2664
   to 0.0865", and the split-half repair labelled "fitted
   and evaluated on halves of the same mixed population".
   Every population named. PASS. This paragraph is the
   corrected form of ledger flags 2 to 6.

6. Leakage paragraph (line 145). "reaches accuracy 0.9500
   on the full MMFakeBench validation population".
   Population named. PASS.

7. Probe definition (line 152). "The probe set is 300
   NewsCLIPpings validation items (152 pristine, 148
   falsified), stratified under seed 20261122." Population
   named. PASS. Ledger basis: the probe roster survives
   (`probe_items.jsonl`, validation-split ids), disjoint
   from both NewsCLIPpings training pools at split level by
   the source splits' construction.

8. VERITE four arms (line 216). "a group-aware split froze
   a held-out 200"; "its clean read stays the held-out
   0.330"; "labels agreeing on all 200 held-out items".
   PASS. Ledger basis: VERIFIED AS STATED in the ledger;
   the carve is a true frozen held-out set, disjoint from
   the adapted arm's train and tune side, its roster
   surviving as the item ids in the four arms' held-out
   prediction files, with the full-set inflation disclosed
   in the same paragraph.

9. Table caption (line 220). "VERITE four arms on the
   held-out 200." PASS, same basis as instance 8.

10. Screen section (line 238). "on the MMFakeBench
    confirmation items (300 validation items no screen,
    training run, or calibration had touched) every variant
    fails the registered gain leg". Population named and
    its disjointness stated. PASS. Ledger basis: the
    grouped split of record (development 700, confirmation
    300, no group spanning a partition).

11. Screen section (line 240). "judged once on the same 300
    untouched confirmation items, validation only, the test
    split closed throughout". PASS: "untouched" is bound in
    the same sentence to the confirmation items defined at
    instance 10, and the test split's non-use is stated.

12. Screen section (line 240). FIXED. Before: "The
    NewsCLIPpings and VERITE Phase 3 reads, by contrast,
    came back null or below chance on held-out items, and
    neither dataset's screen wording result survives as a
    deployment." The phrase "held-out items" named no
    population for either dataset. After: "came back null
    or below chance on their held-out evaluation items (the
    300 probe items for NewsCLIPpings; the frozen held-out
    200 for VERITE)". Ledger basis: the ledger's VERITE
    section ("The Phase 3 drill's VERITE read uses the same
    frozen held-out 200, as recorded") and its
    NewsCLIPpings section (the probe population is the 300
    validation items of instance 7); the final record's
    section 4.4 states the NewsCLIPpings Phase 3 read at
    probe n = 300, an evaluation "on items the selection
    never used for fitting the form itself".

13. Warnings, calibration item (line 260). "ECE 0.1060 to
    0.3955 on the full, mixed validation population under a
    calibration-fitted temperature; 0.2143 to 0.2506 on the
    disjoint confirmation slice; 0.0994 to 0.021 under a
    distribution-matched fit on the same population." Every
    population named. PASS.

14. Threats to Validity (line 267). "the four-arm track's
    held-out 200 is a carve under this study's protocol,
    not the published full-set protocol". Qualified in
    place. PASS.

15. Conclusion (line 293), test claim. "0.6020 macro-F1 on
    the official MMFakeBench test (the winner's single
    scoring of the split; its one earlier full read was the
    base checkpoint under a declared diagnostic)".
    Qualified in the same sentence. PASS.

## Terms with no occurrences

"unseen": no occurrence in the paper. "held out" (spaced):
no occurrence outside instance 5's "mixed, not held out",
which names its population in the same sentence. A
full-text search for "held", "unseen", "untouched",
"disjoint", "test set", and "fresh" was run; every hit is
an instance above or a non-population use (items "held
only in memory" in the retrieval incident narrative, line
154, which makes no population claim).

## Outcome

Instances found: 15. Fixed: 2 (instances 4 and 12), both
minimal population-naming edits, no number changed. Passing
as written: 13. After the fixes, no validation-population
claim in the short paper stands without its population named
or its qualification attached. The paper was recompiled with
the workspace TinyTeX after the edits; the build outcome is
recorded in this pass's report and commit.

## Checker

Checker: this agent run (Muse subagent, LAYA reviewer-response
desk pass 3, Job B), 2026-11-29. Type: AI check. Checked:
every instance above against `EXPOSURE_LEDGER.md` (rosters,
the CAL-1 identity, the verified-as-stated list) and, for
instance 12's NewsCLIPpings population, the final record's
section 4.4. Artifact signed off:
reviewer_m1/HELDOUT_SWEEP.md and the two edits in
`finals/paper/short/paper.tex`.
