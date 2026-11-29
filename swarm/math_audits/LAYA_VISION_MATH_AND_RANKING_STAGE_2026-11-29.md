# LAYA Vision: the model's math, and the ranking stage (2026-11-29)

Owner orders, 2026-11-29: check how the math behind the LAYA Vision model
works, from its own code; check the research on ranking, corpus first;
design the stage where a scalable, realtime ranking algorithm goes into
the model for NewsCLIPpings.

Code read for Part 1: the laya package dev copy at
`rehearsal_slice/laya_dev/laya/` (`vlm.py`, `vlm_train.py`, `common.py`),
the study trainer at `swarm_tests/colab/staging/inputs/code/laya_trainer.py`,
and the study-side scoring scripts in `v2_probe/` named at each claim.
Line numbers are from those files as they stand on this VM. Parameter
counts are math audit 3's, recomputed from the checkpoint's safetensors
header; three of them are re-derived from the code below as a check.

Conventions: plain words, counts before decimals where counts apply,
and paired resampling named as itself wherever intervals appear.

## Part 1. The model's math

### 1.1 The parameter partition

The checkpoint holds 201,161,347 counted parameters; the safetensors
header total is 201,161,350, and the difference of 3 is the temperature
buffer (a registered buffer of three ones, `vlm.py:556`). Hidden size
d = 576 throughout the decision stack, and each image enters as 64
image tokens (the pod probe of 2026-11-29 returned image features of
shape (1, 64, 576)).

| Block | Parameters | Share of total | Trained in the study's runs? |
| --- | --- | --- | --- |
| Vision tower (frozen) | 86,433,024 | 43.0% | No, frozen in every run |
| Text model (encoder) | 99,187,776 | 49.3% | Yes, full arm and LoRA arm |
| Connector (vision to text) | 7,077,888 | 3.5% | Yes |
| Head transformer (2 layers) | 7,977,600 | 4.0% | Yes |
| Scorer | 334,081 | 0.17% | Yes |
| Act head | 149,250 | 0.07% | Yes (only under the rlcd objective) |
| Type embeddings (3 x 576) | 1,728 | 0.001% | Yes |
| Temperature buffer | 3 | 0% | No, a stored setting |

Trainable under the full arm: 114,728,323, which is everything except
the vision tower (the sum of rows 2 to 7; audit 3 verified the total
against the header).

Three counts re-derived from the code as a spot check, at d = 576:

- Scorer (`vlm.py:554`): LayerNorm(576) has 1,152; Linear(576, 576) has
  576 x 576 + 576 = 332,352; Linear(576, 1) has 577. Total 334,081.
  Matches.
- Act head (`vlm.py:555`): its input is d + 4 = 580 (see 1.2);
  Linear(580, 256) has 148,736; Linear(256, 2) has 514. Total 149,250.
  Matches.
- Head transformer: one TransformerEncoderLayer at d = 576 costs
  3,988,800 (attention in-projection 995,328 + 1,728, out-projection
  332,352, feed-forward 1,329,408 + 1,327,680, two norms 2,304); two
  layers give 7,977,600. Matches.

### 1.2 The forward path, stage by stage

One forward pass answers one question about one item. An item's state
is an image plus text (the caption, and in the evidence arms the
caption plus an evidence block). The path:

**Stage 1, image encoding (frozen).** The image is tiled and run
through the vision tower and the connector by the backbone's own
`get_image_features`, and the pooled output is taken
(`vlm.py:578-583`, `_image_features`). The result is 64 vectors of
dimension 576 per image: the image, rewritten in the text model's
own space. In `predict`, the images are encoded once per item and
the features are reused for every question asked about that item
(`vlm.py`, `predict`, the `img_feats` block).

**Stage 2, sequence assembly.** The token sequence is, in order: the
user prefix containing the 64 image tokens per image, the state text
(caption and any evidence), then the question: a type word, the
question instructions, and the option list, one option per line, each
line ending in a newline token (`build_vlm_inputs`, `vlm.py`). Inside
the backbone, the connector's 64 vectors per image take the place of
the image tokens' embeddings, so the text model reads a single
sequence in which the image is a 64-token foreign paragraph written
in its own embedding language.

**Stage 3, the backbone pass (causal).** The text model runs over the
sequence with a causal mask (the default `option_attention="causal"`):
every position sees only what precedes it. The option lines come
last, so an option's readout position has seen the image, the state,
the question, and its own text, but (in the backbone) not the options
listed after it. The study's judging used this default; the
alternative `option_attention="block"` mask exists in the code and
was not the registered setting.

