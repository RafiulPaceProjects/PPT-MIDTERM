# Lane 1: Ontology Map of the Three Tracks
# CS 668 Team 3 combined paper, integration pass 2026-12-01.
# Sources: (T) Harika Etikela, Text Track Methods/Results/Findings after the
# midterm + Text Track References Notes; (I) Ananya Ganni's image track as
# printed in CS668 Technical Draft 2, sections IV-B, IV-D, V, refs [1]-[28];
# (C) Rafiul Haider, LAYA_FINAL_RECORD.md sections 1, 2, 7.
# Every number below is copied from one of those files and tagged with it.
# Plain language. No study file was edited.

## 1. TEXT TRACK (Harika)

- **Unit of analysis.** One news article's text, or one short claim for LIAR.
  Labels are binary: Real or Fake. LIAR's six labels are grouped into two
  (pants-fire, false, barely-true = Fake; half-true, mostly-true, true =
  Real) [T].
- **Evidence kinds.** The words of the article itself, as TF-IDF features for
  the SVM and as tokens for DistilBERT (cut at 256 tokens). Nothing outside
  the item is looked at. LIME and SHAP afterwards name which words drove a
  verdict; the notes state plainly that these explain the model, not what
  makes an article true or false [T].
- **Decision form.** A label, plus a probability of Fake from Platt scaling
  fitted on the WELFake validation set only, with a 0.5 cut-off. The ensemble
  is the mean of the SVM and DistilBERT probabilities. There is no
  abstention: every item gets a label. Disagreement between the two models
  is measured afterwards as a warning sign, but it does not change the
  output [T].
- **What counts as success.** Accuracy on each test set, read against that
  set's own majority-class baseline, plus F1, ECE (15 bins) and Brier score
  for the confidence. Inside WELFake: SVM 97.36%, DistilBERT 99.24%,
  ensemble 99.48%, majority baseline 54.6% [T].
- **Characteristic failure mode.** The model learns the collection, not the
  task. On text from a new source the scores fall to the majority baseline
  or below it: FakeNewsNet 62.21 / 55.87 / 56.10 against a 57.5% baseline,
  LIAR 46.57 / 51.42 / 50.95 against a 55.9% baseline [T]. Confidence fails
  with it: ECE 0.005 to 0.018 on WELFake, 0.23 to 0.43 on the outside sets
  [T]. The words both models lean on are source and style words (Reuters,
  Times, York, said, Breitbart), and removing "reuters" alone costs only
  0.3 points, so the cue is present but not the whole story [T].
- **What "outside" means.** A different collection the model never trained
  on: FakeNewsNet PolitiFact articles and LIAR claims. ISOT looks like an
  outside set but is not one: an exact-match check showed 100% of ISOT
  articles are also in WELFake, so it is reported as an in-collection
  reference only [T].
- **Stated limits.** FakeNewsNet has 426 articles, margin of error about
  5 points; its text is a third-party copy with undocumented cleaning and
  labels not checked against the original PolitiFact ratings; the same
  DistilBERT settings scored 60.6% on it in a first run and 55.9% in the
  final run, and only the final run is reported; overlap checks are exact
  matches only, near-duplicates not measured; the WELFake test set was
  looked at during earlier development, so its scores are preliminary [T].

## 2. IMAGE TRACK (Ananya)

- **Unit of analysis.** One image, real or AI-generated. Labels are binary:
  real or fake. There is no caption and no claim attached to the item [I].
- **Evidence kinds.** The pixels, read three ways in the fusion model: a
  42-dimensional frequency and noise-residual block, CLIP ViT-B/16
  embeddings, and DINOv2-small embeddings, all frozen, behind a small
  trained head. Phase one used a fine-tuned ResNet18 and an
  EfficientNet-B0 on pixels alone [I].
- **Decision form.** A label with an AUC-scored ranking behind it, and in
  the final plan a calibrated per-resolution threshold. No abstention and
  no second question form. The shared output contract (verdict, confidence,
  explanation) is named as work still to be built [I].
- **What counts as success.** AUC against a chance band of 0.500 plus or
  minus about 0.03, and accuracy with 95% ranges over three seeds on the
  home test set. Phase one: ResNet18 on held-out CIFAKE, 95.7% accuracy
  [95.2, 96.2], AUC 0.993 [I]. A 0.2-point EfficientNet gain was rejected
  under a stated decision rule because it did not justify its training
  cost [I].
- **Characteristic failure mode.** The detector learns the generator, not
  fakeness. The same CIFAKE-trained ResNet18 falls to chance or below it
  on seven held-out GenImage generators and a StyleGAN-faces set: ADM
  0.43, BigGAN 0.49, GLIDE 0.58, Midjourney 0.55, SD15 0.81, VQDM 0.51,
  Wukong 0.80, StyleGAN faces 0.46 [I]. Training across seven generators
  recovers +0.35 to +0.42 AUC on held-out generators at 128 to 224px, and
  the gain is carried by the frozen CLIP and DINOv2 features, not the
  frequency block (its removal changes AUC by -0.003 to -0.013) [I]. Then
  the fix itself fails one level up: at 224px, best for held-out GenImage
  generators (0.886), the same fusion detector scores 0.427 on the CIFAKE
  test set, below chance, and 0.615 on StyleGAN faces, while CIFAKE
  prefers 32px (0.818) and faces prefer 64px (0.665). No single resolution
  is good on both kinds of outside data [I].
