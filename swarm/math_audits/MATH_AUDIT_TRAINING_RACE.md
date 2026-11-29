# Math audit 3 of 3: the training and race math

Date: 2026-11-29. Desk work, stored files only, cost $0. Every
number below was recomputed from the file named beside it. Where
a number lives only in a pod capture or a brain row, the audit
says so and grades it as recorded, not recomputed.

Scope: (a) the training math of the soft_ce objective, the W1
retrain recipe and its band; (b) the sufficiency race fit-set
math, 204 and the 200 sensitivity refit; (c) two derived
indexes, the compression index and the independence discount.

## Variable table

### Training

| Variable | Value | Source file | Formula or role |
|---|---|---|---|
| Total parameters | 201,161,347 counted; 201,161,350 in the file header | laya_trainer.py docstring; staging ckpts/laya-vision-base/model.safetensors header | sum of tensor sizes; the header carries 3 extra values, the temperature vector, which parameters() does not count |
| Trainable parameters, full arm | 114,728,323 | result.json of stagea_winner, scale_probe, and the original W1 run; PRD w1-retrain | parameters with requires_grad under set_trainable "full": text encoder + connector + head stack, vision frozen |
| Frozen parameters | 86,433,024 | recomputed from the header, this audit | encoder.vision_model tensor sum |
| Steps, W1 recipe | 245 | train_mmf.py default; PRD w1-retrain | one monolithic call |
| Batch size | 8 | laya_trainer.py DEFAULT_BATCH_SIZE | draws per step |
| lr_encoder / lr_head | 1e-5 / 1e-3 | train_mmf.py call; every result.json | AdamW groups, encoder prefix split |
| LR schedule factor | f = 0.1 + 0.45 * (1 + cos(pi * progress)) | laya_trainer.py _train_soft_ce | f = 1.0 at step 0, 0.55 at halfway, 0.100 at the last step |
| Seed | 0 (W1, scale probe); 20261122 (Stage A winner) | result.json files | torch and random seeded in _train_soft_ce |
| soft_ce loss | -(target * log_softmax(masked logits)).sum(-1).mean() | laya_trainer.py _train_soft_ce | cross-entropy term of vlm_loss alone, target the soft label distribution |
| Train records, W1 | 980 | mmf_train_base.jsonl line count; result.json | 245 steps x 8 = 1,960 draws = 2.00 passes over the file |
| Tune items, W1 read | 105 class4 of 210 records | original W1 result.json; mmf_tune_base.jsonl | selection metric population |
| Original W1 fingerprints | loss_first 1.7355, loss_last 0.0966, tune macro-F1 0.6533, tune accuracy 0.6571 | v2_probe/runs/noul_drilldown/mmf/train_S/result.json | recorded at the original run |
| Recovered W1 fingerprints | loss_first 1.8537, loss_last 0.0546, tune macro-F1 0.6213, tune accuracy 0.6190 | research-brain runs row 90ea2c62 (pod capture, no local result.json) | recorded at the 2026-11-29 retrain |
| Registered band | tune macro-F1 within 0.05 of 0.6533 | PRD w1-retrain, protocol step 4 | smoke check, SUSPECT label outside |

### Race

| Variable | Value | Source file | Formula or role |
|---|---|---|---|
| Fit set, headline | 204 tune items | AMENDMENT_204_2026-11-29.md; scale_tune_items.jsonl (204 lines, 204 unique ids) | the Amendment 15 carve as built |
| Fit set, sensitivity | 200 = 204 minus last 4 by item-ID order | AMENDMENT_204_2026-11-29.md | mechanical rule, stated in advance |
| Gold split, 204 | 104 falsified, 100 pristine | scale_tune_items.jsonl, recomputed | near balanced |
| Trigger 3 model | LogisticRegression, C = 1.0, no feature selection | PRD sufficiency-race, protocol step 3 | fit on tune failure labels only, frozen before probe scoring |
| Failure label | pass-1 audited verdict is not decided correct | PRD sufficiency-race | same labels for all three triggers |
| Probe non-failures | 14 of 300 | scale probe pass-1 headline 0.0467 x 300, CENSUS_INDEPENDENCE.md sanity block | decided correct items on the probe |
| Race win bar | AUC difference interval excludes zero, plus matched-coverage condition | PRD sufficiency-race, success criteria | paired resampling, 10,000 resamples, seed 20261122 |

