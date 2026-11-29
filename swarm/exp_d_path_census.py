#!/usr/bin/env python3
"""Experiment D: the probability-path census, 2026-11-29.

For every stored prediction file on this VM, identifies which
of the five probability computations (vision teardown, Part 1.3)
produced it, or marks it unidentifiable, and counts.

Method: files are found by name (preds_*.jsonl, capture_*.jsonl,
*.predictions.jsonl) under ~/workspace/misinfo_run, deduplicated
by sha256 (the pulled_pod tree and the staging copies repeat the
same content), and classified from their own fields:
  rows carrying variants with a gap and p_T1  -> P3 (captured-gap)
  paired.predictions.jsonl under mainrun_artifacts -> P2
    (training-side tempered path; the files are the trainer's
    paired reads, probabilities at fitted per-type temperatures)
  rows carrying probabilities and fake_probability -> P1 family
    (the predict path; the judging scripts on file, judge_pilot.py
    and drill_judge.py, force temperatures to 1.0 before judging)
  anything else -> UNIDENTIFIABLE from its fields
Self-identification check: a file names its own path only if a
row carries a field that states the temperature or the path.
model_provenance (checkpoint id, prompt format version) does not
count: it names the weights, not the computation.
P4 and P5 produce no prediction files: P4's artifacts are AUC
and ECE reports, P5's are fit files; both are counted separately.
"""
import hashlib
import json
from pathlib import Path

ROOT = Path.home() / "workspace/misinfo_run"
SKIP_DIRS = {"__pycache__", ".git", "searxng-src"}


def candidates():
    seen = {}
    for pat in ("preds_*.jsonl", "capture_*.jsonl", "*.predictions.jsonl"):
        for p in ROOT.rglob(pat):
            if any(part in SKIP_DIRS for part in p.parts):
                continue
            h = hashlib.sha256(p.read_bytes()).hexdigest()
            seen.setdefault(h, []).append(str(p.relative_to(ROOT)))
    return seen


def first_row(p):
    for l in open(p):
        if l.strip():
            return json.loads(l)
    return {}


def classify(path, row):
    variants = row.get("variants")
    if isinstance(variants, dict) and variants:
        v0 = next(iter(variants.values()))
        if isinstance(v0, dict) and "gap" in v0 and "p_T1" in v0:
            return "P3_captured_gap"
    if path.name == "paired.predictions.jsonl":
        return "P2_training_tempered"
    if "probabilities" in row and "fake_probability" in row:
        return "P1_predict"
    return "UNIDENTIFIABLE"


def names_own_path(row):
    keys = set(row.keys())
    if any("temperature" in k or k in ("path", "prob_path") for k in keys):
        return True
    ra = row.get("raw_answers") or {}
    return any(isinstance(v, dict) and "temperature" in v for v in ra.values())


def main():
    seen = candidates()
    files = []
    counts = {}
    total_rows = {}
    for h, paths in sorted(seen.items()):
        rep = ROOT / sorted(paths)[0]
        row = first_row(rep)
        cls = classify(rep, row)
        n = sum(1 for l in open(rep) if l.strip())
        counts[cls] = counts.get(cls, 0) + 1
        total_rows[cls] = total_rows.get(cls, 0) + n
        files.append({"class": cls, "rows": n,
                      "paths": sorted(paths),
                      "names_own_path": names_own_path(row)})
    n_self = sum(1 for f in files if f["names_own_path"])
    out = {"n_unique_files": len(files), "counts_by_class": counts,
           "rows_by_class": total_rows,
           "n_files_naming_own_path": n_self,
           "share_naming_own_path":
               (n_self / len(files)) if files else None,
           "p4_artifacts": ["v2_probe/noul_report.json (report, "
                            "no prediction rows)"],
           "p5_artifacts": ["v2_probe/stageb_calib_fit.json",
                            "v2_probe/wiki_calib_fit.json",
                            "(fit files; P5 stores no predictions, "
                            "its reads live in result files)"],
           "files": files}
    print(json.dumps(out, indent=1))
    with open("exp_d_path_census_out.json", "w") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