- **What "outside" means.** Two different things, and the track's main
  finding is that they are not the same: (a) an unseen generator inside
  the same benchmark family, tested by leave-one-generator-out; (b) a
  source entirely outside the benchmark family (CIFAKE test, StyleGAN
  faces). A configuration can win on (a) and lose on (b) [I].
- **Stated limits.** Real and fake images received identical center-crop,
  resize and JPEG treatment at every step, to remove the format shortcuts
  documented in the cited literature; the track's claims hold under that
  one preprocessing protocol. The resolution result is stated as a
  trade-off, not a setting to copy. The conclusion lists as still open:
  the shared predict() contract and a reliability caveat keyed to
  external-source performance rather than within-benchmark performance
  [I].

## 3. COMBINED TRACK: LAYA (Rafiul)

- **Unit of analysis.** One image-and-caption pair, with a class label that
  names how the pair is wrong: MMFakeBench has four classes (original,
  textual veracity distortion, visual veracity distortion, mismatch);
  NewsCLIPpings is binary (pristine against falsified pairings); VERITE
  has three (true, miscaptioned, out-of-context) [C]. The item is the
  pairing, not either half alone.
- **Evidence kinds.** In v1, the pair itself, read by a frozen vision
  tower plus a trained head (201M parameters, 114,728,323 trainable). In
  v2, retrieved evidence passages are added by EvidenceGate, a state
  machine (Intake, Route, PairOnly or Retrieve, Judge, Arbitrate, Done).
  Source metadata fields (text_source, image_source) are never fed to the
  model, by rule [C].
- **Decision form.** Two typed question forms carry every verdict: a
  choice question (which label applies) and a noul question (a scalar
  fake-probability screen). An arbitration rule combines them: when the
  two disagree, the item is recorded as uncertain. That is a real
  abstention built into the output. Two accountings are kept throughout:
  headline accuracy counts uncertain items as wrong; accuracy including
  uncertain counts plain label agreement [C].
- **What counts as success.** Pre-registered hypotheses with numeric bars,
  judged with paired resampling intervals. H1: winner beats the zero-shot
  baseline on MMFakeBench test macro-F1 by at least +0.03, interval above
  zero, no class recall down more than 5 points. Result: macro-F1 0.6020
  against baseline 0.2037, delta +0.3983, interval [0.3853, 0.4108], test
  scored exactly once [C]. Floors are explicit: H4 sets a minimum
  per-class recall of 0.25 (met at 0.6129), and a rule using only source
  metadata scores 0.9150 macro-F1 on the tune split, recorded as the
  leakage ceiling and the reason metadata is banned [C].
- **Characteristic failure mode.** The recipe learns falsity that is
  stylistic, carried in how items are made, and does not learn falsity
  that is per-item and factual, whether this caption belongs to this
  image. NewsCLIPpings: fine-tuned arm 0.5104 against the zero-shot
  baseline 0.5141, H2 not met. VERITE transfer: 0.3506 against 0.3467, H3
  not met [C]. The record's own summary: adaptation gains are
  dataset-conditional. A second failure mode lives in the abstention:
  the Stage B evidence headline of +0.2467 died under strict accounting
  because it was an abstention collapse, with falsified detection at zero
  under the registered accounting [C].
- **What "outside" means.** A different benchmark, with no training on it:
  the MMFakeBench winner transferred to VERITE untouched (H3), and a
  dedicated arm trained on NewsCLIPpings pairings. Also inside one
  benchmark: untouched confirmation items the selection never saw, and
  held-out validation predictions never used for fitting. Calibration has
  its own outside: a temperature fitted on the training distribution
  harmed held-out ECE (0.1056 raw against 0.3955 fitted), while a
  split-half fit on the deployment distribution repaired it (0.0994 to
  0.021), so both packs ship at T = 1.0 [C].
- **Stated limits.** The MMFakeBench test set was scored once and stays
  closed. The fact-check-inclusion question is untested, not answered:
  the probe evidence contained zero fact-check passages in all 193
  non-empty evidence sets, so arms P1A and P2A are numerically identical
  [C]. The library rlcd objective's identity against published methods is
  unverified, and the objective claim is scoped to the library as
  implemented. The LoRA rank-32 collapse mechanism is unexplained. Live
  retrieval is not reproducible at a one-day lag (mean Jaccard 0.2161),
  so frozen hashed snapshots are the experiment [C]. The full-split
  NewsCLIPpings run (Amendment 17) is prepared and registered but has
  not run [C].

## 4. OVERLAPS AND CLASHES

**Same word, different thing.**

