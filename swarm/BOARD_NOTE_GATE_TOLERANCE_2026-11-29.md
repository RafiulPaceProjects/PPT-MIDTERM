# Board note: the Run 1 pass-1 reproduction gate failure, 2026-11-29

Status: board note, prepared after the run. It authorizes nothing by itself. Under plan v2, a second gate attempt needs a prior board note; this is that note. The owner decides whether to use it.

## The facts, all verified

- On the study's recorded stack (torch 2.14.1+cu130, transformers 5.19.0, checkpoint files pristine), the predict probe matched the stored read and the smoke test agreed 10 of 10.
- The pass-1 gate then read: headline 0.0433 against stored 0.0467; including-uncertain identical at 0.5000; uncertain 275 against 274; pristine headline identical at 0.0132; falsified headline 0.0743 against 0.0811.
- Verdicts agreed on 297 of 300 items. The three deviations are newsclippings:val:1378, val:3243, val:4934.
- The headline difference is exactly one item: 14/300 minus 13/300 is 0.003333, repeating. The tolerance written into the gate was 0.0033, which is strictly less than one item. A single net item flip therefore fails this gate by construction, whatever the runtime.
- All three deviating items are coin flips in the stored read itself: probabilities 0.4998/0.5002, 0.4991/0.5009, 0.4996/0.5004, with fake probability 0.4999 to 0.5. Any floating point jitter at batch level flips items like these; no read of this checkpoint reproduces them bit for bit.

## The argument for a tolerance defect

The tolerance was plainly meant to be one item: 0.0033 is 1/300 rounded down. Rounded down, it stopped being one item. The gate's other legs, which carry no rounding trap, all passed or missed by the same single item (uncertain off by one). On this evidence the session reproduced the stored read as closely as this checkpoint allows any session to reproduce it. Treating the outcome as runtime infidelity would be measuring the rounding, not the runtime.

## The argument against touching it

The tolerance was registered before the run, and it said 0.0033. Rewriting a gate after seeing the number it produced is the exact move the gate-shopping ban exists to stop, and batch-level jitter is a real property of the new runtime, not an excuse that erases it. If every near miss earns a note like this one, gates stop meaning anything. The failed attempt is a result and stays on the record whatever happens next.

## The resolution that survives both

1. The 2026-11-29 attempt stands as FAILED, permanently, beside any later attempt. Nothing is rewritten.
2. If the owner authorizes a second attempt, its gate is registered in writing before the run starts, with the tolerance stated exactly: headline within 1/300 (0.003333, repeating, not 0.0033), a verdict-agreement leg of at least 297 of 300, and every other leg unchanged from the first attempt.
3. One second attempt, on a fresh hub runtime. Its result, pass or fail, closes the question. A pass lets pass 2 run in the same session; a fail closes Run 1 as not reproducible on obtainable runtimes, which is itself a reportable finding about this checkpoint's coin-flip reads.
4. Run 2's data is repaired and packed (run2_items.tar.gz, verified), so a passing session can continue straight into the race.

## What this note does not do

It does not soften any other gate, it does not apply to any other run, and it does not argue the loop hypothesis is supported. It settles one question only: whether the single-item miss on coin-flip items, against a tolerance rounded below one item, should be the last word on Run 1.

## Owner decision, 2026-11-29 16:44 ET

Rafiul Haider authorized one re-attempt under this note at his next hub session. Terms as resolved above: the corrected gate registered in writing before the run (headline within exactly 1/300, verdict agreement at least 297 of 300, every other leg unchanged), one attempt on a fresh runtime, the result closes the question either way. On a pass, pass 2 runs in the same session, then Run 2 with its repaired data pack (run2_items.tar.gz) delivered first. The 2026-11-29 failed attempt stands permanently on the record.
