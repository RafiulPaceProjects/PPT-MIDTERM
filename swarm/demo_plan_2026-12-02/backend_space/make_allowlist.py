"""Build confirmation_items.json for the demo engine. Run on the VM that holds
the stored per-item file. It keeps only partition == "confirmation" (the 300
validation items in no development roster), exactly as the MJ1 pass did.

    python3 make_allowlist.py ~/workspace/misinfo_run/mainrun_artifacts/data/<...>/paired.predictions.jsonl

Field names below follow the MJ1 script's reading of that file; check them
against one row before running, and fix any that differ. The script refuses
to write unless it finds exactly 300 confirmation rows.
"""
import json
import sys
from pathlib import Path

src = Path(sys.argv[1])
rows = [json.loads(l) for l in open(src) if l.strip()]
conf = [r for r in rows if r.get("partition") == "confirmation"]
if len(conf) != 300:
    sys.exit(f"Expected 300 confirmation rows, found {len(conf)}. Nothing written.")
out = []
for r in conf:
    out.append({
        "id": str(r["id"]),
        "text": r["text"],
        "image_path": r["image_path"],
        "gold": r["gold"],
        # the recorded answer of the winner on this item ("uncertain" when the questions disagreed)
        "recorded": {"after": r.get("headline_label") or r.get("recorded")},
    })
Path(__file__).with_name("confirmation_items.json").write_text(json.dumps(out, indent=1))
print(f"wrote {len(out)} items")