### Derived indexes

| Variable | Value | Source file | Formula or role |
|---|---|---|---|
| Compression index | share of 300 P0 items with choice top probability under 0.60 AND screen fake probability within 0.10 of the arm threshold | COMPRESSION_FITTING.md, definition fixed before computing | one property out of dream 5's three components |
| Index reads | Stage A 1.000, Stage B 1.000, scale probe 1.000, Arm W 0.043 (13 of 300) | COMPRESSION_FITTING.md reads table | n = 300 per checkpoint |
| Phi | correlation of the two forms' binary calls over 300 items | CENSUS_INDEPENDENCE.md results.json cells | phi = (a*d - b*c) / sqrt of the four marginal products |
| Effective votes | 2 / (1 + phi) | CENSUS_INDEPENDENCE.md Task B | nominal 2 votes discounted by call correlation |
| Effective vote reads | 1.202 to 1.953 where defined; not defined on Stage A P0 and all Stage B arms | results.json effective_votes | not defined means one form's call is constant |
| Cross-checkpoint agreement | choice form 0.110 on P1A and P2A (33 of 300), 0.610 on P0, 0.067 on P1B | results.json cross_stage_checkpoint_changed | Stage A read against Stage B read, same arm, same form |

## Recompute table

| Claim | Recomputed | Verdict |
|---|---|---|
| Trainable count 114,728,323 | From the base safetensors header: encoder.text_model 99,187,776 + encoder.connector 7,077,888 + head 7,977,600 + scorer 334,081 + act_head 149,250 + type_emb 1,728 = 114,728,323 exactly. Frozen vision_model 86,433,024. Sum plus the 3-value temperature = 201,161,350 header total; counted total 201,161,347 | Exact. The count is right and the partition is exactly the recorded one: everything except the vision tower trains |
| 416 tensors, 804,696,880 bytes | Header holds 416 tensors; file size 804,696,880 bytes on disk in staging | Exact |
| W1 band arithmetic | 0.6533 - 0.6213 = 0.0320, inside 0.05. Tune accuracy 0.6571 = 69 of 105; 0.6190 = 65 of 105; the accuracy gap is exactly 4 items | Arithmetic exact |
| Original W1 loss curve shape | Mean of first 10 losses 1.044, last 10 mean 0.329, min 0.041, max 2.121, from the stored 245 losses | The endpoints 1.7355 and 0.0966 are single noisy draws, not curve summaries (see Flag 2) |
| LR schedule | f(step 0) = 1.0, f(halfway) = 0.55, f(step 244 of 245) = 0.10004, recomputed from the formula in _train_soft_ce | Matches the recorded shape |
| soft_ce objective | The code computes the cross-entropy term alone, with the policy-gradient term absent, masked positions filled at -1e4 before log_softmax | Matches the recorded design: the two grid losses differ only in the objective |
| 204 fit set | scale_tune_items.jsonl: 204 lines, 204 unique ids, golds 104 falsified and 100 pristine | Exact |
| Phi and effective votes | Stage A P1A: cells 224, 49, 7, 20 give phi 0.3817 and 2/(1+phi) = 1.448. Arm W P0: cells 266, 9, 7, 18 give phi 0.6637 and 1.202. Scale probe P0: cells 24, 274, 0, 2 give phi 0.0242 and 1.953 | All three match the recorded values to the printed precision |
| Compression index reads | Taken from COMPRESSION_FITTING.md, whose recompute first reproduces the stored uncertain counts exactly on all four checkpoints (44, 56, 56, 80; 155, 6, 6, 0; 16, 63; 274) | Internally consistent; the index itself is graded in Flag 5 |

## Flags, with four-step arguments

### Flag 1. The retrain ran on a base its own PRD bans

1. Claim as recorded. PRD w1-retrain, protocol step 0: no
   substitute base, including the public thaitea/laya-vision
   repo, may be used under this PRD, because the audit's frozen
   read was taken on a checkpoint trained from the recorded
   base. The 2026-11-29 retrain ran from thaitea/laya-vision at
   revision f2fe3c1, under the owner's same-day decision
   accepting that repo as the original base on recorded
   evidence, and the output is named recipe-recovered from the
   recorded base (research-brain runs row 90ea2c62).
