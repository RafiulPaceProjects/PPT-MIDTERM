# Live demo plan: every model, and how LAYA works
# 2026-12-02. Plan only; nothing is built yet.
# Host: Hugging Face Space (owner's choice). Audience: SARD visitors who scan
# the poster QR, judges, and paper readers.

---

## 1. The one idea the demo must show

The paper's claim, made tangible: a misinformation score is only as strong as
the axis it does not report. A visitor should be able to feed each detector
an input, see its score, and see the four-axis row printed beside it. For
LAYA, they should watch the decision being made, stage by stage, and see an
"uncertain" answer counted instead of hidden.

## 2. What exists today (from the record; live check pending)

| Piece | Where | State |
|---|---|---|
| LAYA base model | `thaitea/laya-vision` @ `f2fe3c12` | Public (per record) |
| LAYA fine-tuned, MMFakeBench | `RafiulHaiderbro/laya-vision-fullft-mmfakebench` | Public since 2026-11-23 (per record) |
| LAYA fine-tuned, NewsCLIPpings | `RafiulHaiderbro/laya-vision-fullft-newsclippings` | Public since 2026-11-23 (per record) |
| Demo Space v1 | `RafiulHaiderbro/laya-misinfo-demo` | Public, serving the two LAYA packs before/after, T = 1.0 (per record, last modified 2026-11-23) |
| Space source | `finals/code/space_app.py`, `space_requirements.txt`, `space_README.md` | In repo; audited ready on 2026-11-22 |
| Text track weights (SVM, DistilBERT) | Harika | **Not in the repo. Needed.** |
| Image track weights (ResNet18, fusion heads per size) | Ananya | **Not in the repo. Needed.** |
| Stored prediction files (52,135 rows, 53 files) | `swarm/provenance/PATH_MANIFEST.md` | In the record; source for the accounting tab |

Live check blocked in this session: huggingface.co is not reachable from here.
The first build step re-verifies every row above against the Hub.

## 3. The app: one Space, five tabs

One Gradio app, extending the existing v1 code rather than starting over
(its pack registry, verbatim questions, and arbitration logic are already
audited). Each tab ends with the model's ontology row as a fixed caption.

### Tab 1. Start here
- The claim sentence, the four axes in one small table, and three buttons:
  Text, Image, LAYA. Ten seconds to read.
- One line on what the demo is not: not a fact-checker, and no benchmark
  test items are shown.

### Tab 2. Text detector (Harika's track)
- Input: a news article or a short claim (paste box, plus 2 to 3 examples).
- Output: SVM probability, DistilBERT probability, ensemble probability, the
  0.5 cut, and whether the two models agree.
- The teaching moment, built in: an "article" example and a "short claim"
  example. The panel states the record's finding beside the agreement line:
  agreement predicted correctness on articles (WELFake 99.88% agree vs
  87.13% disagree) but not on LIAR short claims (47.92% vs 53.77%).
- Row: text only · score, then cut at 0.5 · accuracy at home, read abroad ·
  new source; short claims.

### Tab 3. Image detector (Ananya's track)
- Input: an uploaded image.
- Output: ResNet18 baseline P(AI-generated); the fusion model's score at
  each image size (32, 64, 128, 224 px) side by side.
- The teaching moment: the same image scored at four sizes, with the
  record's trade-off printed beside it (held-out generators best at 224 px,
  0.886; CIFAKE test worst at 224 px, 0.427, best at 32 px, 0.818).
- Row: image only · score, then threshold · ranking (AUC) · held-out
  generator vs outside source.

### Tab 4. LAYA, step by step (the centrepiece)
- Input: an image and its caption; a dataset pack selector (MMFakeBench or
  NewsCLIPpings), which switches questions, labels, and weights together,
  as v1 already does.
- The architecture figure from the paper, drawn live: each stage lights up
  as the run reaches it, and each box shows what it actually produced.
  1. Image and caption in.
  2. Vision tower (frozen) and language encoder: show the frozen/trained
     status of each, and the parameter counts (201,161,347 total;
     114,728,323 trained).
  3. Two-layer decision head.
  4. The two typed questions, verbatim from the pack: the choice question
     (probability bar per class) and the noul screen (P(fake)).
  5. Arbitration, with the rule shown filled in for this item: "choice says
     fake-side: yes/no; P(fake) >= 0.5: yes/no; agree, so verdict X" or
     "disagree, so 'uncertain'".
  6. Verdict, before training and after training side by side, with a flip
     callout when training changed it (v1 has this).
- Evidence gate (v2), shown honestly: compute the gate's trigger on the live
  pair-only pass (margin < 0.20, or choice and screen disagree) and say
  "the gate would retrieve evidence for this item" or "would not". No live
  retrieval: the record shows live search is not reproducible a day later
  (mean Jaccard 0.2161), and evidence did not improve accuracy.
- Session tally: a running count of this visitor's decided versus
  "uncertain" answers. It shows the decided fraction growing in front of
  them; there is no ground truth for uploads, so no right/wrong counts.
- Internals rule: show only what the model returns (the two answers and
  their probabilities). Do not draw activations or attention maps unless
  the library exposes them; never fake an intermediate.

### Tab 5. The accounting standard (from stored results)
- Precomputed once from the stored prediction files into one small JSON;
  no model runs here.
