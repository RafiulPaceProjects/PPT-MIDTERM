#!/usr/bin/env python3
"""Shared fail-closed preflight for the study's recompute scripts.

Added 2026-11-29 under the revision resolution plan's M4 item
(external reviewer item R09): a recompute script must never
report success when one of its required inputs is absent. The
reviewer's executed check found auc_recompute.py printing FILE
ABSENT for missing inputs and still exiting 0; this helper is
the repair, shared by the recompute scripts in this directory.

A script opts in by calling preflight() with its required input
paths, before it loads any of them. The check is active only
when --strict is present in sys.argv; without --strict the call
is a no-op and the script behaves exactly as it did before, so
no computed value and no default output changes.

In strict mode, if any required path is missing, one
machine-readable JSON line is printed to stdout:

{"status": "unavailable", "script": "<name>", "missing": [...]}

and the process exits with status 2 before any computation.
"""
import json
import sys
from pathlib import Path


def preflight(script, required):
    if "--strict" not in sys.argv:
        return
    missing = [str(p) for p in required if not Path(p).exists()]
    if missing:
        print(json.dumps({"status": "unavailable", "script": script,
                          "missing": missing}))
        sys.exit(2)