**Stage 4, type embedding and the head transformer.** The backbone's
last hidden states h, shape [batch, sequence, 576], are cast to
float32 and shifted by a learned embedding of the question type:
h + type_emb(qtype), one 576-vector per type (choice = 0, score = 1,
noul = 2; `common.py:11`, `vlm.py:688ff`, `_readout`). The shifted
sequence then passes through the 2-layer head transformer, which is
bidirectional over the sequence (its only mask is the padding mask).
So the features the scorer reads have already been mixed across the
whole sequence by this small transformer, even though the backbone
states underneath them were causal.

**Stage 5, readout and the scorer.** For each option j, the hidden
state at that option's marker position is gathered: the marker is
the newline token that terminates the option's line (the
"terminator" readout). The scorer, one shared network for all three
question types, maps each marker feature to a single number:

    z_j = Scorer(m_j),   Scorer = LayerNorm -> Linear(576,576) -> GELU -> Linear(576,1)

(`vlm.py:554`, applied at `vlm.py:698`). These z_j are the choice
logits: one scalar per option, produced independently per option by
the same network. Padded option slots are filled with -1e4 so they
carry no softmax mass.

**Stage 6, the act head (a side output).** From the option logits'
softmax, four features are computed (top probability, top-1 minus
top-2 gap, entropy normalized by log k, and k/255), joined to the
pooled sequence state (the last real token's hidden state), and the
act head maps the 580-vector to act logits (`vlm.py:701-720`). This
is the library's decide-or-escalate head. It plays no part in the
study's verdicts, which are computed by the study-side scorer
(Part 1.3); it is named here so the partition is complete.

**Where the answer comes from.** `predict` collects each question's
logits, averages them over the option orders it ran (the identity
order only, when n_permutations = 1, as in all registered judging),
divides by a temperature (Part 1.3), and softmaxes. The choice
answer is the argmax option; its reported probabilities are that
softmax (`vlm.py:1131` for the temperature division).

### 1.3 From logits to probabilities: five distinct computations

The study's files do not contain one probability. They contain five
distinct computations that turn logits into probabilities, and
different stored files came from different ones. Naming them is the
point of this section; two of the day's findings (the Phase 3 dispute,
settled by math audit 1 as finding 59ee8705, and the fitted-threshold
misapplication, math audit 2's finding e1332992) were both, at root,
two of these paths being read as one.

**P1, the predict path (judging).** Softmax over the
permutation-averaged logits divided by a temperature:
p = softmax(z_bar / T). The temperature is resolved per question
type, with a per-(type, option-count) bucket checked first
(`_checkpoint_temperature`, `vlm.py`; buckets in `common.py`,
`temp_bucket`). The probe judging scripts load the checkpoint and
then force all per-type temperatures to 1.0 before judging, the
registered probe setting, verified in the first result's provenance
(`v2_probe/judge_pilot.py:107-110`). Files from P1: the probe
prediction files (`preds_stageA_300.jsonl`, `preds_stageB_300.jsonl`,
`preds_scale_probe_300.jsonl`, the Arm W judging files, the VERITE
arm files), and the calib-slice files that fed the Stage B fit
(`calib_stageb.py`, same pattern). In every P1 row, two probabilities
are stored, from two separate questions asked in the same call: the
choice question's softmax (stored as `probabilities`, its argmax as
`predicted_label`) and the noul question's p[1] (stored as
`fake_probability`; Part 1.5).