2. Recomputation. The identity evidence that does check out is
   strong: config match, and the trainable count recomputed
   from the staged base header equals 114,728,323 exactly, the
   recorded value. But the staged base in the bundle is the
   pod-local laya-vision-base directory, whose own config
   records it was loaded from an internal SmolVLM checkpoint
   path; no stored file proves the thaitea repo at f2fe3c1 is
   bit-identical to that directory. The one comparison that
   could settle it, a hash of the thaitea weights against the
   staged weights, is not in the record this audit can reach.
3. Mechanism. A PRD gate can be overridden by the owner, and
   was, in writing. What the override cannot do is retroactively
   make the banned substitution into the gated base. The run
   therefore satisfies a weaker statement than the PRD's step 0:
   same architecture, same config, same parameter partition,
   owner-accepted provenance, unproven weight identity.
4. Consequence. The loss-masking audit's step 0 re-gate must
   inherit the weaker statement, not the PRD's. If the audit
   proceeds, its report has to carry the base substitution as a
   named deviation with the owner's decision beside it. Any
   sentence of the form the retrain used the recorded base,
   without the qualifier, overstates what the math and the files
   establish.

### Flag 2. The step-0 loss fingerprint disagrees where it should agree most

1. Claim as recorded. The retrain is a recovery of the same
   recipe: same base, same train file, same seed 0, same
   sampling stream. Its fingerprints are printed beside the
   original's as identity checks: loss_first 1.8537 against
   1.7355, loss_last 0.0546 against 0.0966.
2. Recomputation. The first-step loss is computed before any
   parameter update, so it depends only on the starting weights
   and the first batch of 8. With the same seed, the ItemStream
   order and the first batch should be the same; with the same
   base, the loss should then agree to hardware arithmetic
   noise, far below the observed gap of 0.1182 (6.8 percent of
   the original value). The endpoint gap runs the other way and
   is weaker evidence either way: the original's own stored
   curve has a last-10 mean of 0.329 and a single-draw range
   from 0.041 to 2.121, so any one last-step value is mostly
   noise.
3. Mechanism. Three candidate causes, in order of fit: the
   starting weights differ (Flag 1's unproven identity, now
   with a number pointing at it); the first batch differed
   (library or stream code drift between the original pod and
   the retrain pod); or bf16 autocast on different hardware
   moved a mean over 8 items by more than expected, which the
   size of the gap makes the least comfortable of the three.
   The stored files cannot separate these, because the
   recovered run's per-step losses live only in the pod
   capture, not in a local result.json.
4. Consequence. The fingerprints do not certify identity; at
   step 0 they argue mildly against it. The recovery rests on
   the recipe, the config, the exact parameter partition, and
   the owner's acceptance, and the paper and the audit should
   say exactly that. Treating loss_first and loss_last as an
   identity check in any future gate would repeat the error:
   the endpoint is noise, and the start point, the one tight
   check, is the one that moved.

### Flag 3. A 0.05 band on 105 tune items cannot carry the word recovered on its own

1. Claim as recorded. PRD step 4: tune macro-F1 within 0.05 of
   0.6533 is a pass, and the run summary reports the retrain as
   recipe-recovered with the difference 0.0320 inside the band.
   The PRD itself, board fix 2, calls the band a smoke check,
   never a confirmation.
2. Recomputation. The tune read rests on 105 items in four
   classes. The accuracy half of the gap is exactly 4 items
   (69 against 65 of 105). Per-class supports are small: the
   original's recalls (0.500, 0.875, 0.900, 0.516) sit on
   classes where a single item is worth roughly 3 points of
   that class's recall, and macro-F1 averages four such
   numbers, so a swing of 0.03 to 0.05 is a handful of items
   changing sides. A band of 0.05 is therefore about one to two
   items per class wide.
3. Mechanism. Two different checkpoints, one trained from a
   moderately different base or with a different data order,
   can land inside this band by the same handful-of-items
   arithmetic that lets the true recipe land inside it. The
   band has power against gross failure only: a broken run, a
   wrong file, a collapsed arm. It has almost no power to
   distinguish same recipe, different runtime from near recipe,
   different start.
4. Consequence. The verdict the band can carry is not
   recovered but not grossly wrong, which is what the PRD's
   SUSPECT design already encodes. The recovered wording in the
   run summary is carried, correctly, by the recipe and the
   identity gates of Flags 1 and 2, with their qualifiers. Any
   reuse of the 0.0320 figure without the n = 105 beside it
   invites a reader to grant it a precision it does not have.

