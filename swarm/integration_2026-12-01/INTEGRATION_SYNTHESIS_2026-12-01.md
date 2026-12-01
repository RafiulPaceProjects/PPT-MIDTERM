# Integration synthesis, 2026-12-01
# Chair's synthesis of the three swarm lanes (lane1 ontology map, lane2 rating
# and positioning, lane3 architecture). Sources are those three files in this
# folder; every number in them is traced to the study files. This document
# adds no new numbers. It states what the three lanes together mean, and what
# Rafiul has to decide.

## The one idea the whole paper now stands on

Each track built a different machine for the same job, and each machine fails
in a different place. The text track reads an article's own words and fails
because confidence does not travel to a new collection. The image track reads
pixels and fails because the configuration that transfers inside one
benchmark family reverses outside it. The combined track reads an image and
caption pair with retrieved evidence and fails because the ranking signal
exists on one benchmark and is absent or inverted on the others.

Lane 3's four axes (evidence kind, decision form, claim form, transfer kind)
are what make this visible: each failure sits on a different axis, so the
failures cannot be averaged away and no one fix touches more than one of
them. Lane 1 showed why the paper needed the axes in the first place: the
tracks use "confidence", "transfer", and "evidence" for three different
things each, so without the axes the three results sections contradict each
other in vocabulary while agreeing in fact.

The paper's claim, in one sentence: a misinformation result is only as
strong as the axis it does not report, so the honest form of a claim is the
ontology row printed beside the number.

## Why LAYA is the novel part, and what kind of novel it is

Lane 2 rated LAYA 6 / 8 / 5. The 8 for novelty and the 6 for soundness are
the same fact seen from two sides: LAYA's model results are mixed and partly
overturned by its own audits, but the audits themselves are the contribution.
No other track, and almost none of the extracted literature, reports what
abstention did to the headline number. LAYA does, on its own best result,
and the result does not survive the restatement. That is the novel part: a
reporting standard (decided fraction, lost-correct, delivered risk, printed
together) plus the instrument that checks it, demonstrated on three
benchmarks and on the paper's own two case studies.

This also settles the poster's shape and the paper's shape with the same
move: the review proves the field does not report the axes; the case studies
show three different axes failing; LAYA is the worked example of reporting
all of them, including where that reporting convicts its own earlier claims.

## What the rating means for the writing order

Lane 2's gaps, reordered by what they block:

1. The dual human check gates the review's census claims. Nothing else
   blocks the review framing itself. The narrowed route (8 census systems,
   one teammate session) is the cheapest fix and should be scheduled first,
   because every other section can be drafted while it waits.
2. E3 and E4 unrun cap LAYA's completeness at 5. They do not block the
   paper: the novel claim is about reporting, and the unrun state is itself
   reportable under the standard (registered, not yet run). They block only
   any ranking-fix claim, which the paper must not make either way.
3. The text track's two soft spots (third-party FakeNewsNet copy, seed
   swing reported from the final run only) are already disclosed in Harika's
   own limits section. In the integrated paper they become evidence for the
   claim-form axis, not weaknesses to hide.

## Decisions that are Rafiul's

1. Paper identity: full review paper with LAYA as the novel part (this
   synthesis assumes his 2026-12-01 direction). The CS 668 draft and the
   SARD paper then become two views of one work: the capstone draft carries
   the three tracks as results sections; the review paper carries them as
   case studies under the taxonomy. One set of numbers, two frames, no
   conflicting claims, as long as both use the lane 2 must-not-carry list.
2. The AI-use disclosure wording in the SARD paper is still a placeholder.
   It is now the oldest unmade decision on the SARD path.
3. Poster size is still an assumption (48x36 in). The poster frame from the
   research lane is size-agnostic in structure, but printing is not.

## What is not in this synthesis

The poster research lane was still running when this was written; its frame
joins this folder when it lands and gets its own commit. E3, E4, and the
Session 1 capture remain where the morning ledger left them: blocked on a
hub session on Rafiul's Chrome, with the reconstruction route for the
membership file verified by hash.