**P2, the training-side tempered path (MMFakeBench reads).**
`collect_logits` (`vlm_train.py:666`) returns label-order logits per
example, averaged over the orders it ran. `metrics_from`
(`vlm_train.py:766`) then computes p = softmax(logits / T_qtype)
with per-type temperatures fitted on a calibration split by
`fit_temperatures_from` (`vlm_train.py:735`): LBFGS minimizing the
same soft cross-entropy as the training loss, temperature clamped to
[0.1, 10]. The MMFakeBench selection and confirmation choice reads
(the winner's validation and tune reads, the Phase 3 choice reads)
come from this family: probabilities at fitted temperatures, fitted
by likelihood on a reserved split.

**P3, the captured-gap path (the noul drills, Phase 3, G12).**
`drill_capture.py` runs one predict call per item with the noul
variants riding as separate questions at n_permutations = 2, and
captures the pre-temperature, permutation-averaged logits through
predict's `_raw_logits` channel. For each variant it stores the gap
g = z[1] - z[0] between the two noul logits and p_T1 = sigmoid(g)
(`drill_capture.py:111,121`). `drill_score2.py` then fits a
temperature per variant by selection-set NLL on the gaps, outside
predict, and scores p = sigmoid(g / T) (`drill_score2.py:70,261`).
The Phase 3 frozen point is this path with T = 2.4617 and decision
threshold tau = 0.65, frozen in `frozen_phase3.json` before judging
(math audit 1, variable table). Files from P3: the capture files
(`capture_val_S.jsonl` and siblings), the Phase 3 noul eval, the G12
confirmation screen reads.

**P4, the re-tempering path (noul AUC and ECE reporting).**
`score_noul.py` takes a stored P1 `fake_probability`, inverts it to
a logit, divides by a fitted temperature, and sigmoids it back
(its docstring, lines 5-7: "p -> logit -> /T -> sigmoid"), then
computes AUC and ECE on the result. The temperatures it applies
come from the fit file described in P5. Files from P4: the stored
noul AUC and ECE reports for the probe arms.

**P5, the fit-space threshold path (Stage B and Arm W verdicts).**
`fit_calib.py` fits, per input form, a temperature by NLL on the
calib slice and then a decision threshold: the threshold is chosen
to maximize balanced accuracy over the tempered values
apply_temp(p, T) = sigmoid(logit(p) / T) (`fit_calib.py:21-24,45`).
The stored thresholds (Stage B 0.5456 pair-only, 0.52 evidence; Arm W
0.5849, 0.2981) therefore live in tempered space. The study-side
verdict, however, compares the raw P1 probability against the stored
number directly (`audit_scorer.py:31-39`: uncertain when the choice
label and (fake_probability >= thr) disagree). The tempered
rescoring of 2026-11-29 computed the raw-space equivalents of the
fitted rules (Stage B 0.5015 / 0.5006; Arm W 0.8483 / 0.0134) and
restated every affected read. P5 is the one path of the five that is
not a probability computation but a space mismatch between two of
them, and it is listed here because its outputs were read as
probabilities for a week.

Summary of the inventory: five computations, three temperature
sources (forced 1.0 at judging, LBFGS likelihood fits, NLL grid fits
on gaps), and no stored file that names its own path. Paper two's
citation rule, already stated by math audit 1 for Phase 3, applies
to all of them: every quoted probability names its path.

### 1.4 What soft_ce optimizes, term by term

The winning recipe's objective is soft cross-entropy alone,
implemented in the study trainer (`laya_trainer.py:353`) using the
cross-entropy term of the library's `vlm_loss` verbatim
(`vlm_train.py:186`). For one item with option logits z, target
distribution t over the options, and mask over the real options:

    loss_item = - sum_c t_c * log softmax(z)_c
    loss      = mean over the batch of loss_item

Term by term:

- `logits.masked_fill(~mask, -1e4)`: options that are padding for
  this item are set to -1e4 before the softmax, so they receive
  probability zero and contribute nothing.
- `log_softmax(z)_c = z_c - logsumexp(z)`: each option's logit is
  measured against the item's own options only. The softmax is
  inside the item; no other item appears.
- `t_c`: the record's target distribution over the options, a
  one-hot at the gold label unless the record carries its own soft
  target, which is then normalized (`vlm_train.py:555-558`,
  `jsonl_example`).
- `- sum_c t_c log p_c`: the cross-entropy H(t, p), equal to
  KL(t || p) + H(t). With a one-hot target it is -log p_gold: the
  negative log probability the item's own distribution puts on its
  gold option.
- `.mean()`: the batch loss is the plain average of the per-item
  losses. Items do not interact in the loss at all.

Around the loss, the recipe as implemented in `_train_soft_ce`
(`laya_trainer.py:291-369`): AdamW with weight decay 0.01, two
learning-rate groups (encoder 1e-5, head 1e-3 in the winner and W1
recipes), a cosine-shaped multiplier f = 0.1 + 0.45 * (1 + cos(pi *
progress)) that carries the rates from 1.0 through 0.55 to 0.10 of
their base values (the schedule math audit 3 verified), gradient
clipping at norm 1.0, bf16 autocast on CUDA.

The library's native objective, rlcd, is the same CE term (weight
1.0) plus a policy-gradient term: Gaussian noise (sigma 0.3) is
added to detached copies of the logits in groups of 4, the noisy
distributions are scored by a proper scoring rule reward (log score
plus 0.75 times the spherical score, minus the ranked probability
score for score-type questions; `common.py:194`, `proper_reward`),
and the standardized advantage multiplies a Gaussian log-density so
the logits are pulled toward the noise draws that scored well
(`vlm_train.py:165-196`). The grid compared the two and soft_ce won
every matched pair (knob inventory, from the run records); the
winner, the scale probe, and the W1 retrain are all soft_ce models.
Everything below about ranking applies to both objectives, because
the added rlcd term is also a sum of per-item terms: its reward for
an item is computed from that item's distribution and target alone.

