#!/usr/bin/env python3
"""Verify the adopted raw-equivalent thresholds (fix 3, 2026-11-29).

Reads the adopted fit files in v2_probe (thresholds converted to
raw-space equivalents of the tempered originals, finding e1332992),
applies them RAW through the tempered rescoring's own verdict
machinery, and asserts every arm read equals the rescoring's
specified-rule (tempered) reads in tempered_rescoring_results.json,
field for field.
"""
import importlib.util
import json
from pathlib import Path

HOME = Path.home()
V2 = HOME / "workspace/misinfo_run/v2_probe"
spec = importlib.util.spec_from_file_location(
    "tr", HOME / "workspace/misinfo_run/math_audits/tempered_rescoring.py")
tr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tr)  # loads FIT_B / FIT_W from the adopted files

res = json.loads(
    (HOME / "workspace/misinfo_run/math_audits/tempered_rescoring_results.json").read_text())

order = [json.loads(l)["id"] for l in open(V2 / "probe_items.jsonl")]
A = tr.load("preds_stageA_300.jsonl")
B = tr.load("preds_stageB_300.jsonl")
W = tr.load("preds_wiki_300.jsonl")
S = tr.load("preds_scale_probe_300.jsonl", base=V2 / "uplift")
items = [i for i in order if i in A["P0"] and i in B["P0"] and i in W["P0"] and i in S["P0"]]
assert len(items) == 300

mine = {
    "stageB": {a: tr.arm_read(B[a], items, tr.make_verdict(tr.FIT_B, False))
               for a in ("P0", "P1A", "P2A", "P1B")},
    "armW": {a: tr.arm_read(W[a], items, tr.make_verdict(tr.FIT_W, False))
             for a in ("P0", "P1A")},
}
for stage in mine:
    for arm in mine[stage]:
        assert mine[stage][arm] == res["tempered"][stage][arm], (stage, arm)
        r = mine[stage][arm]
        print(f"MATCH {stage} {arm}: headline {r['acc_headline']:.4f}, "
              f"uncertain {r['n_uncertain']}, lost {r['lost_correct']}")
print("PASS: raw application of the adopted fit files reproduces the "
      "rescored (specified-rule) rows exactly, all six arms, all fields.")
