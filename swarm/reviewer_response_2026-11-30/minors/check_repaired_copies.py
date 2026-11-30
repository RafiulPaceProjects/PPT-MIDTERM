"""Hash-equality check for the M2 repaired code (referee minor 3).

The canonical copies live in reviewer_m2/. Every other location
that once held a copy now holds a pointer file. This check fails
(exit 1) if a canonical file's hash differs from the recorded
value, or if a full copy reappears anywhere else in the repo
with a different hash. Run from anywhere; paths are repo-relative.
"""
import hashlib
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
CANONICAL = {
    "swarm/reviewer_response_2026-11-29/reviewer_m2/LAYA_Colab_Runs_REPAIRED.ipynb":
        "72c7e7672afe08ea0cc6fec6a2347a1bed8b1789e01895660f75758586f18303",
    "swarm/reviewer_response_2026-11-29/reviewer_m2/run_run2_fixed_repaired.py":
        "37705ec56d6d5dadcdca2d973b63e2adad02a0624209c9e8081f8d8c6309a0ba",
}
NAMES = {Path(p).name for p in CANONICAL}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    bad = []
    for rel, want in CANONICAL.items():
        got = sha(REPO / rel)
        print(f"canonical {rel}: {got[:12]} {'OK' if got == want else 'MISMATCH'}")
        if got != want:
            bad.append(rel)
    for p in (REPO / "swarm").rglob("*"):
        if p.is_file() and p.name in NAMES:
            rel = str(p.relative_to(REPO))
            if rel in CANONICAL:
                continue
            head = p.read_bytes()[:64]
            if head.startswith(b"POINTER") or b"POINTER, not a copy" in head:
                print(f"pointer {rel}: OK")
            elif sha(p) in CANONICAL.values():
                print(f"copy {rel}: identical duplicate (should be a pointer)")
            else:
                print(f"copy {rel}: DIVERGED from canonical")
                bad.append(rel)
    if bad:
        print("FAIL:", bad)
        return 1
    print("PASS: canonical hashes match; no diverged copies")
    return 0


if __name__ == "__main__":
    sys.exit(main())