### 1.5 Where the noul screen's P(Fake) comes from

The screen is not a separate model or a separate head. It is a
second question asked in the same predict call as the choice
question, of type "noul" (type index 2), with two options whose
criteria are named "false" and "true": false means the item's native
label is original or pristine, true means it denotes a distortion or
incorrect pairing (the question texts are in
`v2_probe/judge_pilot.py`, V1_FAKE and ATT_FAKE). The question runs
through the identical path as any other: its own sequence, its own
two marker features, the same scorer, producing two logits
z_false and z_true.

The stored `fake_probability` is that question's reported "noul"
value, p[1] of its softmax (`vlm.py:1157`; stored by
`judge_pilot.py:78`). At the registered judging temperature of 1.0,
a two-option softmax is a sigmoid of the gap:

    fake_probability = sigmoid(z_true - z_false)   (at T = 1)

Three consequences worth stating plainly. First, the screen and the
choice verdict are two different questions with two different
prompts, not two readings of one distribution; the study's uncertain
mark is exactly the event that they disagree across a threshold
(Part 1.3, P5). Second, the screen's probability inherits the
choice scorer's training in full: the noul question was part of the
training records' question forms, so P(Fake) is a trained readout,
not a probe fitted afterwards. Third, any temperature applied to
the screen after judging (P3's gap fits, P4's re-tempering) acts on
the gap z_true - z_false, because at T = 1 the probability and the
gap carry the same information, sigmoid being one-to-one.

### 1.6 The precise reason the choice scores can fail to rank

AUC, the autopsy's quantity, is a pairwise statistic: over all
(falsified, pristine) item pairs, the fraction whose scores are
ordered correctly, AUC = P(s(positive) > s(negative)) with ties at
one half. Ranking is therefore a property of score differences
between items.

soft_ce contains no score difference between items. Its loss is a
sum of per-item terms, and the term for item i is a function of item
i's logits and item i's target only (Part 1.4). Two formal
consequences:

1. **The gradient with respect to any cross-item difference is
   zero.** For items i and j, d(loss)/d(s(i) - s(j)) does not exist
   as a term; the loss cannot distinguish a model that orders i and
   j correctly from one that orders them backwards, except through
   each item's separate fit to its own target.
2. **A constant score is a strong local solution.** On a balanced
   binary read, a model that puts the base rate on every item pays
   NLL = ln 2 = 0.6931 per item. The measured NewsCLIPpings numbers
   sit on that point: the Stage B temperature fit landed at its
   search floor on a calibration NLL of 0.6929, and the trained
   checkpoints' median choice margin across 7,024 validation rows
   is 0.0004 (autopsy). The loss sees a model that has essentially
   converged; the AUC sees a coin flip. Both readings are correct,
   because the two instruments measure different things.

The fairness clause, stated once: cross-entropy is a strictly
proper scoring rule, so at the population optimum, with capacity to
represent the true per-item posteriors and data from the judged
distribution, minimizing it recovers the true posteriors, and true
posteriors rank perfectly. The failure is not that the objective is
wrong. The failure is that ordering is something the objective
induces only as a side effect of per-item fit, and the side effect
is unmonitored and unguaranteed: it happened on MMFakeBench (winner
macro one-vs-rest AUC 0.9303 validation, 0.8372 test) and it did not
happen on NewsCLIPpings (0.5160 to 0.5437 across every read) or
VERITE (0.4723 to 0.5114, the out-of-context class ordering under
chance in all four arms). A pairwise logistic loss differs in
exactly the missing term: at a tied pair its loss is log 2 and its
gradient with respect to the score difference is -0.5, the largest
it ever takes, and it falls toward zero only as the ordering
becomes confidently right. Under soft_ce the same tied pair is
invisible. That is the whole mathematical content of the missing
nature, and it is what the registered fix (Part 3) is built to
supply.

## Part 2. The ranking research, corpus first

The corpus is the study's 152 extractions (`extractions/`, 37-field
form) plus the study's own design files. Searched terms: pairwise,
listwise, RankNet, learning to rank, contrastive, Bradley, triplet,
preference model, AUC, ranking, hard negative, out-of-context.

### 2.1 What the corpus already holds

