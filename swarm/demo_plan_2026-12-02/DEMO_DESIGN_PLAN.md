# Demo design plan: honest, and 10x
# 2026-12-02. Plan only; nothing is built.
# Method: five researcher agents (smaller model, web research), each arguing
# one perspective; the orchestrator weighed their arguments against each other
# and against the Hugging Face Spaces docs (read live through the HF
# connector). Agent claims marked unverified by the agents stay unverified.
# Companion to DEMO_PLAN.md in this folder (models, fixes, build order).

---

## 1. The design thesis

**Honesty is the spectacle.** Most model demos animate a confident answer.
This one animates the moment a model says "I am not sure", counts it, and
shows what that honesty cost. Every motion carries a fact; nothing moves
for decoration. If a visitor remembers one image, it is 2,059 correct
answers lighting up as the ones LAYA held back.

## 2. The panel, and how each argument was settled

| Voice | Strongest argument | Settled as |
|---|---|---|
| Exemplar hunter | Steal Google PAIR's "confidently incorrect" disagreement zones, Transformer Explainer's live in-browser model, and the Pudding's guided-then-free structure | Adopted: guided walk first, free exploration after; the two LAYA questions drawn as two lanes that visibly split |
| 3D engineer | Static Space front end with three.js + GSAP, calling a Gradio backend; one hero scene in 8 days | Adopted, scope capped at two 3D scenes |
| Integrity skeptic | Motion and 3D make results look finished and certain; an upload box reads as "this tool checks if an image is fake" | Adopted as red lines (section 7); uploads demoted behind a replay mode and a label |
| Visitor critic | Nobody waits for 3D on conference wifi; first useful screen in under 2 s, 3D only after a tap | Adopted: static first paint, 3D lazy-loaded, full 2D path for everything |
| ML reviewer | Every number must open to its file, rows, and hash; never let anyone tune a threshold on the closed test set | Adopted: provenance drawer on every number; test set shown as a locked, recorded run |

**Where they disagreed, and the call made:**

1. *Heavy 3D vs speed.* The engineer wanted a 3D hero; the visitor critic
   objected to load time. **Call:** the landing screen is static HTML with the
   answer already on it; 3D loads in the background and plays on tap.
2. *Live uploads vs replay.* The owner wants a live system; the skeptic
   suggested no uploads at all. **Call:** replay of real benchmark items with
   known labels is the default; live upload is a second mode, labelled
   "benchmark-label prediction, not a verdict on this image", and its first
   output is decided or uncertain.
3. *Interactive threshold vs closed test set.* The exemplar hunter wanted a
   threshold scrubber; the reviewer called it a test re-read. **Call:** the
   scrubber, if built, runs only on validation or confirmation rows that the
   record marks clean; the test set appears only as a fixed, locked point.
   It also needs a per-item score column in the stored files; check
   `swarm/provenance/PATH_MANIFEST.md` before promising it.
4. *CPU vs ZeroGPU.* The engineer noted LAYA already runs on CPU in seconds.
   **Call:** ZeroGPU backend (free with PRO, about a second per run, quota
   charged to each visitor, not to you), with recorded results as the
   fallback whenever the backend is asleep, queued, or out of quota. A paid
   always-on CPU Space ($0.03/hour) would cost about $6.50 to the poster
   session, over the study's $3.00 cap.

## 3. What Hugging Face allows (from the docs, read live)

- **Static Space:** any HTML/JS, including three.js; optional build step
  (`app_build_command: npm run build`); free; served without compute, so it
  never sleeps.
- **Gradio Space:** Python and models; needs a paid plan to create (PRO
  covers it); free CPU hardware is 2 vCPU, 16 GB, sleeps after 48 hours idle.
- **ZeroGPU:** Gradio only; `@spaces.GPU`; half (48 GB) or full (96 GB)
  RTX Pro 6000 Blackwell; 60 s default per call; PRO can host 10. Daily
  quota per visitor: 2 min unauthenticated, 5 min free, 40 min PRO; beyond
  that $1 per 10 minutes.
