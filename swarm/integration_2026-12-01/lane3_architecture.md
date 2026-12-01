# Integrated Paper Architecture — Lane 3
# CS 668 Capstone, Team 3 (Ganni, Etikela, Haider)
# Built 2026-12-01. Desk work only. One review paper, three tracks as worked
# evidence, LAYA as the novel contribution.

---

## 1. Unified ontology

Four axes. Every system in the paper, ours or reviewed, is described as one
value on each axis. A system that cannot be placed on an axis is placed as
"not specified" rather than forced.

### Axis 1 — Evidence kind: what the decision is allowed to look at
The material the system reads before it decides.
Values: text only; image only; text and image of the same item; the item plus
retrieved outside material (other articles, fact-check passages, reverse
image search results).

### Axis 2 — Decision form: what the system does with the evidence
The shape of the act that produces the output.
Values: direct label (one classifier pass to a verdict); score then threshold
(a graded score cut at a stated point); typed questions (several named
questions answered separately, then combined by a stated rule); loop with
arbitration (repeated passes whose disagreements are settled by a stated
rule, with abstention counted as an outcome).

### Axis 3 — Claim form: what the reported number actually promises
The contract behind the headline result.
Values: in-collection accuracy (test items drawn from the same collection as
training); transfer read (test items from a source the model never trained
on); risk at stated coverage (error measured only on the fraction the system
chose to decide, with the decided fraction printed beside it); ranking read
(an AUC-style measure of whether the score orders true above false, with no
threshold involved).

### Axis 4 — Transfer kind: which boundary the test crosses
The distance between training data and test data.
Values: none (same collection, held-out split); new source, same task (new
publisher, new generator family, new benchmark of the same kind); new task
shape (long articles to short claims, one label scheme to another); outside
the benchmark family (sources that share no construction method with the
training benchmark).

### The three tracks in the ontology

| Track | Evidence kind | Decision form | Claim form | Transfer kind |
|---|---|---|---|---|
| Text (Harika) | text only | score then threshold (Platt-scaled SVM and DistilBERT probabilities, ensemble average, 0.5 cut) | in-collection accuracy on WELFake; transfer reads on FakeNewsNet and LIAR | none on WELFake; new source, same task on FakeNewsNet; new task shape on LIAR (articles to short claims) |
| Image (Ananya) | image only | score then threshold (classifier over frozen CLIP and DINOv2 features plus a frequency block) | ranking read (held-out AUC per generator and per resolution) | none in-split on CIFAKE; new source, same task across GenImage generators; outside the benchmark family on CIFAKE test and StyleGAN faces for the multi-generator model |
| Combined / LAYA (Rafiul) | text and image of the same item, plus retrieved outside material in the evidence arms | typed questions, and loop with arbitration in the abstention restatement | in-collection and transfer reads on three benchmarks; risk at stated coverage in the arbitration restatement (delivered risk 0.3614 at decided fraction 0.6374) | new source, same task across MMFakeBench, NewsCLIPpings, VERITE; no new-task-shape read claimed |

Why this does not distort any track: the text track's calibration work lives
on Axis 3 (its ECE numbers say the claim form "transfer read" was printed
without the confidence behaving as the in-collection claim implied). The
image track's resolution finding lives on Axis 4 (the winning configuration
changes with the transfer kind, which no single-axis description can say).
LAYA's abstention accounting is the only entry that uses the "risk at stated
coverage" claim form, which is exactly the gap the novel part fills.

The reviewed literature places on the same axes without new machinery:
WELFake and FakeNewsNet are evidence sources, not systems. SpotFake and EANN
are text-and-image, direct label, in-collection accuracy, no transfer.
SNIFFER is text-and-image plus retrieved material, direct label,
in-collection. MMD-Agent is text-and-image plus retrieved material, typed
questions in agent form. Ojha et al. and the GenImage benchmark are image
only, ranking reads, new-source transfer. Chow (1970) and Geifman and
El-Yaniv (2017) supply the risk-at-coverage claim form's theory, which the
field cites but rarely reports.

---

## 2. Section architecture (review paper with a novel part)

