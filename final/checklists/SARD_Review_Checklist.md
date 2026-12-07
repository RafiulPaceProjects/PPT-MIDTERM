# SARD 2026 poster revision review

| Professor’s feedback | Changes and verification | Status |
|---|---|---|
| 1. Abstract, EDA, typography | Shortened the abstract to two sentences. EDA now explains why the 61.8% vs. 1.6% Reuters imbalance led to the cue removal test. Matches Pace’s A-15 title and affiliation. The PowerPoint uses an Arial hierarchy: 58 pt title, 28 pt authors, 26 pt affiliation, 30 pt headings, 22 pt main text, and 18 pt captions. | Pass on the exported poster. |
| 2. Figures, captions, and spacing | Rendered the four workflows in TikZ and the results charts in TikZ and PGFPlots. Enlarged the main architecture from 3.82 in to 5.8 in high. Each figure uses the full 10.2 in rail. Captions are aligned below figures, with a 0.14 in frame-to-caption gap. Verified the exported render for clipping and overlap. | Pass on the digital proof. Physical print proof is a team check. |
| 3. Additional results and model type | Checked the text baselines and ensemble, GenImage transfer, and both MMFakeBench tests against the saved outputs. The frozen test varies input (27.93% to 26.42% accuracy). The matched checkpoint test holds input fixed (0.204 to 0.602 four-class macro-F1, 9,999 pairs). Omitted the Part 1 blur result and old per-generator chart because their saved outputs are unavailable. | Pass for the retained results. |
| 4. ISOT, macro-F1, provenance, and baselines | Marked ISOT’s WELFake overlap in text, workflow, chart, and caption. FakeNewsNet and LIAR are external. Defined macro-F1, named majority-class references, and explained the 91.5% validation-fitted provenance rule and 95.0% in-sample ceiling. Labeled the raw SVM separately from the cleaned Reuters ablation. | Pass. |
| 5. QR, numbering, contacts, NAIRR | Decoded the QR from the PDF and checked anonymous access to the public two-page team report, which includes the GenImage experiment. Table 1 (all ten datasets) has its own numbered caption. Figure captions are numbered 1–8 in reading order. Included all four Pace email addresses, the NAIRR Pilot acknowledgement, and the final line “AI was used”. | Partial. The linked LAYA report omits Ananya’s GenImage experiment, which is in the local TechnicalDraft2. The complete report still needs a public URL. |

## Export

The editable PowerPoint retains the original four-column Pace template. The exported PDF is one 48 × 36 in landscape page and uses the requested filename, **SARD26_Poster_CS668_Team3_Multimodal_Misinformation.pdf**. The figures directory contains the TeX sources and vector PDFs. The PDF embeds the exporter’s metrically compatible Liberation Sans for PowerPoint text, and the eight TeX figures remain vector artwork. The Pace logo rasters are inherited from the template. Team review and advisor approval are pending.

## Evidence

- [Pace SARD A-15 abstract](https://csis.pace.edu/~scha/SARD2026/Abstract/a15.pdf) for the title, byline, and affiliation.
- Harika’s executed WELFake notebook, saved cells 31, 51, 57, 68, and 74, as indexed in data/reports/wellfake_artifacts/wellfake_text_track_v1.json.
- Ananya’s executed Part 2 notebook, Tables A and C, in data/reports/cifake_artifacts/2_Image_Track_CIFAKE_Part2_Generalization.ipynb.
- Frozen input ablation in data/reports/baseline_study/mmfakebench_test_ablation_2026-10-25.json.
- Paired checkpoint comparison in data/processed/midterm/trained_mmfakebench_test_v1/test_once.json.
- [Public two-page team report reached by the QR](https://github.com/RafiulPaceProjects/PPT-MIDTERM/blob/dbf218a9a202d85e1a94716278395b718c2318d4/final/report/SARD26_Report_CS668_Team3.pdf).
