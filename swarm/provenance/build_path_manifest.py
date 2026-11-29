#!/usr/bin/env python3
"""Build PATH_MANIFEST from the E-D path census output.

Reads exp_d_path_census_out.json (the census of record), hashes every
stored copy of each unique file, and writes the durable manifest.
The prediction files themselves are never modified.
"""
import hashlib
import json
from pathlib import Path

ROOT = Path.home() / "workspace/misinfo_run"
CENSUS = ROOT / "exp_d_path_census_out.json"
OUTDIR = ROOT / "swarm_tests" / "provenance"

SCORE_VARIABLE = {
    "P1_predict": (
        "choice probabilities: softmax over permutation-averaged logits at "
        "per-type temperatures forced to 1.0 (stored field: probabilities; "
        "argmax stored as predicted_label). fake_probability: the noul "
        "question's p[1], at T = 1 equal to sigmoid(z_true - z_false)"
    ),
    "P2_training_tempered": (
        "p = softmax(logits / T_qtype) on label-order logits averaged over "
        "orders (collect_logits); T_qtype fitted on a calibration split by "
        "LBFGS minimizing soft cross-entropy, clamped to [0.1, 10] "
        "(metrics_from)"
    ),
    "P3_captured_gap": (
        "stored gap g = z[1] - z[0] on pre-temperature, permutation-averaged "
        "(k = 2) noul logits captured outside predict, with p_T1 = "
        "sigmoid(g); scored probability p = sigmoid(g / T), T fitted per "
        "variant by selection-set NLL (drill_score2)"
    ),
    "UNIDENTIFIABLE": "none: the file carries no probability fields",
}

PATH_NAME = {
    "P1_predict": "P1, the predict path",
    "P2_training_tempered": "P2, the training-side tempered path",
    "P3_captured_gap": "P3, the captured-gap path",
    "UNIDENTIFIABLE": "unidentifiable (no probability fields)",
}


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    census = json.loads(CENSUS.read_text())
    entries = []
    for i, f in enumerate(census["files"], 1):
        paths = f["paths"]
        hashes = {}
        for rel in paths:
            p = ROOT / rel
            hashes[rel] = sha256(p) if p.exists() else None
        uniq = set(hashes.values())
        assert len(uniq) == 1 and None not in uniq, (i, hashes)
        # canonical copy: prefer a path outside pulled_pod / staging trees
        canon = next(
            (r for r in paths if "pulled_pod" not in r and "staging" not in r),
            paths[0],
        )
        entries.append(
            {
                "n": i,
                "file": canon,
                "all_copies": paths,
                "path": PATH_NAME[f["class"]],
                "path_class": f["class"],
                "score_variable": SCORE_VARIABLE[f["class"]],
                "rows": f["rows"],
                "sha256": hashes[canon],
                "copies_verified_same_hash": len(paths),
                "names_own_path_in_file": f["names_own_path"],
            }
        )
    assert len(entries) == census["n_unique_files"] == 53, len(entries)
    counts = {}
    rows = {}
    for e in entries:
        counts[e["path_class"]] = counts.get(e["path_class"], 0) + 1
        rows[e["path_class"]] = rows.get(e["path_class"], 0) + e["rows"]
    assert counts == census["counts_by_class"], (counts, census["counts_by_class"])
    assert rows == census["rows_by_class"], (rows, census["rows_by_class"])
    total_rows = sum(rows.values())
    assert total_rows == 52135, total_rows

    manifest = {
        "title": "Path manifest: every stored prediction file, its probability path, and its score variable",
        "date": "2026-11-29",
        "source": "E-D probability-path census (DEEP_IDEA_MATH_PHYSICS_2026-11-29.md, experiment E-D; exp_d_path_census_out.json)",
        "finding": "8dd39b68 (census); c6ccc90d (the five paths)",
        "rule": (
            "Citation rule adopted with this manifest: no probability from "
            "this study is quoted without its path (P1 to P5) and, where a "
            "threshold is involved, its score variable. P4 (re-tempering a "
            "stored P1 probability for AUC and ECE reports) and P5 (the "
            "fit-space threshold path) store no prediction rows; their "
            "artifacts are v2_probe/noul_report.json (P4) and the two fit "
            "files (P5), named in the census output."
        ),
        "n_files": len(entries),
        "counts_by_class": counts,
        "rows_by_class": rows,
        "total_rows": total_rows,
        "files_naming_own_path": 0,
        "entries": entries,
    }
    (OUTDIR / "PATH_MANIFEST.json").write_text(json.dumps(manifest, indent=1))

    lines = [
        "# Path manifest: stored prediction files and their probability paths",
        "",
        "Written 2026-11-29 under the owner's fix order of 17:52 ET, from the",
        "E-D probability-path census (DEEP_IDEA_MATH_PHYSICS_2026-11-29.md;",
        "research-brain finding 8dd39b68). The census classified every unique",
        "stored prediction file by the computation that produced its",
        "probabilities (the five paths of the vision teardown, finding",
        "c6ccc90d). No prediction file was modified; this manifest is the",
        "stamp. Hashes were recomputed for every stored copy of every file",
        "at manifest time and all copies of a file agree.",
        "",
        "Citation rule adopted with this manifest: no probability from this",
        "study is quoted without its path (P1 to P5) and, where a threshold",
        "is involved, its score variable. P4 (re-tempering a stored P1",
        "probability for AUC and ECE reports) and P5 (the fit-space",
        "threshold path) store no prediction rows; their artifacts are",
        "v2_probe/noul_report.json (P4) and the two calib fit files (P5).",
        "",
        f"Files: {len(entries)} unique, {total_rows} rows in total.",
        "By path: P1 (predict) 28 files, 19,913 rows; P2 (training-side",
        "tempered) 11 files, 29,892 rows; P3 (captured gap) 13 files, 2,120",
        "rows; unidentifiable 1 file, 210 rows (preds_pilot30.jsonl carries",
        "no probability fields). Files naming their own path in their own",
        "fields: 0 of 53.",
        "",
        "| # | File (canonical copy) | Path | Rows | sha256 (first 16) |",
        "|---|---|---|---|---|",
    ]
    for e in entries:
        lines.append(
            f"| {e['n']} | {e['file']} | {e['path']} | {e['rows']} | {e['sha256'][:16]} |"
        )
    lines += ["", "## Score variables by path", ""]
    for cls in ("P1_predict", "P2_training_tempered", "P3_captured_gap", "UNIDENTIFIABLE"):
        lines.append(f"- **{PATH_NAME[cls]}**: {SCORE_VARIABLE[cls]}")
    lines += [
        "",
        "The full record, with every stored copy's path and the complete",
        "hash of each file, is PATH_MANIFEST.json beside this file.",
        "Generated by build_path_manifest.py beside this file; rerunning it",
        "recomputes every hash and re-asserts the census counts.",
        "",
    ]
    (OUTDIR / "PATH_MANIFEST.md").write_text("\n".join(lines))
    print("OK", len(entries), "files,", total_rows, "rows; counts", counts)


if __name__ == "__main__":
    main()