Working title direction: keep the draft's question form. "Multimodal
Misinformation Detection: What Does Each Kind of Evidence Tell Us?" still
fits, because the ontology makes "kind of evidence" a defined term (Axis 1)
instead of a loose phrase.

**I. Introduction.** The problem, the four-axis ontology stated in one short
table, and the paper's shape: a review organised by the ontology, three
worked case studies (the team's tracks), and one novel contribution (LAYA's
abstention accounting). The big claim (section 3 below) is stated here in
bounded form, with its failures named in the same paragraph.

**II. Review method.** How the literature was collected and read: the
systematic review protocol, the 37-field extraction form, the census of
systems, and the honest limit that the dual human check of the extraction
fields is still owed. This section is what makes the word "review" true
rather than decorative.

**III. The field on four axes (taxonomy and comparison tables).** The main
comparison table sits here: one row per reviewed system, one column per
axis, plus dataset and headline number. A second, smaller table lists which
claim forms the field actually reports, counted from the census, so the
reader can see that risk-at-coverage reporting is rare before LAYA claims
anything about it. Narrative review text is organised by axis, not by
paper, four subsections.

**IV. Case study 1: text.** Harika's track, rewritten as a case study of
the score-then-threshold decision form. WELFake ceiling, FakeNewsNet and
LIAR collapse, calibration gap (ECE 0.005 inside, 0.23 to 0.43 outside),
agreement as a warning signal on news articles only, the Reuters cue present
but not necessary. Ends with the ontology reading: the failure sits on
Axes 3 and 4, not on the model.

**V. Case study 2: image.** Ananya's track as a case study of the ranking
claim form. Single-generator detector at or below chance across generators,
multi-generator frozen-feature recovery of +0.35 to +0.42 AUC, the gain
growing with resolution, and the reversal on outside-family sources
(224px best inside the family, 0.427 on CIFAKE test, small sizes best
outside). Ends with the ontology reading: two transfer kinds on Axis 4
trade off against each other, and a configuration choice is a claim about
which transfer kind matters.

**VI. Case study 3 and novel contribution: LAYA.** Rafiul's track. First
half is a case study on the same footing as IV and V: typed questions on
three benchmarks, the dataset-conditional thesis, ranking as the missing
nature (confirmation AUC 0.8387 on MMFakeBench against 0.47 to 0.54 on
NewsCLIPpings and VERITE, one VERITE class inverted), and the two failed
reads printed as results, not buried (E1 tune macro-F1 0.5013 against both
recorded numbers; D0 permutation AUC 0.5857 under the 0.70 line). Second
half states the novel contribution, bounded: an accounting rule for
abstention claims. A system may claim a risk number only beside its decided
fraction and its lost-correct count, all three printed together, as in the
arbitration restatement (headline 0.4070, decided 0.6374, delivered risk
0.3614). The contribution is the reporting standard plus the instrument
that checks it (the three-leg restatement and its controls), not a new
detector and not a performance lead: MMD-Agent's 0.615 stands above LAYA's
0.6020 on MMFakeBench and is printed in this section.

**VII. Cross-track synthesis.** The big claim (section 3 below), argued
once, from all three case studies together, with the comparison table from
Section III as the literature-side evidence. This is the only section that
could not be written from any one track.

**VIII. Limits and open debts.** Stated plainly: the MMFakeBench test set
is closed and was scored once; the full-val calibration read included
training items and its clean confirmation read is about an eighth of the
recorded harm; the literature dual human check is owed; the feature file
for the race readout is not on the team's machines; LAYA has no internal
retrieval, loop, or memory in its shipped form, so the arbitration results
describe a restatement of its outputs, not a new architecture.

**IX. Conclusion.** One paragraph per axis: what a reader should now ask
of any misinformation detection claim, in ontology terms.

Length plan: review-paper length, roughly 12 to 16 pages in IEEEtran, with
Sections III and VI the longest. The existing 36-page long paper and the
9-page short paper both become sources for this one document, not rivals
to it.

---

## 3. The cross-track synthesis claim

Stated in three sentences:

