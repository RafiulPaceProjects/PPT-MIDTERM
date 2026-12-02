# Mockup review, 2026-12-02
# Six phone-screen mockups rendered with Higgsfield (gpt_image_2_6, 9:16,
# 752 x 1344). Cost: 4.5 credits (balance 2,562.25 to 2,557.75), within the
# owner's approval of about 4 to 5 credits.
# These are design sketches made by an image model. They are not the build,
# and every photo and every invented line below must not reach the real page.

| File | Screen | Copy matches the script | Problems found |
|---|---|---|---|
| 0_landing.png | S0 Landing | Yes, all lines and all three numbers correct | (1) The photo is a generated stock-style image, not a benchmark item. (2) The vermillion bar beside "uncertain" breaks the colour rule: vermillion means "where it broke", and "uncertain" is not a failure. Use grey or blue. |
| 1_guess.png | S1a Guess | Yes | (1) The model added a heading "THE GUESS" from the prompt label; remove. (2) The street photo is AI-generated. In a misinformation demo, a generated photo presented as a benchmark item would be the worst possible error. The real page uses the real selected item only. |
| 2_walk.png | S1b Walk, step 7 | Yes | (1) Leaked heading "WATCH IT DECIDE". (2) The lanes merge into Arbitration; the design wants them to visibly split when they disagree. (3) The filled-in rule ("visual distortion", "P(fake) 0.43") is an illustrative value I wrote for the prompt, not a real item. The build fills it from the stored record. (4) The Next button is a lighter blue than the palette. |
| 3_counted.png | S2 Every item counted | Yes, all counts, 0.2037, 0.6020, 0.615, 0.407, 0.206 correct | (1) Leaked banner "EVERY ITEM COUNTED.". (2) The dot bar's segment widths are drawn by eye, not to data (real shares 40.7 / 23.0 / 20.6 / 15.7 percent). (3) The gain's interval (0.3853 to 0.4108) is missing because my prompt left it out; the script has it. |
| 4_grid.png | S3 Three detectors | Heading, axis line, the three orange cells and the LAYA detail line are correct | **Not usable as is.** The model invented the text of the nine plain cells, including "Detects common manipulations" (a banned verb), "Strong result reported" and "Works in the original setting". None of that is our copy. The real cells come from the ontology rows. |
| 5_end.png | S6 The end | Yes, all lines correct | (1) Leaked heading "THE END.". (2) The dot grid highlights about 80 percent of dots; 2,059 of 9,999 is about 21 percent. A wrong proportion on the peak screen is exactly the kind of error the demo exists to prevent. The build draws it from the counts. |

## What the mockups show works
- The calm, flat, text-first look reads clearly at phone size.
- The three-number row on the landing screen is legible and balanced.
- The four-bin legend with counts, the toggle and the one-line consequence read as one idea.
- The ending sentence works as the last thing read.

## Rules for the build that come from this review
1. No generated image ever appears as a benchmark item or a photo.
2. Every chart is drawn from the stored counts, never by hand or by an image model.
3. Vermillion only marks a failure cell or a failed read, never "uncertain".
4. Cell text comes only from the copy file and the ontology rows.