**Pairwise training, one paper, from alignment. RLCD (ICLR 2024,**
**arXiv:2307.12950).** Preference pairs are created by construction
(two contrasting prompts, the encouraged output is the preferred
one), a preference model is trained on the pairs, and the policy is
then RL-finetuned against it. It is the corpus's only true
pairwise-training paper, and its transferable lesson is the pair
construction: labels by construction, no labelling pass over
independent items. NewsCLIPpings has the same property natively
(every caption appears once pristine and once falsified). RLCD is
not a misinformation paper and reports no AUC; it holds the method
shape, not a result.

**Contrastive pair training on the representation. CLIP-IN.** A
symmetric hard-negative contrastive loss over image-text pairs
built from instruction-editing tuples (source image with target
caption and the reverse are the hard negatives), plus long-caption
contrastive training. Reported gains concentrate exactly on
subtle-difference patterns (MMVP +11.9) while generic accuracy
barely moves. This is contrastive training aimed at the encoder,
the upstream relative of a ranking stage: it shapes the space the
scores are read from, it does not train a verdict score's ordering.

**A negative result on pair difficulty. Adaptive Hard Negative**
**Mining (Ayitey 2026, Research Square preprint).** Contrastive
image-text matching where adaptive mining fails because the
candidate sets are uniformly hard: with no difficulty gradient,
reweighting pairs adds nothing and destabilizes the effective
learning rate. A direct design caution for any pair-trained stage,
including the registered fix: which pairs are sampled is a variable
with a known failure mode, and a batch in which every pair is at
the tie point is the uniform-hard case in miniature.

**The dataset's own construction. NewsCLIPpings (Luo et al., EMNLP**
**2021).** The benchmark was built by CLIP-based retrieval with
adversarial CLIP filtering that balances the pristine and falsified
score distributions to a designed 50% ranking baseline for a CLIP
similarity score: the dataset was deliberately constructed so that
the obvious similarity ranking starts at chance. The systems it
benchmarks (CLIP, VisualBERT) are classifiers trained with
classification objectives; ROC curves are reported, no ranking
objective is trained anywhere in the paper. LAYA's chance-level AUC
on this dataset is, in part, the dataset working as designed
against similarity-style scores; the question the registered fix
asks is whether a trained verdict score can be made to rank where
the constructed baseline cannot.

**Consistency as an ordering axis. MAGIC3.** Pairwise and global
cross-modal consistency modelled at several granularities for
short-video fake news detection. The extraction itself flags the
relevant point (field 23): its global consistency score is an axis
along which error varies smoothly, which is a ranking property, not
a calibration result. Consistency enters as a feature and a routing
signal; no ranking loss is trained.

**The expensive pairwise pattern. Antunes 2026 (NDM).** A pairwise
cross-encoder appears as the equal-compute comparator: it scores a
pair by running both items through one network jointly. It is the
inference pattern a ranking stage must not copy (Part 3.4): one
joint pass per pair does not scale to ranking a set.

**Contrastive estimation, not a ranking loss. Barcelos 2026**
**(latent fact-checking).** Contrastive Activation Addition: paired
truthful and false statements estimate a direction in the residual
stream by difference of means, and the projection onto that
direction is the detection score. Pairs are used to estimate a
direction once, not to train an ordering; text only, no multimodal
test, partial read.

