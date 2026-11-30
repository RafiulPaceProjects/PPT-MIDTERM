# MJ2: the rlcd objective is identified, 2026-11-29

Second-round referee item MJ2. The paper carried the library's
rlcd objective as an unresolved identity ("the identity of the
library's rlcd objective against published methods of the same
name is unverified"). It is resolvable from the pinned library
source, and it is resolved here. Source: the laya library at
commit 9e1e2419 (fetched read-only for this pass; the same
commit the session installs), file `laya/vlm_train.py`, with
`laya/common.py` for the reward.

## The objective, from the code

`vlm_loss` (`laya/vlm_train.py`, line 165), signature defaults
sigma 0.3, group_size 4, w_ce 1.0, w_sph 0.75:

- Draw group_size (4) copies of the option logits with Gaussian
  noise added: eps drawn from N(0, sigma) with sigma 0.3,
  masked to the live options and centred per row
  (lines 175 to 177); z is the detached logits plus the noise.
- Score each noisy copy with a strictly proper reward
  (`proper_reward`, `laya/common.py`, line 194): the log score
  plus w_sph (0.75) times the spherical score (for score-type
  questions a ranked-probability term is added; the study's
  choice questions take the log plus spherical form).
- Form the group-normalised advantage: the reward minus its
  mean over the 4 copies, divided by its standard deviation
  (lines 180 to 183, under no_grad).
- The policy-gradient term is the negative advantage-weighted
  Gaussian log-density of the noise,
  logp = −||z − logits||² / (2 sigma²), summed over live
  options; loss_rl = −(adv · logp).mean() (lines 184 to 185).
- Plus soft cross-entropy at weight w_ce = 1.0:
  loss = loss_rl + w_ce · loss_ce (lines 186 to 188).
- An act-head expected-utility term exists in the function but
  is added only when act_logits are passed; the trainer's
  defaults (train_act False) pass none, so the term is absent
  from every study run.

In one equation, per item, with z_g the g-th noised copy of
the option logits, q_g = softmax(z_g), r_g its proper reward,
and A_g the group-normalised advantage:

L = − mean_g [ A_g · logp(z_g) ] + 1.0 · CE(softmax(logits), target)

The study trainer (`finals/code/laya_trainer.py`, lines 85 to
89) calls the library with exactly these constants:
RLCD_SIGMA 0.3, RLCD_GROUP_SIZE 4, RLCD_W_SPH 0.75,
RLCD_W_CE 1.0.

## What it is not

It is not Yang et al. 2023's RLCD (contrastive distillation
over generated positive and negative samples). No samples are
generated, nothing is contrasted, and no teacher appears. The
name is the library's own: its README (lines 28 and 99) and
model card call this objective "Laya's RLCD training
objective", inherited from the upstream Laya text model. The
bibliography's yang2023rlcd key is therefore dropped from the
paper's account of this objective; the objective is cited as
the library's, as implemented, with the equation above.

## The ablation reframe

The study trainer's soft_ce loop (`_train_soft_ce`,
`finals/code/laya_trainer.py`, line 291) is built from the
library's own pieces and states its design in its docstring:
same ItemStream sampling, same collate, same forward, same
parameter grouping, same warmup-free LR shape. Its loss is
vlm_loss's cross-entropy term verbatim, alone. So the grid's
"soft_ce beats rlcd in 6 of 6 matched pairs" is an ablation:
removing the noisy proper-scoring policy-gradient term,
leaving soft cross-entropy alone, improved tune macro-F1 in
all six matched pairs. The paper now says so, in those words,
wherever the 6-of-6 result is stated.

## The collate check (the one remaining non-objective difference)

The referee asked for the one remaining non-objective
difference to be verified: the rlcd path's collate against
the soft_ce path's.

- rlcd path: `vlm_train.train` batches through
  `_collate_train` (`laya/vlm_train.py`, line 316), whose whole
  body is: call `collate_vlm(items, pad_id)`, then attach
  `b["dataset"] = [it["dataset"] for it in items]`, and return.
- soft_ce path: `_train_soft_ce` calls `collate_vlm` directly
  (`laya/vlm.py`, line 398).

Verdict: the model-facing batches are identical. The only
addition on the rlcd path is a list of dataset-name strings, a
metadata field the forward pass never reads (the forward call
in both paths passes the same named tensors). The two arms
differ only in the objective. The act head also does not
differ: train_act defaults to False in the library's train(),
and the study trainer passes no act training on either path.

## The option-order note

`make_item` (`laya/vlm_train.py`, line 121) tokenizes each
example under a random permutation of its options by default
(shuffle True), and the target is permuted to match; the
ItemStream both arms sample from does this per draw. Training
therefore never sees a fixed option order: it optimises the
choice distribution averaged over orders. Two reads inherit
from this. A permutation-averaged read such as D0 (Stage A at
k = 4) measures the quantity training itself averaged over,
so a small k effect is the expected reading of an
order-averaged model, not evidence of a defect. And E1's
re-judgement of the winner on the tune items reads a model
whose training draws were order-shuffled, so a tune gap
between the receipted read and the re-judgement is read
against that background: the receipt and the re-judgement
differ in execution, not in any fixed order either could have
memorised. A short form of this note is in the paper's
limitations.

Checker: Muse (AI check), 2026-11-29. Every quoted constant
and line was read from the pinned source in this pass.
