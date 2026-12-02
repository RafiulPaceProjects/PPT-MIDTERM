# CS668 Technical Draft 2.0 — fix sheet
# Prepared 2026-12-01, from the review of CS668_Technical_Draft2_0_y970.pdf
# (7 pages, uploaded by Rafiul 2026-12-01 20:42 ET).
# Each fix is an exact find-and-replace for the draft's source file.
# Nothing here edits the draft itself; apply these in the source and recompile.

## Fix 1 — IV-A: retire the 91.5% figure (the worst problem)

FIND:
In the combined track, source names alone predict 91.5% of MMFakeBench labels

REPLACE WITH:
In the combined track, a rule reading only two MMFakeBench provenance fields
reaches 95.0% accuracy on its own

WHY: 91.5% is an orphaned number. The desk audit found no artifact behind
it, and it was retired in the SARD paper in favour of the verified 0.9500
accuracy form, which IV-C already reports correctly. With both numbers in
one document, a reviewer will ask which is true, and the answer is 95.0%.

## Fix 2 — IV-B: bound the agreement claim to news articles

FIND:
Where the SVM and DistilBERT agree, accuracy is higher and confidence
better calibrated than where they disagree, which is the candidate signal
behind the text track's confidence output in Sec. III-E.

REPLACE WITH:
On the two news collections, where the SVM and DistilBERT agree, accuracy
is higher than where they disagree (WELFake 99.88% against 87.13%;
FakeNewsNet 63.51% against 41.13%), which is the candidate signal behind
the text track's confidence output in Sec. III-E. The signal does not hold
on LIAR (47.92% when they agree, 53.77% when they disagree), where both
models are near chance.

WHY: as written, the claim is false for one of the four test sets. Harika's
own tables show the LIAR reversal. Also cut: "confidence better calibrated
where they agree" is not in her results. Her calibration numbers are per
model (ECE, Brier), not per agreement group, so the clause has no source.

## Fix 3 — III-D: rewrite the combined-track methods paragraph

FIND (the Combined paragraph of III-D):
Combined. A frozen pretrained multimodal model (LAYA-Vision,
576-dimensional features) is first asked the task cold, without any
training, and a small linear helper is then trained on its frozen features.

REPLACE WITH:
Combined. LAYA-Vision, a 201M-parameter typed-decision vision-language
model, answers a native choice question and a binary fake screen in one
forward pass. It is fine-tuned under a pre-registered, receipted protocol
(full encoder-plus-head and low-rank adaptation arms) across MMFakeBench,
NewsCLIPpings, and VERITE; where the two answers disagree on the fake
side, the arbitrated verdict is uncertain. The frozen model asked cold and
the small linear helper trained on its frozen features are the preliminary
baselines reported in Sec. IV-A, not the final system.

WHY: III-D describes the midterm design. IV-C reports the final system.
A reviewer reading methods then results will think two different studies
were pasted together.

ALSO in III-B, FIND:
The analogous additions for the text track (ISOT, LIAR) remain planned
(Sec. V).

REPLACE WITH:
The analogous additions for the text track (ISOT, LIAR) are reported in
Sec. IV-B.

WHY: IV-B reports them as completed results. "Remain planned" contradicts
the paper's own results section.

## Fix 4 — Abstract: rewrite the closing sentences

FIND:
Cross-dataset testing, model explanations and the shared output design
are the remaining work.

REPLACE WITH:
Cross-dataset testing and model explanations are reported for all three
tracks in Sec. IV, and the shared output design is stated as an integration
contract in Sec. III-E. The remaining work is integration: wiring the
three predict() modules into one demonstration application, a short
qualitative error review, and the poster and presentation.

WHY: the abstract says the work is still to do; the body says it is done.
Also replace "reports the first results from each" in the abstract's second
paragraph with "reports the final results from each track" — IV-B and IV-D
are final results, not first ones.

## Fix 5 — Renumber the evaluation protocol section

FIND: the section headed "C. Evaluation protocol" sitting after II-D,
under Section II.

REPLACE WITH: move it to become III-C, between III-B (Data) and III-D
(Track methods), and renumber the cross-references in Sec. III-C (the
guessing-floor and reading-rule references) to III-C.

WHY: the text already calls it III-C ("the reading rule in Sec. III-C",
"the decision rule in Sec. III-C"), but the heading prints as II-C and
Section III currently runs A, B, D, E. One misplaced heading, and every
cross-reference in the paper points at a section number that does not
exist where the reader looks.

## Small items (apply with the fixes above)

- Table III, ResNet18 held-out AUC at 224px: the cell is a dash. Either
  fill it from Ananya's results or say why it is absent (the same-size
  ResNet18 was not run at 224px). A dash in the one table that carries
  the resolution claim invites a reviewer question.
- Reference [28], GenSyn10, arXiv:2607.16283: VERIFIED 2026-12-01 evening
  (arXiv.org/abs/2607.16283v1): the identifier is real — title, authors
  (M. F. K. Khan, S. Anwar, G. M. Hassan), submitted 10 Jul 2026, DOI
  10.48550/arXiv.2607.16283. No change needed; the draft cites it
  correctly. This closed the last open item from the Draft 2.0 review.
- IV-A image blur numbers (AUC 0.995 to 0.77 at sigma = 1) are midterm
  reads; IV-D reports the final blur figures (0.829 to 0.981 with
  augmentation). Add one clause in IV-A, "in the midterm run," so a
  reader does not treat them as two different claims about one run.

## What was verified and needs no change

- IV-B numbers (97.36 / 99.24 / 99.48 on WELFake; 99.60 / 99.94 / 99.97
  on ISOT; 62.2 / 55.9 / 56.1 on FakeNewsNet; 46.6 / 51.4 / 51.0 on LIAR)
  match Harika's final run exactly.
- IV-C numbers (0.602 against 0.204; decided 63.7%; delivered risk
  36.1% [34.98, 37.34]; NewsCLIPpings 0.510 vs 0.514; VERITE 0.351 vs
  0.347; calibration 0.106 to 0.396) match the study record, and the
  delivered risk is correctly NOT claimed as a passed target.
- IV-D numbers (fusion 0.693 / 0.775 / 0.852 / 0.886; gains +0.074 /
  +0.216 / +0.350 / +0.420; external CIFAKE-test 0.427 at 224px, 0.818
  at 32px; faces 0.615 at 224px, 0.665 at 64px) match Ananya's document
  exactly.
- The reference list (37 entries) correctly includes FakeNewsNet,
  LIAR, ISOT, Platt, Brier, Guo, LoRA, Kapoor and Narayanan, and
  Geifman and El-Yaniv.
