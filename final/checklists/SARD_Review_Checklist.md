# SARD 2026 poster revision review

Checked against the final poster PDF, SHA-256: **a2eb0f26bdf14e0b64444e041c1340267f340f20fd6652ed617170b644e759f6**.

| Professor’s feedback | Changes and verification | Status |
|---|---|---|
| 1. Abstract, EDA, typography | Shortened the abstract and conclusion to two sentences each. EDA now explains why the 61.8% vs. 1.6% Reuters imbalance led to the cue removal test. Matches Pace’s A-15 title and affiliation. The PowerPoint uses an Arial hierarchy: 58 pt title, 28 pt authors, 26 pt affiliation, 30 pt headings, 22 pt main text, and 18 pt captions. | Pass on the exported poster. |
| 2. Figures, captions, and spacing | Rendered the four workflows in TikZ and the results charts in TikZ and PGFPlots. Enlarged the main architecture from 3.82 in to 5.8 in high. Captions are aligned below figures, with a 0.14 in frame-to-caption gap. Verified the exported render for clipping and overlap. | Pass on the digital proof. Physical print proof is a team check. |
| 3. Additional results and model type | Checked the text baselines and ensemble, GenImage transfer, and both MMFakeBench tests against the saved outputs. The frozen test varies input (27.93% to 26.42% accuracy). The matched checkpoint test holds input fixed (0.204 to 0.602 four-class macro-F1, 9,999 pairs). SVM and DistilBERT disagreed on 303 WELFake items. The NewsCLIPpings specialist scored 51.04% vs 51.41% zero-shot. The MMFakeBench-tuned model transferred to VERITE at 35.06% vs 34.67% zero-shot. Used Ananya’s verified Part 2 GenImage results. | Pass for the retained results. |
| 4. ISOT, macro-F1, provenance, and baselines | Marked ISOT’s WELFake overlap in text, workflow, chart, and caption. FakeNewsNet and LIAR are external. Defined macro-F1, named majority-class references, and explained the 91.5% validation-fitted provenance rule and 95.0% in-sample ceiling. Labeled the raw SVM separately from the cleaned Reuters ablation. | Pass. |
| 5. QR, numbering, contacts, NAIRR | Decoded the QR from the PDF and checked anonymous access to the public 8-page full report, which includes the GenImage experiment. Table 1 (all ten datasets) is titled above the table. Figure captions are numbered 1–8 in reading order. Included all four Pace email addresses, the NAIRR Pilot acknowledgement, and the final line “\emph{AI was used}. | Verified on the exported poster. |

## Export

The editable PowerPoint retains the original four-column Pace template. The exported PDF is one 48 × 36 in landscape page and uses the requested filename, **SARD26_Poster_CS668_Team3_Multimodal_Misinformation.pdf**. The figures directory contains the TeX sources and vector PDFs. The PDF embeds the exporter’s metrically compatible Liberation Sans for PowerPoint text, and the eight TeX figures remain vector artwork. The Pace logo rasters are inherited from the template. Physical print proof, team review, and advisor approval are pending.

## Evidence

- [Pace SARD A-15 abstract](https://csis.pace.edu/~scha/SARD2026/Abstract/a15.pdf) for the title, byline, and affiliation.
- Harika’s executed WELFake notebook, saved cells 31, 51, 57, 68, and 74, as indexed in data/reports/wellfake_artifacts/wellfake_text_track_v1.json.
- Ananya’s executed Part 2 notebook, Tables A and C, in data/reports/cifake_artifacts/2_Image_Track_CIFAKE_Part2_Generalization.ipynb.
- Frozen input ablation in data/reports/baseline_study/mmfakebench_test_ablation_2026-10-25.json.
- Paired checkpoint comparison in data/processed/midterm/trained_mmfakebench_test_v1/test_once.json.
- [Public full report reached by the QR](https://github.com/RafiulPaceProjects/PPT-MIDTERM/blob/a43cb2d4d5bbc1d7a741ae98948fbf3a61f5ab9b/final/report/SARD26_Full_Report_CS668_Team3.pdf).
- [NewsCLIPpings specialist and corrected VERITE transfer run record](../../finals/status/swarm3_pass2_verite.md).