- The 9,999-item bar for the MMFakeBench test read: decided right 4,070;
  decided wrong 2,303; held back right 2,059; held back wrong 1,567. The
  three numbers beside it: 63.7% decided, 2,059 held back right, risk
  0.361 [0.350, 0.373], with the line "arithmetic, not a passed test".
- The +0.2467 story: the evidence arm's headline gain, then the same arm
  counted honestly (0.5133 vs 0.5167), with the 0 of 148 falsified
  accuracy underneath.
- Ranking per benchmark: 0.8387 [0.8044, 0.8731] on MMFakeBench; 0.47 to
  0.54 elsewhere.
- Limits box: MMD-Agent 0.615 above LAYA 0.6020; test set scored once and
  closed; ranking fix registered, not run.

## 4. Models to load, and what each costs on a free CPU Space

Free "CPU basic" Space: 2 vCPU, 16 GB RAM, $0. Within the $3.00 cap.

| Model | Size (approx) | Load | Notes |
|---|---|---|---|
| LAYA base | 201M params | Lazy, on first LAYA request | ~0.8 GB fp32 |
| LAYA after, MMFakeBench | 201M | Lazy | ~0.8 GB |
| LAYA after, NewsCLIPpings | 201M | Lazy | ~0.8 GB |
| DistilBERT (text) | 66M | Lazy | ~0.3 GB |
| TF-IDF + linear SVM (text) | small | At start | joblib file |
| ResNet18 (image) | 11M | Lazy | ~0.05 GB |
| CLIP ViT-B/16 + DINOv2-small (frozen, image fusion) | ~110M | Lazy | public Hub weights |
| Fusion heads, 4 sizes (image) | small | At start | Ananya's files |

Total resident at peak: about 4 GB, inside 16 GB. Expect a 1 to 3 minute
cold start after the Space sleeps, and a few seconds per LAYA run on CPU.
Warm the Space before the poster session. A paid GPU is not needed.

## 5. Rules the demo must keep

1. **No MMFakeBench test items anywhere,** not as examples and not in a
   gallery. Examples come from validation or tune splits only (the v1
   publish rule).
2. **No redistribution of restricted images.** NewsCLIPpings images come
   from VisualNews, which has its own access terms. Use visitor uploads and
   images with clear licenses for examples; check each benchmark's terms
   before showing any of its images.
3. **Uploads are not stored.** Say so on the page.
4. **Every number on the page comes from the record** and carries its
   source. None of: 0.7389 as a result, 0.9302 as held-out AUC, VERITE
   0.4725, any passed risk target, any ranking-fix result, LAYA leading
   MMFakeBench.
5. **The tool predicts benchmark labels; it does not fact-check.** That
   sentence sits under every verdict (v1 already words its questions this
   way).

## 6. Build order (SARD is 2026-12-11)

| Step | What | Depends on | Effort |
|---|---|---|---|
| 0 | Re-verify the Hub repos and that the v1 Space boots and serves both packs | Network access to huggingface.co from the build session | 0.5 day |
| 1 | Tab 4: LAYA step by step, on top of v1 (live stage display, filled-in arbitration rule, gate trigger, session tally) | Step 0 | 1.5 days |
| 2 | Tab 5: accounting JSON built from stored files, then the page | Record files in repo | 1 day |
| 3 | Tab 1 and the ontology rows on every tab | None | 0.5 day |
| 4 | Tab 2: text detector | Harika's SVM, vectorizer, and DistilBERT weights | 1 day once files arrive |
| 5 | Tab 3: image detector | Ananya's ResNet18 and fusion heads per size, plus her frequency-feature code | 1 day once files arrive |
| 6 | Polish, phone layout check, QR test, warm-up procedure, smoke test per tab | All above | 0.5 day |

If teammates' files do not arrive in time, ship tabs 1, 4, and 5 for SARD
and show tabs 2 and 3 as "coming soon" with their recorded results and
rows, not as live models. Do not retrain their models ourselves for the
demo; a retrained model is not their model.

## 7. Risks

- **Cold start during the session.** Warm the Space 10 minutes before;
  keep a recorded screen capture as a fallback.
- **The laya package resolves the wrong version.** It must install from the
  pinned git commit, not PyPI; the v1 audit flagged this. Smoke-test the
  first boot.
- **CPU speed.** If a LAYA run takes too long, show the two questions'
  results first and the before/after comparison second.
- **Mixed versions on the Space.** v1 is live; build v2 in a second Space
  (for example `laya-misinfo-demo-v2`), swap the poster QR only after it
  passes the smoke test.

## 8. Decisions for the owner

1. Ask Harika and Ananya for their trained weights and preprocessing code
   today (text: vectorizer, SVM with Platt scaling, DistilBERT checkpoint;
   image: ResNet18 and the four fusion heads, plus the frequency features).
2. Build v2 as a new Space and keep v1 untouched, or update v1 in place.
   Recommended: new Space.
3. Which example images and texts are allowed on a public page (licenses).
4. The Space's visibility: public (needed for the poster QR).

## 9. What the build session will need

- Network access to huggingface.co (blocked in this session; requested at
  build time).
- A Hugging Face write token, entered through the secure credential form,
  never pasted into chat.
- The teammates' files, added to the repo or uploaded to a private Hub
  repo the Space can read.