**AUC as a metric, with ranking present in the literature. CALM-MM**
**(calmmm2026) and MERIT.** CALM-MM reports VERITE AUC under its own
protocol (5-fold cross-validation): CLIP zero-shot 0.807, CALM-MM
0.829. MERIT reports ROC-AUC and PR-AUC on MMFakeBench for
threshold robustness (0.777 ROC-AUC, validation). Neither trains a
ranking objective. CALM-MM's line still matters for Part 3: a
similarity-based score ranks VERITE items in the published
literature while LAYA's trained choice scores sit at 0.47 to 0.51
there, which is evidence that ranking information about VERITE
exists in at least one representation, and that LAYA's absence is a
property of its readout and training, not of the dataset alone.
Protocols differ (cross-validation against LAYA's held-out reads),
so the numbers bound a possibility; they are not a comparator.

**Retrieval re-ranking (a different word).** The study's own
`v2_probe/HOW_OTHERS_SOLVED_IT.md` uses "ranking" for evidence
re-ranking by claim-evidence cosine similarity, top-1 kept. That is
ranking of evidence passages inside a pipeline, not learning to
rank verdict scores, and it is the only sense of ranking the OOC
solutions file contains.

### 2.2 What the corpus does not hold

Stated as gaps, after the search above:

- No extraction trains a learning-to-rank objective (pairwise,
  listwise, or a direct AUC surrogate) on verdict scores, for any
  misinformation dataset.
- No extraction reports a ranking-trained readout on NewsCLIPpings
  or VERITE; the pair-consistency literature in the corpus is
  classification-trained (the dataset paper) or consistency-featured
  (MAGIC3).
- The corpus's pairwise work divides into preference alignment
  (RLCD) and representation contrastive (CLIP-IN, Adaptive Hard
  Negative Mining, Contrastive Activation Addition). Neither family
  is a ranking loss over a decision head's scores.
- No extraction studies pair sampling for ranking training on a
  balanced-by-construction pair dataset; the nearest evidence is
  the hard-negative negative result, from a different task.

So the registered fix's objective family is absent from the corpus.
The design in Part 3 therefore argues from the loss mathematics
(Part 1.6) and from the corpus's adjacent evidence, and says so.

### 2.3 The canonical families, for the gaps

Five families cover the design space. For each: the loss in one
line, what it needs at training time, and its inference cost. All
five share the inference property that matters in Part 3: at
inference each item is scored once, alone, and ordering a set is
sorting scalars.

1. **Pairwise logistic (RankNet-style).** Loss per cross-class pair
   (j positive, i negative): softplus(-(s_j - s_i)). Needs: labelled
   items grouped into pairs at training; gold classes suffice, no
   pair annotation. Inference: one score per item. This is the
   registered fix's loss; its expectation over pairs is a smooth
   surrogate of the pairwise 0-1 error whose mean is 1 - AUC, so it
   optimizes a soft version of the autopsy's own quantity.
2. **Margin ranking (hinge).** Loss per pair: max(0, m - (s_j -
   s_i)) for a chosen margin m. Needs: pairs, and a margin choice
   the logistic form does not ask for. Inference: one score per
   item. Its gradient is zero once a pair clears the margin, so it
   stops teaching on pairs the logistic form keeps polishing; on a
   dataset whose scores start tied, the two behave alike early and
   differ late.
3. **Listwise softmax (ListNet and relatives).** Loss: the
   cross-entropy between the softmax of a list's scores and a
   label-derived distribution over the same list (or the negative
   log-likelihood of the gold ordering). Needs: lists, meaning a
   batch or group treated as one training unit, with labels.
   Inference: one score per item. It is soft_ce lifted one level,
   from options within an item to items within a list, which makes
   it the smallest conceptual step from the current objective; its
   weakness for this study is that the list is a batch artifact, so
   the effective list composition varies with sampling.
4. **Direct AUC surrogates.** Loss: a smooth pairwise penalty on
   score differences (squared or exponential forms) weighted to
   approximate the Wilcoxon statistic directly, sometimes with a
   primal-dual or per-class anchor term. Needs: pairs or
   class-conditional score buffers. Inference: one score per item.
   In practice the pairwise logistic loss already is a smooth
   surrogate of the same statistic, so this family mostly coincides
   with family 1 at this study's scale; it separates when class
   imbalance forces explicit reweighting, which a balanced pair
   dataset does not.
5. **Contrastive pair training (InfoNCE, triplet).** Loss: pull
   matched pairs together and push mismatched apart in an embedding
   space; triplet form max(0, d(a, p) - d(a, n) + m). Needs: pair or
   triplet construction, which NewsCLIPpings supplies by
   construction (the pristine pairing is the positive, the swapped
   pairing the negative). Inference: an embedding similarity or a
   projection score, one encoding per item. This family trains the
   representation, not the readout, so it belongs upstream of the
   stage in Part 3, beside the vision-tower question, and the
   corpus's evidence for it (CLIP-IN's gains, the mining negative
   result) is recorded in 2.1.

## Part 3. The insertion stage

Companion to `swarm_tests/ranking-fix/RANKING_FIX_REGISTRATION.md`,
which was read in full before this design was written. The
registration's arms, loss, gates, and kill condition are not
redesigned here. This part specifies the stage as a model component:
where it sits, what it costs, and what its inference properties are.

### 3.1 Where the stage sits

The stage sits in the forward path between the scorer and the
decision layer, at the exact point where the choice logits already
exist. In `VLMDecisionModel._readout` terms (`vlm.py:688`), it reads
the option logits z that the scorer produced for the item's choice
question, and it emits one scalar per item, the log-odds contrast
the registration defines (registration section 3):

    s(i) = z_f(i) - z_p(i)

