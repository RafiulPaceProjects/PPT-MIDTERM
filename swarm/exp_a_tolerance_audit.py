#!/usr/bin/env python3
"""Experiment A: the tolerance audit, 2026-11-29.

Enumerates every registered tolerance, gate allowance, and bar in
the study's registration files that is stated on a proportion or a
count, converts each to items at its own n, and flags:
  SUB_QUANTUM   width strictly under 1 item (the bar cannot be
                applied as written; the quantum rule, board
                charge 3b: a tolerance on a proportion over n
                items must be an integer multiple of 1/n, minimum
                meaningful tolerance 1/n)
  NON_INTEGER   a decimal proportion that is not an integer
                multiple of 1/n at its n
  INSIDE_FLOOR  the bar's width sits inside the measured jitter
                scale: at n = 300 the re-judging noise floor is
                2.1 to 2.4 points (6.3 to 7.2 items, finding
                743f3fce via the board) and the one measured
                session deviation was 3 items; a bar whose width
                is at most 7 items at n = 300, or whose boundary
                is crossed by a 1-item move, is flagged. For bars
                at other n the flag is applied only where the
                study itself measured the comparison, and the
                entry says so.
Decision thresholds in probability space (THR_A, THR_B, THR_W,
Phase 3 tau, the gate margin knob, the AUC line) are not
proportions over items; they are listed separately and are not
counted in the violation totals.
The enumeration is hand-built from the registration files; each
row names its source. The script does the arithmetic and the
counting only.
"""
import json

# name, source, kind ('width' = tolerance width, 'line' = pass line
# whose crossing margin is 1 item, 'allow' = deviation allowance),
# n, width_or_line_in_proportion (None for count-stated bars),
# count_items (for bars stated directly in items), note
BARS = [
    ("Loop PRD reproduction tolerance, headline",
     "swarm_tests/loop-test/PRD.md step 1", "width", 300, 0.0033, None,
     "stated 'within one item (0.0033)'; 0.0033 x 300 = 0.99 items"),
    ("Loop PRD reproduction tolerance, uncertain count",
     "swarm_tests/loop-test/PRD.md step 1", "allow", 300, None, 2,
     "uncertain count within 2"),
    ("Board corrected gate, headline (board note 2026-11-29)",
     "BOARD_NOTE_GATE_TOLERANCE_2026-11-29.md", "width", 300, 1 / 300, None,
     "within exactly 1/300; quantum-clean, written after the failure"),
    ("Board corrected gate, agreement (board note 2026-11-29)",
     "BOARD_NOTE_GATE_TOLERANCE_2026-11-29.md", "allow", 300, None, 3,
     "agreement at least 297 of 300 allows 3 deviations"),
    ("Leg 1 survival line, 2.00 points",
     "FINAL_HYPOTHESIS_2026-11-26.md leg 1; Amendment 1 zone A edge",
     "width", 300, 0.0200, None,
     "board must-check row 9: sits under the 2.1 to 2.4 point floor"),
    ("Leg 1 band lower edge, 12.00 points",
     "FINAL_HYPOTHESIS_AMENDMENT_1_2026-11-29.md", "width", 300, 0.1200, None,
     "largest ordinary-arm gap, Stage A P1B"),
    ("Leg 1 band collapse edge, 15.67 points",
     "FINAL_HYPOTHESIS_AMENDMENT_1_2026-11-29.md", "width", 300, 0.1567, None,
     "smallest collapse gap, Arm W fitted; 47 items is 15.6667 points"),
    ("Leg 2 bar, under 1 percent of items",
     "FINAL_HYPOTHESIS_2026-11-26.md leg 2; Amendment 1 item 4",
     "allow", 300, None, 2,
     "under 1 percent of 300 is under 3 items, admits at most 2"),
    ("H-H leg 1, pass-2 uncertain below 137",
     "swarm_tests/loop-test/PRD.md legs", "line", 300, None, 137,
     "count line; the stored pass-1 count is 274, so the leg "
     "requires a movement of 137 items"),
    ("H-H leg 2, pass-2 headline above pass 1 (point leg)",
     "swarm_tests/loop-test/PRD.md legs", "line", 300, 0.0467, None,
     "the stored pass-1 headline is 14 items (0.0467 is its "
     "rounded decimal); the point leg is crossed by a 1-item "
     "lift, distance to line 1 item; the paired interval leg "
     "is registered beside it"),
    ("H-H leg 3, including-uncertain at or above 0.5000",
     "swarm_tests/loop-test/PRD.md legs", "line", 300, 0.5000, None,
     "the stored pass-1 value is exactly 0.5000 (150 items): "
     "the leg requires holding a value that sits on its line, "
     "distance to line 0 items"),
    ("H-H leg 4, falsified headline at or above 0.0811",
     "swarm_tests/loop-test/PRD.md legs", "line", 148, 0.0811, None,
     "the stored pass-1 falsified headline is exactly 12 of 148 "
     "(0.0811 is its rounded decimal): distance to line 0 items "
     "at n = 148, where the jitter floor is unmeasured"),
    ("H-H strong form, headline at or above 0.4300",
     "swarm_tests/loop-test/PRD.md legs", "line", 300, 0.4300, None,
     "129 items; the stored pass-1 headline is 14 items, so the "
     "leg requires a movement of 115 items"),
    ("W1 retrain smoke band, tune macro-F1 within 0.05",
     "swarm_tests/w1-retrain/PRD.md step 4", "width", 105, 0.05, None,
     "macro-F1 is not a count proportion; math audit 3: the "
     "accuracy gap inside the band was exactly 4 items"),
    ("Sufficiency race tie, curves within 0.005 accuracy",
     "swarm_tests/sufficiency-race/PRD.md kill conditions",
     "width", 300, 0.005, None,
     "0.005 x 300 = 1.5 items at every grid point 0.25 to 0.75"),
    ("Sufficiency race tie, top-quartile overlap above 0.95",
     "swarm_tests/sufficiency-race/PRD.md kill conditions",
     "line", 75, 0.95, None,
     "quartile set is 75 items; 0.95 x 75 = 71.25 items"),
    ("Ranking Gate 2 as first written, worsening over 3 of 300",
     "swarm_tests/ranking-fix/RANKING_FIX_REGISTRATION.md sec. 5",
     "allow", 300, None, 3,
     "errata of 2026-11-29 tightened to over 2 of 300; both "
     "versions sit inside the floor"),
]