### Flag 4. Last 4 by item-ID order names two different sets

1. Claim as recorded. AMENDMENT_204_2026-11-29.md: the
   sensitivity refit runs on the 204 minus the last 4 items by
   item-ID order, a mechanical rule stated in advance, so no
   selection suspicion attaches.
2. Recomputation. The items file is not stored in ID order.
   The last 4 lines of scale_tune_items.jsonl are ids 9186,
   39178, 40156, 8646, all four gold pristine. The last 4 by
   sorted item-ID order are 8896, 9186, 9233, 9602, three
   pristine and one falsified. Only id 9186 is in both sets.
   The two readings of the amendment therefore remove different
   items and different class mixes from a fit set whose gold
   split is 104 falsified to 100 pristine.
3. Mechanism. Item-ID order is ambiguous between file order
   and sorted order whenever a file is not sorted, and this
   file is not. Whoever runs the refit will pick one reading,
   most likely the file tail, because it is the one a script
   reaches first. The other reading removes the fit set's only
   falsified item among the candidates and shifts the class
   balance by one more item.
4. Consequence. If the winner flips under one reading and
   stands under the other, the race's fit-set-sensitive label
   becomes an artefact of an ambiguous sentence. The fix costs
   nothing and must land before Run 2 executes: amend the
   amendment to name the four ids explicitly. Until then, any
   refit result has to print which reading produced it.

### Flag 5. The race's win bar sits on 14 items

1. Claim as recorded. PRD sufficiency-race: sufficiency wins
   the typed race if its AUC exceeds the disagreement AUC with
   the paired resampling interval excluding zero, and the probe
   wins by clearing the same bar against both. Failure is
   defined as not decided correct.
2. Recomputation. On the probe, pass 1 decided correctly on
   14 of 300 items (headline 0.0467). The failure labels the
   AUCs are computed against are therefore 286 failures and 14
   non-failures. An AUC is a ranking over pairs from the two
   classes; with 14 members in the small class, each one carries
   about 7 percent of that class's pair mass, and the resampling
   interval for an AUC difference inherits that coarseness.
