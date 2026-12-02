# Unslop audit of the demo prototype (2026-12-02)

Method: unslop by Damir Sokolovsky (@heydamir), CC BY 4.0,
https://github.com/heydamir/unslop. Screen: `prototype/index.html`, rendered at
1440 x 900 in light and dark.

## Verdict: light slop, so polish mode

The prototype is mostly designed (no purple gradients, no glows, no hype copy,
no badges). The rules say: fix only what the audit found, keep the palette
(the poster's blue and orange), keep the layout and sections.

## Signs found

| # | Group | Sign | Where |
|---|---|---|---|
| 1 | Icons | Emoji as icon: 🔒 | Vision tower node (line 219); closed-test note (line 249) |
| 2 | Type | Weight 700 headings and labels, -0.02em tracking on big figures | `.brand`, `.big`, `.grid .hd/.rl`, rail `.on`, h1, line 352 |
| 3 | Type | Inter as a default nobody chose | `body` font stack |
| 4 | Components | Every small thing is a full pill (999px): chips, tags, toggle, source stamps, pills | lines 41, 62, 88, 111, 123 |
| 5 | Spacing | Off-grid values: 14, 10, 9, 7, 6, 18, 2px 9px | `.card`, `.triple`, `.chip`, `.hbtns`, `.inst` |
| 6 | Spacing | Landing stat captions wrap to 2 lines in 3 equal cards; the hero panel floats with a dead band above it | landing screen |
| 7 | Layout | Two Back/Next pairs on the walk screen (in-scene and footer) | walk screen |
| 8 | Layout | A labelled placeholder as the hero visual ("Benchmark image goes here") | landing screen |
| 9 | Color | Architecture nodes in five hues (blue, grey, brown, green, purple) in dark mode; chrome carries colour | `--in --frozen --train --q --arb` |
| 10 | Motion | `transition: all` | step dots (line 69), rail items (line 137) |
| 11 | Motion | 3D tilt of the architecture on desktop | `.arch-in.tilt` (line 146) |
| 12 | Copy | Headline ends with a period; lowercase `source` chip | landing h1; header chip |
| 13 | Details | Numbers shown twice on the first screen (header strip and hero cards) | landing |

## Direction (five lines)

- **Product.** A research demo where a judge watches one small model decide or
  say "uncertain", and can check every count against the stored record.
- **Character.** Exact, candid, unhurried.
- **World.** A lab notebook and a referee's report: ruled paper, ink, and a
  red pencil that marks where each method failed.
- **Moments.** The 9,999-dot count, and the architecture walk.
- **Signature.** The provenance stamp beside every number (computed here, from
  the engine, from the record, illustrative), set as a small mono stamp.

## Planned fixes (after approval)

1. 🔒 becomes a 16px line lock icon in the text colour.
2. Weights 400 and 500 (600 for buttons only); no negative tracking under 32px.
3. Type: Source Sans 3 for the interface (reads like a printed report), IBM Plex
   Mono for figures and the provenance stamps.
4. Radius by size: controls 8, cards 12, panels 16; pills only for the step dots.
5. All spacing on a 4px grid; card padding 16 or 20; header gaps 8.
6. Landing: one row of three figures on one line each; the hero panel aligned to
   the text block's top; no repeated numbers on the first screen (the header
   strip hides on the landing screen only).
7. One Back/Next pair (the footer).
8. The hero panel shows the real dot count in miniature instead of a labelled
   placeholder, until the real benchmark image is chosen.
9. Architecture nodes on one neutral ramp; trained parts carry the orange
   hairline, frozen parts a dashed hairline. Colour lives only in the dots and
   the failure marks.
10. Named transitions (`background-color, color, transform, opacity`), one
    ease-out curve.
11. Tilt off; the walk lights each node in place.
12. No period on the headline; `Source` chip in sentence case.
