# Poster v3: the reimagined layout (2026-12-02)

Builder: `build_poster_v3.py` (Template 02, master, layouts and theme unchanged,
checked by canonical XML compare). Output: `SARD_poster_v3.pptx`, preview
`SARD_poster_v3_preview.png`.

## What changed from the approved build, and why
Three critics (bold redesign, integrity, presenter) read the approved poster.
Decisions kept:
- **The counting is the hero.** Results opens with all 9,999 test items drawn
  as dots: filled = decided, ring = held back; blue = its label was right,
  grey = wrong. Counts 4,070 / 2,303 / 2,059 / 1,567 come from the stored record.
- **Three numbers printed together**, at equal size: 63.7% decided; 2,059 of
  6,129 right answers held back (base shown); 0.361 error on decided [0.350, 0.373].
- **The forced-choice score sits beside the stronger system**: 0.6020 and
  MMD-Agent 0.615 on one line.
- **Failure-first track cards**, each crediting its author and marking the
  axis where it failed (text: home accuracy; image: outside source; LAYA:
  image + caption, 0.84 vs 0.47 to 0.54 at equal size). Image chart axis is
  labelled AUC and starts at 0.
- **A guess card** in column 1 invites the visitor to predict before reading.
- **Limits in their own box** in column 4.

## Owner items still open (placeholders on the poster)
- Authors confirmed by the owner 2026-12-02; placeholder removed.
- Text and image track references from the team paper.
- AI-use disclosure wording.
- Two QR codes (live demo, paper and code).

## Added 2026-12-02: where LAYA stands
Results now carries a ranked ladder of published macro-F1 on the official
MMFakeBench test, copied from the short paper's Protocol A table
(finals/paper/versions/short-v1.0.1/paper.tex): MMD-Agent 61.5, LAYA 60.20,
SCPO 57.3, GPT-4V standard 48.8, LLaVA-1.6-34B standard 25.7, LAYA before
training 20.37. DeceptionDecoded (58.66, split unverified) is named in the
caption only, as in the paper. Text and image cards were tightened to fit.

## Spacing pass 2026-12-02
- The where-LAYA-stands ladder moved under the architecture (column 2), so
  the Results column keeps room for the dot grid and the three track cards.
- The guess card, the standard box and the Limits box now share one top line
  (13.1 in) across columns 1, 2 and 4.
- Column gaps evened; every column now ends between about 32.5 and 34.2 in,
  inside its frame.

## Fix pass 2026-12-02 (print day)
- References: the text and image track references were added from the team
  paper's list (paper/three_track_paper.tex): WELFake, DistilBERT, CIFAKE,
  GenImage, ResNet, CLIP. FakeNewsNet (Shu et al. 2020) and LIAR (Wang 2017)
  are canonical citations, not re-verified in this pass.
- One real QR code to the public repository replaces the two empty boxes; the
  live demo is not deployed, so no QR points at it.
- The guess card no longer promises a phone demo.
- Heading spelling fixed on the slide: PREPARATION (template master untouched).
- Still open: the AI-use disclosure line (owner's wording).

## Unslop pass 2026-12-02 (unslop by @heydamir, CC BY 4.0, adapted to print)
- One body family (Calibri, the template's theme font) instead of serif and sans mixed.
- Headlines without trailing periods.
- Scores in one format, three decimals (0.602, 0.615, 0.839 [0.804, 0.873]);
  the ladder uses the same format, one accent (LAYA) and neutral grey for the rest.
- Track cards: the four-axis row is plain text on a hairline, the failed axis in
  orange with "failed here"; no boxed chips, no triangles.
- Orange sentences in regular weight; the typical-system row uses solid hairlines.
- Not changed: uppercase section headings (they are Template 02's).

## Correction 2026-12-03
LLaVA-1.6-34B standard on the official test is 0.254, not 0.257 (0.257 was its
validation score). The ladder now prints 0.254. Logged in swarm/mistakes.md.