- **Every Gradio Space is an API**, callable from a web page with
  `@gradio/client`, including queue position while waiting.
- Unverified, test on day 1: cross-origin calls from the static Space to the
  Gradio Space (the engineer flagged this; fallback is a same-origin Gradio
  page with custom HTML).

## 4. Architecture

```
Poster QR ──> Static Space "laya-demo" (three.js + GSAP, no build server)
                 │  loads instantly; reads results.json (recorded runs,
                 │  every number with file, rows, hash)
                 │
                 └─ on "Run live" only ──> Gradio Space "laya-engine"
                                            (ZeroGPU; LAYA base + 2 fine-tuned;
                                             later: text and image models)
                                            returns both answers + probabilities
```

The existing v1 Space stays up as the plain fallback link.

## 5. The screens

### S0. Landing (static, first paint under 2 s)
- The claim in one line. Under it, one real benchmark item (validation, not
  test) already resolved, showing LAYA's two answers disagreeing and the word
  "uncertain" counted, not hidden.
- The three numbers, always together: **63.7% decided · 2,059 correct
  answers held back · error 0.361 on decided items [0.350, 0.373]**.
- One button: "Watch LAYA decide". A second: "Check our work".

### S1. Watch LAYA decide (3D hero, the architecture from the paper)
- The paper's figure, built as layered depth: image and caption enter; the
  vision tower is grey with a lock (frozen); the language encoder and the
  two-layer decision head glow (trained); the head splits into two lanes,
  the choice question and the noul screen.
- The item travels through. At arbitration the lanes either merge into a
  verdict, or visibly split, and "uncertain" takes the screen with its own
  counter. That split is the hero moment.
