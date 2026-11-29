# Reporting conventions adopted 2026-11-29

Adopted under the owner's fix order of 2026-11-29 17:52 ET, executing
the convention-type fixes the day's audits proposed (pipeline map
failures 4.1, 5.2, 6.4, 9.1). These bind the study's own reporting
from this date. Each convention names its source.

1. **Probabilities name their path** (failure 4.1; math audit 1's
   citation rule, generalised by the vision teardown). No probability
   from this study is quoted without its path (P1 to P5, per
   swarm_tests/provenance/PATH_MANIFEST.md) and, where a threshold is
   involved, its score variable.

2. **Headline names its denominator** (failure 5.2; math audit 1).
   The word headline in this study means decided-and-correct over
   all items, uncertain scored wrong. At first use in any document,
   the denominator is printed beside the word, and the decided-only
   read is carried beside it.

3. **A ridge is reported as a ridge** (failure 6.4; math audit 2).
   Where a fit's objective is flat over an interval of maximisers,
   the reported value is the interval, not the point the tie-break
   happened to keep. Applies to the Arm W evidence threshold
   (balanced accuracy 0.51 over raw 0.0134 to 0.9951) wherever it is
   cited.

4. **Phase 3 numbers name their score** (failure 9.1; math audit 1).
   Any Phase 3 noul number quoted names its score variable (the
   capture score sigmoid(gap / 2.4617), or the preds file's
   fake_probability column) and its threshold. The two scores give
   alpha at tau of 0.2556 and 0.3889 respectively; an unnamed quote
   is ambiguous between them.

Not adopted here, because they are the owner's or the board's to
decide and remain open: the board's delta-layer package (failures
7.3 and 7.4 replacements), the fit discipline as a gate at fit time
(failures 6.3 and 6.6), the THR_B demotion as a standing rule and
the stated-target registration (failure 6.7), and the quantum rule
as a standing rule (failure 7.1; applied in the corrected gate,
which is registered).