Across all three tracks, the headline number survived only where the test
crossed no boundary the training never crossed, and each track's failure
was a different axis failing: confidence that did not travel (text),
features whose best configuration reversed across transfer kinds (image),
and ranking that existed on one benchmark and was absent or inverted on
the others (combined). Because the failures are on different axes, no
single fix, more data, a bigger backbone, or a better threshold, addresses
more than one of them, so a misinformation claim is only as strong as the
axis it does not report. The honest form of a claim in this field is
therefore the ontology row itself: evidence kind, decision form, claim
form, and transfer kind printed beside the number, with abstention counted
in the same three numbers (decided fraction, lost-correct, delivered risk)
whenever a system is allowed not to answer.

Bounding notes, so the claim is not overread: the text track's LIAR result
may partly be a task-shape change rather than pure source change, and the
study did not isolate the two. The image track's outside-family reversal
is measured on two external sources only. The combined track's ranking
contrast rests on one clean confirmation read per dataset family, and its
strongest benchmark is also the one its training touched. The claim is
about how results should be reported and read, not a claim that any of
the three systems is good.

---

## 4. Reference integration plan

Decision: one full renumber at freeze, not an appendix and not merged
numbering during drafting.

During drafting (now until freeze): each track keeps its own working list
in its own file, exactly as today. The text track's notes list [18] to
[23] in its own numbering and the combined draft's list [1] to [28] in
its numbering, and both stay untouched while sections are still moving.
Cross-references inside draft text are written by author name and year in
words (for example "Shu et al. 2018"), never by number, so no draft
citation can silently point at the wrong entry when lists merge.

At freeze (one pass, one person, checked twice): build the single IEEE
list in order of first citation in the final section order (I to IX),
which is the IEEE rule. The four text-track additions enter here:
FakeNewsNet (Shu et al. 2018, arXiv:1809.01286), Platt (2000), Brier
(1950), and the scikit-learn SVM documentation. Also entering at freeze
from the combined track's short paper work: Chow (1970), Geifman and
El-Yaniv (2017), DeLong et al. (1988), Hanley and McNeil (1982), and
Burges (1998), which the ontology and the risk-at-coverage sections cite.
Expected final list size is about 37 entries: the draft's 28, plus 4 text
additions, plus 5 methods entries, minus any draft entries no section
ends up citing (uncited entries are dropped at freeze, per IEEE style).

Why not an appendix list per track: IEEE does not run per-section
bibliographies in this format, two lists with overlapping numbers are
exactly the chaos that produced the current clash (the text notes call
FakeNewsNet [18] while the draft's [18] is SNIFFER), and a reviewer reads
one list. Why not renumber now: sections IV to VI are still being
rewritten as case studies, so citation order will change again; a
renumber done twice is two chances to break a citation, a renumber done
once at freeze is one checked pass. The freeze pass ends with a mechanical
check: every in-text number resolves to exactly one entry, every entry is
cited at least once, and the check is run on the compiled PDF text, not
on the source files.

One naming repair to make at freeze, recorded now so it is not lost: the
draft list's entry [28] (GenSyn10) carries an arXiv identifier dated 2026
in a form that should be re-verified against the archive page before the
final list is locked.

---

## 5. What this architecture needs from the other lanes

- From the text lane: Harika's Section IV text can move into the case
  study with light edits only; its numbers already match the ontology
  reading. The four added references are listed in section 4 above.
- From the image lane: Ananya's Tables III and IV become the case study's
  central exhibits unchanged; the per-resolution external-source numbers
  (0.427 CIFAKE, 0.615 faces at 224px; 0.818 and 0.665 at their best
  sizes) must appear in the case study text, not only in her draft's
  prose, because the synthesis claim leans on them.
- From the combined lane: the restatement's three numbers and the E1 and
  D0 failed reads are the novel section's evidence; nothing new needs to
  be run for this paper's structure to stand.
- Open owner decisions this architecture does not settle: the AI-use
  disclosure wording, the poster (Dec 2 print) which still follows the
  older three-numbers design, and whether the SARD Dec 11 submission is
  this review paper or the existing short paper. The architecture assumes
  the review paper is the final submission; if SARD takes the short paper
  instead, Sections I, III, VII and IX still work as the short paper's
  frame with the case studies compressed.