- Each stage shows what it produced: probability bars per class, P(fake),
  and the rule filled in ("choice says fake-side: no; P(fake) 0.61 >= 0.5:
  yes; they disagree, so uncertain").
- Controls: play, step back, step forward. Reduced motion: the same stages
  as a static stepper.

### S2. Every item, counted (3D, the standard as a picture)
- 9,999 particles, one per MMFakeBench test item (the recorded run; no
  images shown, no re-scoring), fall into four bins: decided right 4,070,
  decided wrong 2,303, held back right 2,059, held back wrong 1,567. Each
  bin is labelled with its count and a shape, never colour alone.
- Toggle "count uncertain as wrong" vs "as right": the headline moves
  (0.4070 vs 0.6130 accuracy), showing how much abstention hides.
- Tap a particle: item ID, gold label, both recorded answers, which question
  disagreed, and the source file with its hash. A lock badge: "closed test
  set, scored once, recorded run".
- The forced-choice line stays visible: macro-F1 0.6020 (baseline 0.2037),
  below MMD-Agent's 0.615.

### S3. Three detectors, three ways to fail
- The four-axis grid as raised tiles: one row per detector, one column per
  axis; the three orange failure tiles stand out (orange plus a triangle and
  a word). The typical reviewed system sits as a faint row beneath.
- Tap a tile for its proof: text bars with calibration abroad; the image
  slope chart (0.886 inside, 0.427 outside); LAYA ranking 0.84 on
  MMFakeBench beside 0.47 to 0.54 on the other two, never one without the
  other.

### S4. Try it (live, behind a button)
- **Replay mode (default):** pick a validation item with a known label;
  LAYA runs live, before and after training side by side; the live answer is
  checked against the recorded answer for the same item, and any mismatch is
  shown.
- **Your own image mode:** upload plus caption; a fixed banner: "Predicts a
  benchmark label. Not a fact-check. Nothing is stored." First output is
  decided or uncertain; the gate line says whether the evidence gate would
  retrieve, without retrieving.
- While waiting: queue position from the backend, elapsed seconds, and the
  recorded result for a similar replay item. Timeout after 30 s with a clear
  message.
- Text and image detectors join here when Harika's and Ananya's weights
  arrive; until then their tabs show recorded results only, labelled so.

### S5. Check our work
- Every number on every screen opens a drawer: what it is, split, n, source
  file, row count, hash, script that produced it.
- Errata shown, not buried (for example the validation AUC 0.9302 vs 0.9303
  computation-order note, and that 0.9302 is retired as a held-out read).
- Limits: MMD-Agent above LAYA; test set closed; single seed; second human
  check of the review pending; ranking fix registered, not run.

## 6. Motion and look

- One accent (Okabe-Ito vermillion) means "where it broke" and nothing else;
  blue means a home read; grey everything else. Same as the poster.
- Motion vocabulary, kept small: travel (an item moving through stages),
  split (two lanes diverging), settle (particles into bins). Ease-out, under
  600 ms per step, no looping attract animation.
- Type: one sans family, large numbers, every number labelled in words.
- Performance: no 3D library on first paint; total JS for first paint under
  about 150 KB; 3D assets under 1 MB, loaded after first paint; device pixel
  ratio capped (1 on phones); render loop paused when hidden; WebGL feature
  check with a 2D fallback. (Budgets are the visitor critic's proposals,
  partly from older web.dev guidance; measure on a real mid-range phone.)
- Accessibility: prefers-reduced-motion gives the static stepper; every
  animation has pause; nothing relies on colour alone; text contrast at
  least 4.5:1.

## 7. Red lines (the demo never does these)

1. Never presents itself as a fact-checker.
2. Never shows LAYA leading MMFakeBench, or 0.6020 without 0.615 in view.
3. Never shows 0.84 ranking without 0.47 to 0.54 beside it.
4. Never shows 0.7389, 0.9302 (as held-out), 0.4725, or 0.7571.
5. Never says evidence improves accuracy or the recipe transfers.
6. Never shows a headline score without its decided fraction.
7. Never lets anyone tune anything on the closed test set.
8. Never shows MMFakeBench test images, or images whose licence forbids it.
9. Never animates a number without its label, or uses a hand-picked example
   without saying how it was picked.

## 8. Build order (SARD 2026-12-11)

| Day | Work |
|---|---|
| 1 | Fix v1 problems (DEMO_PLAN.md); backend Space on ZeroGPU serving LAYA; test cross-origin call from a static page |
| 2 | results.json built from stored files, with provenance for every number; S0 and S5 (static) |
| 3 to 4 | S1, the 3D architecture walk, with the static stepper fallback |
| 5 | S2, the 9,999 particles, with drill-down |
| 6 | S3 grid and proofs; S4 replay and upload modes |
| 7 | Phone testing, reduced motion, warm-up procedure, QR swap |
| 8 to 9 | Buffer; text and image detectors if weights have arrived |

If time runs short, cut in this order: S2 particles become a flat bar;
S1 becomes the static stepper; never cut S5.

## 9. Higgsfield

- Not needed for the build. GPU rental (71 to 197 credits/hour) is not
  needed: ZeroGPU covers live runs.
- Useful for one thing: rendered mockups of S0 to S4 before building,
  about 0.75 credits each (about 4 to 5 credits for the set, from a 2,562
  credit balance). Only with the owner's go-ahead.

## 10. Sources the panel cited (as reported; most read from search
snippets, not opened in full)

- Google PAIR, uncertainty explorable: https://pair.withgoogle.com/explorables/uncertainty-ood/
- Transformer Explainer: https://poloclub.github.io/transformer-explainer
- Distill, interactive articles: https://distill.pub/2020/communicating-with-interactive-articles/
- Mitchell et al., Model Cards: https://arxiv.org/abs/1810.03993
- El-Yaniv and Wiener, selective classification (risk-coverage): https://jmlr.org/papers/v11/el-yaniv10a.html
- Zeno, slice-based evaluation: https://arxiv.org/abs/2302.04732
- WCAG, animation from interactions: https://w3.org/WAI/WCAG21/Understanding/animation-from-interactions
- web.dev, Core Web Vitals thresholds: https://web.dev/articles/defining-core-web-vitals-thresholds
- Gradio HTML guide: https://www.gradio.app/guides/custom_HTML_components
- Hugging Face docs (read live): hub/spaces-sdks-static, hub/spaces-zerogpu,
  hub/spaces-api-endpoints, hub/spaces-overview
