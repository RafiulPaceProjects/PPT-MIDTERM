# Can the whole app run on Hugging Face? Yes. How it fits together.
# 2026-12-02. Checked against the Hub through the HF connector.

## Two Spaces

| Space | Kind | Does | Cost |
|---|---|---|---|
| `laya-demo` (front end) | Static (`sdk: static`), the file `prototype/index.html` | Everything the visitor sees, light and dark, desktop and phone. Never sleeps. | Free |
| `laya-demo-engine` (back end) | Gradio on ZeroGPU, the folder `backend_space/` | Runs LAYA live: base `thaitea/laya-vision@f2fe3c12` and your fine-tuned `RafiulHaiderbro/laya-vision-fullft-mmfakebench` / `-newsclippings`, with the study's verbatim question packs. API endpoints: `/laya`, `/replay`, `/replay_list`, `/text`, `/image`, `/health` | Free with PRO; GPU time comes from each visitor's own daily quota |

The front end calls the engine with `@gradio/client`, loaded only when a
visitor presses Run. If the engine is asleep or slow, the page says so in
three real stages and falls back to the recorded results after 30 seconds.

## Live data from the Hub, and its limits

| Dataset | Hub repo | Live in the demo |
|---|---|---|
| MMFakeBench | `liuxuannan/MMFakeBench` (gated, CC BY 4.0) | Yes, through the engine only, using an `HF_TOKEN` Space secret after you accept the dataset's terms. Only the clean confirmation 300 validation items (`confirmation_items.json`, built by `make_allowlist.py` on the VM). Never the 490 training items, never the closed test set. |
| VERITE | `stefpapad/VERITE` (gated, manual; viewer errors) | No: recorded results only |
| NewsCLIPpings | third-party mirror only; VisualNews images | No images shown |
| WELFake, CIFAKE | public mirrors, licence not stated | Possible once licences are checked |
| LIAR | `ucsbai/liar` (licence unknown, no viewer) | Recorded results only |

## Harika's and Ananya's models

Their screens are in the demo now, with their recorded results and names.
Live runs need their weights on the Hub. When they publish (for example
`<their-account>/welfake-svm-distilbert` and `<their-account>/fusion-clip-dinov2`),
set `TEXT_MODEL_REPO` and `IMAGE_MODEL_REPO` on the engine and wire the two
stub functions in `app.py`.

## Deploy steps (owner, in order)

1. Accept the terms on `liuxuannan/MMFakeBench` with your account.
2. On the VM: `python3 make_allowlist.py <path to paired.predictions.jsonl>`;
   it refuses to write unless it finds exactly 300 confirmation rows.
3. Create the Space `laya-demo-engine` (Gradio, ZeroGPU hardware), upload
   `backend_space/` plus `confirmation_items.json`, add the `HF_TOKEN` secret.
4. Smoke test: `/health` shows 300 replay items; run one replay and check
   that the live answer matches the recorded run.
5. Create the Space `laya-demo` (static), upload `prototype/index.html`.
6. Point the poster QR at `laya-demo` only after step 4 passes.

## Not yet verified

- The engine has not run: this session cannot reach huggingface.co, and the
  connector has no write tools. Syntax is checked; behaviour is not.
- The field names in `make_allowlist.py` follow the MJ1 script; check one
  row of the stored file before running it.
- `@gradio/client@1.8.0` from jsdelivr: confirm the version on first deploy.

## Step-by-step pipelines in each section (added 2026-12-02)

Each section has a "Try it" panel that animates the model's real steps one
at a time. Every step is tagged with where its value came from:
"computed here" (runs in the visitor's browser), "from the engine" (the
live Space), "from the record" (stored results), or "illustrative · engine
not connected". A step never shows an invented value without that last tag.

| Section | Steps | Real today, in the browser | Needs the engine |
|---|---|---|---|
| Text (Harika) | clean text, weighted words, SVM, DistilBERT, average and cut, agreement | cleaning, word counts | SVM, DistilBERT and ensemble probabilities |
| Image (Ananya) | four sizes, 2D Fourier magnitude, frozen CLIP and DINOv2, P(generated) per size, record note | resizing, Fourier spectrum | feature extraction and scores |
| LAYA (Rafiul) | input, Question 1, Question 2, arbitration, evidence gate | none | all, from `/laya` and `/replay` |

The engine's return shapes for the text and image endpoints are written in
`backend_space/app.py` next to the stub functions.