for the binary pair question (falsified logit minus pristine
logit). Because a two-option softmax is a sigmoid of the same
contrast, s(i) is monotone in the stored falsified choice
probability, so every AUC read taken on s is the autopsy's quantity
unchanged. For a k-class choice question the stage emits the
per-class one-vs-rest contrasts, z_c minus the logsumexp of the
remaining logits, one scalar per class; that is the shape the
registration's VERITE follow-up names, and it is specified here
only as geometry, since the VERITE arm itself waits under the
registration's trigger.

At training time the stage is also where the loss attaches: the
pairwise logistic loss of registration section 3 is a function of
the stage's outputs alone, L(j, i) = softplus(-(s(j) - s(i))) over
cross-class pairs within the batch, and its gradient flows back
through the contrast, through the scorer, the head transformer, and
the encoder, along exactly the paths soft_ce's gradient already
takes. At inference time the stage is a readout: it computes the
contrast and stops.

Seat, stated against the model's stages from Part 1.2: after stage
5 (the scorer), before anything the study-side decision layer does
with probabilities. The stage does not touch stages 1 to 4, and it
does not replace the scorer: in the registered arms the contrast is
taken on the existing scorer's logits, so the classification
readout that produced every stored read in the study stays in
place and stays comparable.

### 3.2 Parameter cost

The stage as registered adds **zero parameters**. The contrast is a
fixed subtraction of two numbers the model already computes; there
is nothing to fit in the stage itself, because the registration's
design decision is that the ranking is trained into the existing
trainable stack (114,728,323 parameters: encoder, connector, head
transformer, scorer, act head, type embeddings) through the
pairwise loss, with the objective as the only variable against the
matched classification control. Zero is the right cost for the
experiment, and it is also the honest headline for the component:
the ranking stage is a readout plus a loss route, not a new module.

For completeness, the costed alternative, explicitly outside the
registration: a dedicated ranking head mirroring the scorer's shape
(LayerNorm, Linear(576, 576), GELU, Linear(576, 1)) reading the same
marker features would add 334,081 parameters, 0.29% of the trainable
stack and 0.17% of the model. It is not part of the registered arms
because it would confound the variable the registration isolates
(a new head could create ranking by giving the loss a fresh,
uncontaminated readout, and the read could no longer attribute the
effect to the objective). If the kill condition fires and a
follow-up registration wants the ranking signal to bypass the
classification-trained scorer, that head, at that price, is where
it would go: on the marker features m, in parallel with the scorer,
emitting its own contrast.

### 3.3 Training signal, under the registration

Nothing in this part amends registration section 3; it restates the
signal in the model's terms so the component spec is complete.