THRESHOLDS = [
    ("THR_A 0.5 / 0.5", "registered plain thresholds, probability space"),
    ("THR_B 0.5456 / 0.52", "fitted, tempered space, applied raw (P5)"),
    ("THR_W 0.5849 / 0.2981", "fitted, tempered space, applied raw (P5)"),
    ("Phase 3 tau 0.65", "on the captured-gap score, P3"),
    ("EvidenceGate margin knob 0.20", "grid 0.05 to 0.50; every probe "
     "margin sits under 0.0128, so the knob range never meets the data"),
    ("Ranking Gate 1 line, AUC 0.70", "AUC species; its interval legs "
     "carry the bar, not an item count"),
    ("Gated-mode target risk 0.40", "stated target (draft registration), "
     "a target, not a tolerance"),
]


# For pass lines, the distance in items between the stored
# comparator value and the line (the movement the leg requires).
# Only lines whose comparator is on file are listed; the floor
# flag applies when that distance is at most 7 items at n = 300.
LINE_DISTANCE = {
    "H-H leg 1, pass-2 uncertain below 137": 137.0,
    "H-H leg 2, pass-2 headline above pass 1 (point leg)": 1.0,
    "H-H leg 3, including-uncertain at or above 0.5000": 0.0,
    "H-H leg 4, falsified headline at or above 0.0811": 0.0,
    "H-H strong form, headline at or above 0.4300": 115.0,
}


def items_of(bar):
    name, src, kind, n, prop, count, note = bar
    if count is not None:
        return float(count)
    return prop * n


def main():
    rows = []
    for bar in BARS:
        name, src, kind, n, prop, count, note = bar
        it = items_of(bar)
        flags = []
        if kind == "width" and it < 1.0:
            flags.append("SUB_QUANTUM")
        if prop is not None:
            exact = prop * n
            if abs(exact - round(exact)) > 1e-9:
                flags.append("NON_INTEGER")
        if n == 300 and it <= 7.0 and kind in ("width", "allow"):
            flags.append("INSIDE_FLOOR")
        if kind == "line" and name in LINE_DISTANCE:
            dist = LINE_DISTANCE[name]
            if n == 300 and dist <= 7.0:
                flags.append("INSIDE_FLOOR")
            if n != 300 and dist == 0.0:
                flags.append("DISTANCE_ZERO_FLOOR_UNMEASURED")
        rows.append({"name": name, "source": src, "n": n,
                     "items": round(it, 4),
                     "distance_items": LINE_DISTANCE.get(name),
                     "flags": flags, "note": note})
    sub = [r for r in rows if "SUB_QUANTUM" in r["flags"]]
    nonint = [r for r in rows if "NON_INTEGER" in r["flags"]]
    floor = [r for r in rows if any(f.startswith("INSIDE_FLOOR")
                                    for f in r["flags"])]
    flagged = [r for r in rows if r["flags"]]
    out = {"n_bars": len(rows), "n_sub_quantum": len(sub),
           "n_non_integer": len(nonint), "n_inside_floor": len(floor),
           "n_flagged_any": len(flagged), "rows": rows,
           "thresholds_out_of_species": THRESHOLDS}
    print(json.dumps(out, indent=1))
    with open("exp_a_tolerance_audit_out.json", "w") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
