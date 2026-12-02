"""LAYA demo engine: the model back end for the static demo front end.

Runs as a Gradio Space on ZeroGPU. Every endpoint is also an API, which the
static front end calls with @gradio/client. Rules kept here, in code:
  - the questions are the study's verbatim packs (packs.py);
  - replay items come only from the clean confirmation 300 of the MMFakeBench
    validation split (never the 490 training items, never the closed test set);
  - nothing a visitor uploads is stored;
  - text and image detectors answer only once their published weights exist.
"""
import json
import os
from pathlib import Path

import gradio as gr

try:
    import spaces  # ZeroGPU; the decorator is a no-op elsewhere
    GPU = spaces.GPU(duration=30)
except Exception:  # local run without the spaces package
    def GPU(fn):
        return fn

from packs import PACKS, BASE_MODEL, BASE_REVISION

HERE = Path(__file__).parent
MMFB_REPO = "liuxuannan/MMFakeBench"          # gated, CC BY 4.0; read with the Space's HF_TOKEN secret
# Built by the owner from the stored per-item file (see make_allowlist.py):
# the 300 validation items in no development roster, with their recorded answers.
ALLOW = json.loads((HERE / "confirmation_items.json").read_text()) if (HERE / "confirmation_items.json").exists() else []
TEXT_REPO = os.environ.get("TEXT_MODEL_REPO", "")    # Harika's published weights, when they exist
IMAGE_REPO = os.environ.get("IMAGE_MODEL_REPO", "")  # Ananya's published weights, when they exist
GATE_MARGIN = 0.20   # registered EvidenceGate knob (PSEUDOCODE.md block 3)

_models = {}


def _load(pack_key, slot):
    key = (pack_key, slot)
    if key not in _models:
        import laya
        if slot == "before":
            _models[key] = laya.load_vlm(BASE_MODEL, revision=BASE_REVISION)
        else:
            _models[key] = laya.load_vlm(PACKS[pack_key]["after_repo"], revision="main")
    return _models[key]


def _decide(pack_key, probs, fake_p):
    pack = PACKS[pack_key]
    ranked = sorted(probs.items(), key=lambda kv: kv[1], reverse=True)
    label = ranked[0][0]
    margin = ranked[0][1] - (ranked[1][1] if len(ranked) > 1 else 0.0)
    choice_fake = label in pack["fake_labels"]
    noul_fake = fake_p >= pack["noul_threshold"]
    agree = choice_fake == noul_fake
    return {
        "question_1_label": label,
        "question_1_probabilities": probs,
        "question_2_p_fake": fake_p,
        "threshold": pack["noul_threshold"],
        "agree": agree,
        "recorded": label if agree else "uncertain",
        "gate_would_retrieve": (margin < GATE_MARGIN) or (not agree),
        "margin": margin,
    }


@GPU
def laya_run(image, caption, pack_key="mmfakebench", slot="after"):
    """One pair through LAYA: both typed questions, then the arbitration rule."""
    if image is None or not (caption or "").strip():
        return {"error": "Give both an image and its caption."}
    if pack_key not in PACKS or slot not in ("before", "after"):
        return {"error": "Unknown pack or slot."}
    agent = _load(pack_key, slot)
    res = agent.predict({"context": caption.strip(), "image": image}, PACKS[pack_key]["questions"])
    probs = {k: float(v) for k, v in res["answers"]["native"]["probabilities"].items()}
    out = _decide(pack_key, probs, float(res["answers"]["fake"]["noul"]))
    out.update({"pack": pack_key, "slot": slot, "served_temperature": 1.0,
                "scope": "Predicts a benchmark label. Not a fact-check. Nothing is stored."})
    return out


def replay_list():
    """The clean replay items: ids, captions, gold labels (no images in the list)."""
    return [{"id": r["id"], "caption": r["text"], "gold": r["gold"]} for r in ALLOW]


def _image_for(item):
    from huggingface_hub import hf_hub_download
    from PIL import Image
    path = hf_hub_download(MMFB_REPO, item["image_path"], repo_type="dataset",
                           token=os.environ.get("HF_TOKEN"))
    return Image.open(path).convert("RGB")


def replay_run(item_id, slot="after"):
    """Run LAYA live on a clean validation item and compare with the recorded run."""
    item = next((r for r in ALLOW if r["id"] == item_id), None)
    if item is None:
        return {"error": "Not a replay item. Only the clean confirmation 300 are served."}
    live = laya_run(_image_for(item), item["text"], "mmfakebench", slot)
    rec = item.get("recorded", {}).get(slot)
    live["gold"] = item["gold"]
    live["recorded_run"] = rec
    live["matches_recorded"] = (rec is not None and rec == live.get("recorded"))
    return live


def text_run(text):
    if not TEXT_REPO:
        return {"status": "not_published",
                "message": "The text detector's weights are not published yet. Recorded results are shown instead."}
    # Wire Harika's published weights here. Return shape the front end animates:
    # {"status": "ok", "svm": P(fake), "distilbert": P(fake)}
    return {"status": "todo", "message": "Text weights are configured but not wired yet."}


def image_run(image):
    if not IMAGE_REPO:
        return {"status": "not_published",
                "message": "The image detector's weights are not published yet. Recorded results are shown instead."}
    # Wire Ananya's published fusion heads here. Return shape the front end animates:
    # {"status": "ok", "scores": {"32": p, "64": p, "128": p, "224": p}, "resnet18": p}
    return {"status": "todo", "message": "Image weights are configured but not wired yet."}


def health():
    return {"ok": True, "replay_items": len(ALLOW), "text_model": bool(TEXT_REPO), "image_model": bool(IMAGE_REPO)}


with gr.Blocks(title="LAYA demo engine") as demo:
    gr.Markdown("API back end for the LAYA research demo. The visitor-facing page is the static demo Space.")
    with gr.Row():
        img = gr.Image(type="pil", label="Image")
        cap = gr.Textbox(label="Caption")
    pack = gr.Dropdown(list(PACKS), value="mmfakebench", label="Pack")
    slot = gr.Radio(["before", "after"], value="after", label="Weights")
    out = gr.JSON(label="Result")
    gr.Button("Run LAYA").click(laya_run, [img, cap, pack, slot], out, api_name="laya")
    rid = gr.Textbox(label="Replay item id")
    gr.Button("Replay").click(replay_run, [rid, slot], out, api_name="replay")
    gr.Button("List replay items").click(replay_list, None, out, api_name="replay_list")
    txt = gr.Textbox(label="Text (text detector)")
    gr.Button("Text").click(text_run, txt, out, api_name="text")
    gr.Button("Image detector").click(image_run, img, out, api_name="image")
    gr.Button("Health").click(health, None, out, api_name="health")

if __name__ == "__main__":
    demo.queue(max_size=32).launch()