- Pairs are cross-class item pairs formed inside the training batch
  from gold labels; labels by construction, no pair annotation
  (the RLCD lesson, Part 2.1, and the dataset's own construction).
- The loss is the mean pairwise logistic over those pairs. There is
  no classification term in the ranking arms, by the registration's
  explicit decision, so the objective is the only moving part
  against arm C1.
- Recipe constants are the registration's: full fine-tuning, vision
  tower frozen, the recorded base for R1 and C1, the scale probe
  checkpoint for R2, matched items (2,001), matched steps (1,000 at
  batch 4), seed 0, temperature 1.0 everywhere, THR_A only in the
  probe legs.
- Pair-difficulty caution from the corpus (Part 2.1, the mining
  negative result): at the start of ranking training most pairs sit
  near the tie point, which is where the logistic gradient is
  largest, so early training is well supplied with signal; the
  registered read is held out, so any later fitting of pair noise
  shows up as a train-heldout gap at Gate 1 rather than as a
  headline.

### 3.4 Inference properties, in numbers

**Per-item added cost: one subtraction.** The stage's output is a
difference of two logits the forward pass has already produced.
Against a forward pass through 201,161,347 parameters over a
sequence of up to 1,024 tokens, the added arithmetic is a single
floating-point subtraction per item (k subtractions and a logsumexp
in the multi-class geometry). It does not change the measured
judging rate in any way an instrument in this study can detect: the
registration prices probe judging at about 3 minutes per 300 items
per arm, and the stage adds no pass, no token, and no memory beyond
one float per item.

**Batching behaviour: unchanged, and it commutes with everything**
**the runtime already does.** The contrast is elementwise per row,
so it batches exactly as the scorer does. It commutes with
permutation averaging, because the contrast is linear: the contrast
of the permutation-averaged logits equals the average of the
per-order contrasts, so the stage reads the same averaged logits
predict already computes. It commutes with the prefix cache, since
it acts after the readout. And because the images are encoded once
per item and reused across questions (Part 1.2, stage 1), the
stage's score is available from the same single pass that answers
the choice question; no second pass is scheduled for it.

**Why it is realtime.** The score exists at the moment the item's
choice question is answered, inside the pass the system already
runs to judge the item. There is no retrieval (the evidence arms'
retrieval is an input choice made before judging, not part of this
stage), no second model, and no cross-item step: item i's score
does not depend on any other item, so items can be scored as they
arrive, in a stream, at the system's existing per-item latency.

**Why it is scalable.** Total inference cost is linear in the
number of items with a constant per item, the same asymptotics as
the current system, because pairs exist only in training. The
contrast is the corpus's counterexample made concrete: the pairwise
cross-encoder pattern (Part 2.1, Antunes 2026) spends one joint
forward pass per pair, so ordering N items costs O(N) passes per
query item and O(N^2) passes for a full ordering; the stage spends
O(1) passes per item and O(N) for the set, and ordering the set is
a sort of N scalars. On the training side, pairs do grow with the
batch (a balanced batch of B items yields at most (B/2)^2 ordered
cross-class pairs; at the registration's batch of 4, at most 4),
but each pair costs one softplus on a scalar difference of
already-computed logits, so the step cost stays the cost of the B
forward and backward passes that soft_ce already pays. The
registration's timing price (about 1.96 seconds per step, from the
W1 retrain's observed rate) therefore carries over without a
ranking surcharge.

### 3.5 What the stage deliberately does not do

- **No threshold.** The stage emits an ordering score. Every
  threshold in the study (THR_A 0.5 / 0.5 as the reporting
  convention, the fitted thresholds as sensitivity reads) stays in
  the study-side scorer and decision layer, where the math review
  board put them, and Part 1.3's P5 records what happened the one
  time a threshold's space was allowed to blur.
- **No gate.** EvidenceGate routing, the uncertain mark, and the
  disagreement rule between the choice form and the noul screen are
  untouched. The stage does not decide which items get decided.
- **No calibration.** The stage fits no temperature and applies
  none. Its score is a log-odds; if a tempered probability is
  wanted downstream, tempering happens in the calibration stage,
  on a reserved split, exactly as P2 and P3 already do.
- **No abstention and no verdict.** The stage's output becomes a
  decision only through the board's delta decide rule in the
  decision layer, applied by the registration's gates, not by the
  component.

The discipline is the same one the board imposed on the rest of the
system: a component that produces a number with one meaning, and a
decision layer that alone turns numbers into claims.

### 3.6 The failure mode the stage cannot fix

The registration's kill condition, restated in the model's own
mathematics (Part 1), so the limit is a property of the machine and
not of the experiment's wording.

The stage's score is a contrast of two readouts of the same item:
s(i) = Scorer(m_f(i)) - Scorer(m_p(i)), where the marker features m
are the head transformer's outputs over a sequence whose image side
is the connector's rewriting of the frozen tower's features. The
pairwise loss can only move s through the trainable stack (encoder,
connector, head, scorer) acting on those features. If the
class-relevant variation between a pristine pairing and its swapped
counterpart is not present in the 64 image tokens the frozen tower
and connector hand up (86,433,024 frozen parameters upstream of
every trainable one), then no function the trainable stack computes
can order the items by it, and the achievable AUC is bounded by the
ranking information the representation carries, whatever loss is
attached at the readout.

The empirical signature of that bound is already on file, and it is
the same signature Part 1.6 derived from the loss side: trained
checkpoints whose score distribution has collapsed to near-constant
(median margin 0.0004 over 7,024 rows; calibration NLL 0.6929
against the constant predictor's 0.6931). A constant score has AUC
0.5 under every readout, including this stage. At that point the
pairwise loss pays log 2 on every pair and its gradient, though
maximal per pair at a tie, pushes on directions the representation
does not contain; further training then fits the training pairs'
noise, which Gate 1's held-out reads (probe, then the 7,024-row
validation set) exist to expose rather than reward.

So the stage fixes exactly one thing: it gives the ordering a loss
of its own, where today ordering is an unmonitored side effect of a
per-item loss. It cannot manufacture ranking information the frozen
representation never captured. If Gate 1 fails under the kill
condition, the absence is in the representation, and the next
registered question is the vision tower, which every run in the
study froze and which the current trainer cannot unfreeze
(`laya_trainer.py` records that the library's training loop has no
train-vision passthrough). That is a code change plus its own
registration, and this design does not smuggle it in.