1. **"Confidence."** Text: a Platt-scaled probability of Fake, judged by
   ECE and Brier against outcomes [T]. Combined: a temperature-scaled
   choice probability whose ECE is the H5 target, plus the noul scalar
   screen, which is a probability used for ranking and arbitration, not
   a calibrated confidence [C]. Image: confidence appears only in the
   planned shared contract (verdict, confidence, explanation), not yet
   implemented; the track's working quantity is AUC, which ranks items
   and says nothing about whether a single verdict's confidence is
   right [I]. One word, three different objects, only two of them
   measured.
2. **"Transfer" / "outside."** Text: a new collection of the same kind of
   item (articles to articles, articles to short claims) [T]. Image: two
   levels that trade off against each other, unseen generator inside the
   family against source outside the family, and the winning setting for
   one loses on the other [I]. Combined: a new benchmark where the label
   itself changes meaning (four classes to three, style-based falsity to
   per-item factual pairing) [C]. The draft's synthesis sentence "each
   track failed in a different way" is true, but the three "outsides"
   are three different tests, so no single transfer number can be shared
   across tracks.
3. **"Evidence."** Text: the article's own words; LIME and SHAP word
   lists are evidence about the model, explicitly not about the article
   [T]. Image: feature blocks extracted from the item itself; nothing is
   fetched from outside [I]. Combined: in v2, evidence means passages
   retrieved from outside the item and handed to the judge, and the
   track's hardest lesson is that this evidence can be empty of the
   thing it was meant to contain (zero fact-check passages in 193 sets)
   [C]. The paper's title asks "what does each kind of evidence tell
   us"; the three tracks give the word three different referents.
4. **"Baseline" and "floor."** Text: the majority-class rate of each test
   set, a floor that moves with the set (54.6%, 57.5%, 55.9%) [T].
   Image: a chance band around AUC 0.500, plus a same-data ResNet18 as
   the comparison model [I]. Combined: the zero-shot version of the same
   model, plus registered bars (H1's +0.03, H4's 0.25 recall floor) and
   a leakage ceiling (0.9150) that a model must stay honest under, not
   a floor it must beat [C]. The draft's closing line "floors and
   ladders continue to be read within a track only" is the right rule;
   this is why.
5. **"Agreement."** Text: agreement between two different models (SVM
   and DistilBERT) is an after-the-fact warning sign; it does not change
   any output, and it fails on LIAR (47.92% agree against 53.77%
   disagree) [T]. Combined: agreement between two question forms inside
   one model is the arbitration rule itself; disagreement changes the
   output to uncertain [C]. Same word, one is a diagnostic, the other
   is a mechanism.

**Label conventions differ.**

- Direction: the text notebook uses 0 = Real, 1 = Fake, and the
  FakeNewsNet copy arrived with the opposite convention (1 = Real,
  0 = Fake) and had to be flipped [T]. The combined track's labels are
  class names, not numbers (original, distortion, mismatch; true,
  miscaptioned, out-of-context) [C]. The image track's labels are
  real/fake per image with no claim attached [I].
- Granularity: text and image are binary. Combined is 4-class, 2-class
  and 3-class depending on the benchmark, so its headline metric is
  macro-F1, which has no counterpart in the other two tracks [C].
- Grouping is a free choice that moves numbers: LIAR's six labels were
  grouped into two by one stated rule, and Harika's limits note a
  different grouping could change the numbers [T]. No other track makes
  a grouping choice, so no other track carries that risk.

**One track's object is another's input.**

- The image track's object, a single image judged real or fake, is half
  of the combined track's item: LAYA never judges an image alone, only
  the pairing, and its VERITE classes (miscaptioned, out-of-context)
  are cases where the image can be entirely real and the pair still
  false [I][C].
- The text track's object, the caption or article text read alone, is
  the other half. LAYA's textual veracity distortion class is a text
  problem, but LAYA reads the text only through the pair [T][C].
- The combined track's v2 output feeds the shared contract the image
  track's conclusion asks for: a verdict with a reliability caveat. The
  image track proposes keying that caveat to external-source
  performance; the text track's agreement signal and the combined
  track's uncertain class are two other candidate caveats, built from
  different objects [I][T][C].
- Shortcut cues appear in all three, at three levels: a single word
  ("reuters", -0.3 points when removed) [T]; a file format (PNG against
  JPEG, removed by identical preprocessing) [I]; and metadata fields
  (0.9150 leakage ceiling, banned outright) [C]. Each track found the
  cue at the level its unit of analysis lets it see.

**Where they agree.**

All three tracks report the same shape of result: a high home score
that does not survive contact with outside data (text 99.48% at home,
below baseline on LIAR [T]; image AUC 0.993 at home, 0.43 to 0.49 on
several unseen generators [I]; combined 0.6020 on the home benchmark,
flat on both other benchmarks [C]). All three also refuse, in their
own way, to read a number across tracks: text reads each set against
its own baseline [T], image separates its two kinds of outside [I],
combined registers its bars per benchmark before running [C]. That
shared discipline, not any shared metric, is what the three ontologies
have in common.