3. Mechanism. The interval excluding zero is a high bar when
   the small class is 14 items, whatever the signals are worth.
   A tie, interval includes zero, is the likely outcome across
   a wide range of true signal quality, including ranges where
   sufficiency is genuinely the better trigger. The matched
   coverage condition (decided-fraction accuracy at or above
   the rival's at every grid point from 0.25 to 0.75) adds a
   second, independent way to not win.
4. Consequence. A tie verdict from this race cannot be read as
   the signals are equal; it can only be read as this probe,
   with 14 decided-correct items, could not separate them. The
   registration already names the tie outcome honestly (the
   claim is then NOT SUPPORTED), but the paper must not upgrade
   it to equivalence. The number to print beside any race
   verdict is the 14.

### Flag 6. The compression index is a screen whose two halves repeat each other

1. Claim as recorded. COMPRESSION_FITTING.md: the index
   separates the degenerate checkpoints (1.000, 1.000, 1.000)
   from Arm W (0.043), the ordering holds, and the file itself
   states the limit: it saturates, a screen, not a ranking.
2. Recomputation. The conjunction's two halves are not two
   measurements. The choice half, top probability under 0.60,
   is the gate knob condition restated (the file says so), and
   check component C1, the knob alone, reproduces the headline
   split exactly (1.000, 1.000, 1.000 against 0.080), as does
   C2. On Arm W the screen half does bind: 24 items pass the
   choice half, 13 pass both. The screen half is also measured
   against a different line per checkpoint (plain 0.5 for Stage
   A and the scale probe, fitted 0.5456 for Stage B, 0.5849 for
   Arm W), so the cross-checkpoint comparison mixes each
   checkpoint's threshold choice with its probability spread.
3. Mechanism. On a checkpoint whose probabilities all sit near
   their lines, both conjuncts are near-automatic, so the index
   pins at the ceiling and carries one bit: compressed or not.
   That is the registered use, and for that use one bit is
   enough. What the index cannot do is order the three
   saturated checkpoints, and its agreement across C1, C2 and
   the headline is one fact repeated, not three confirmations.
4. Consequence. The screen verdict stands at the strength the
   file claims for it, no more. The risk is downstream: a
   reader who sees three components agreeing may grade the
   screen as triangulated. It is not. Any paper sentence should
   call it a one-bit screen whose components coincide on this
   data.

### Flag 7. Effective votes can read marginal imbalance as independence

1. Claim as recorded. CENSUS_INDEPENDENCE.md: two nominal
   votes carry 1.20 to 1.95 effective votes, the discount
   largest on Arm W, smallest on the scale probe (1.953), whose
   forms agree on only 26 of 300 items.
2. Recomputation. The arithmetic is exact (recompute table).
   The scale probe's cells are 24 both fake, 274 choice only,
   0 screen only, 2 both pristine: the choice form calls fake
   on 298 of 300, the screen on 24 of 300. With marginals that
   uneven, phi has a low ceiling no matter how the calls are
   paired, so 2/(1+phi) sits near 2 partly by construction of
   the marginals, not only because the forms decide separately.
3. Mechanism. The formula 2/(1+phi) is the variance discount
   for the mean of two equally weighted, equally variable
   correlated votes. Binary calls with very different firing
   rates are not equally variable, and phi between them mixes
   two things: how often each form fires, and whether they fire
   together beyond that. The index reports the mixture as a
   vote count.
4. Consequence. The direction of the read is safe, and the
   sharper claim in the same file does not depend on the
   formula at all: changing only the checkpoint drops choice
   form agreement to 0.110 on the evidence arms, which is a
   direct count, 33 of 300, and carries the shared-weights
   point by itself. The effective-vote numbers should be
   printed with their cells beside them, as the source file
   does, and never as a standalone count of independent votes.

## Math that is GOOD

- The trainable parameter count and its partition: recomputed
  from the checkpoint header to the exact parameter, vision
  tower frozen, everything else training. The strongest
  identity evidence the training math has.
- The soft_ce objective as coded: the cross-entropy term alone,
  differing from rlcd only in the objective, as designed. The
  LR schedule recomputes to its recorded shape (1.0, 0.55,
  0.100).
- The 204 fit set: 204 unique items, golds 104 to 100, the
  carve as built. The amendment's reason for fitting on all of
  it, no invented selection rule, is sound.
- The phi and effective-vote arithmetic: every spot-checked
  value recomputes exactly from the published cells, and the
  not-defined cases (a constant call) are handled honestly
  instead of being forced to a number.
- The cross-checkpoint agreement counts (0.110, 33 of 300):
  direct counts with their n printed, carrying the
  shared-weights point without any formula in between.
- The W1 band arithmetic itself (0.0320 inside 0.05): the
  subtraction is right; only the weight placed on it is graded,
  in Flag 3.
- The compression screen at its registered strength: one bit,
  degenerate or not, with the saturation stated in its own
  file.

## Math that SHOULD BE TESTED

- Base identity, settled by hash: compare the thaitea
  laya-vision weights at f2fe3c1 against the staged
  laya-vision-base weights, tensor by tensor. This one test
  decides Flags 1 and 2 together. Exact test: sha256 of the
  safetensors payload per tensor, both files, diff printed.
- First-batch identity: rerun step 0 only, on the retrain
  stack, printing the 8 item ids of the first batch and its
  loss. If the batch matches the recorded stream and the loss
  still reads 1.8537 against 1.7355, the gap is in the weights;
  if the batch differs, it is in the stream.
- The band's real width: a paired resampling interval for the
  tune macro-F1 difference itself, on the 105 tune items,
  printed beside 0.0320. Exact test: resample items, recompute
  both runs' macro-F1 per resample, report the interval for the
  difference. If it spans the whole band, the band verdict is
  retired in favour of the interval.
- The refit ambiguity, closed by naming: amend the amendment
  to list the four removed ids, then run the sensitivity refit
  under both readings once and print both. If the winner
  differs by reading, that fact is itself reported.
- Race power, stated before the run: from the stored probe
  predictions, compute the disagreement AUC and the resampling
  interval width the 14 non-failure items impose, and print the
  smallest AUC difference this probe could certify. The race
  then runs with its detection limit already on the record.
- The compression screen on one more checkpoint: any future
  checkpoint with spread probabilities, scored before its
  stratified reads are registered, testing whether a low index
  predicts non-degenerate reads prospectively rather than
  restating them.
- Effective votes beside a marginal-matched control: recompute
  phi after permuting one form's calls within its own marginal
  (same firing rate, pairing destroyed), and print the
  effective count under that null beside 1.953. The gap between
  the two is the part of the discount that is pairing, not
  marginals.
