# Session 1 verdicts, 2026-11-30

LAYA Session 1 ran on the NRP JupyterHub A100 pod (owner's Chrome,
account rh43950n@pace.edu) and closed at 05:36 UTC on 2026-11-30.
Every number below is as reported in the session's own closing
report from the pod. The session's output files are still on the
persistent pod home volume; until they are pulled, these reads are
pod-reported, and the posters and the paper label them that way.

## What ran

Step 1 (E-F) was completed in the earlier window: the frozen 300
probe re-judged with the scale probe reproduced the stored loop
pass-1 read exactly (0 label disagreements, headline 0.0433 both).

Winner identity passed before judging: the Stage A winner file on
the pod matched its recorded sha256
(9009d385f2fbc37f5309b71367be57aff008435fb381dcd66e4de88cce0146c,
804,696,880 bytes, 416 tensors).

### E1, the registered tune re-judgement: DONE

The winner, judged fresh on the 105 tune items, scores macro-F1
0.5013 (falsified 0.7625, pristine 0.24; confusion [[61,12],[26,6]])
with accuracy 0.6381. The accuracy reproduces the ledger accuracy
exactly. The macro-F1 fails both numbers it was registered against:
the claimed 0.7389 and the resimulated 0.6261. The selection read
does not survive re-execution.

Per-item file, on the pod volume:
~/laya/session1/e1_tune105_preds.jsonl
sha256 8e5e497cd024a7cb9d6b695ff4608a26686b3f2c695be4e0651f760f251a7530

### D0, Stage A at k = 4: DONE

Choice-score AUC 0.5857 on the frozen 300 probe (n = 300, accuracy
0.4867), against the 0.5160 single-pass baseline: +0.0697, and below
the registered 0.70 ranking line.

Per-item file, on the pod volume:
~/laya/session1/d0_stagea_k4_preds.jsonl
sha256 2f8c6e3115be6fb5e65141bd80859a82d1291cbda53fba9b87d8b2007b0cef3

## What did not run, and why

E3 (frozen-feature probe) and E4 (ranking arms R1, C1, R2) did not
run. Both need the frozen membership file ranking_fix_items.json on
the pod. The browser file-upload route chosen to deliver it failed
twice, at about two hours per attempt, and the file never arrived.
The file is safe on this VM at
swarm_tests/ranking-fix/ranking_fix_items.json in this repo,
sha256 3c3b11acf74d7b694f600d8bac59fe65c9897500ba2bca7cb02ae8fae2bb0016.

The capture also did not run: the pod has no Drive tooling. All
session outputs are safe on the persistent pod home volume under
~/laya/session1/ (runlog 22 lines, sha256
14654b0f6540e008d20338e6ea778945e916e2e5beb37cb5b97d34041ab1a6),
and the W1 parts are on the volume under ~/laya/.

## W1: restored and load-verified, with a record defect

The W1 parts were reassembled in /tmp on the pod at 804,696,880
bytes. The reassembled file loads as safetensors with 416 tensors,
and its tensor key set is identical to the Stage A winner's.

The defect: the target hash recorded on 2026-11-29 (in
POD_CAPTURE_2026-11-29.md and in bundle manifest v1) is 61
characters long, a truncated string, not a full sha256, and it is
not a prefix of the pod-computed hash. Byte-identity to the
original checkpoint is therefore unprovable from the surviving
record. The recorded string stands unedited; the erratum is in
bundle manifest v2. The pod-computed hash, by two methods that
agree, is the checkpoint's hash of record from 2026-11-30:

b7516e98a89d28ed3e4f027c374d6dbb6c72cae6ec536eea6071ab20c6d04ea2

Verdict wording, everywhere: "restored and load-verified".

## Morning resume recipe

1. Respawn the hub pod on the owner's Chrome.
2. On the pod, look first for scale_carve.json on the volume.
   Reconstruct ranking_fix_items.json from it: Python
   random.Random(20261122).shuffle over its train list in file
   order, take the first 2,001. Accept the rebuild only when its
   sha256 equals
   3c3b11acf74d7b694f600d8bac59fe65c9897500ba2bca7cb02ae8fae2bb0016,
   checked BEFORE any training. If the carve is absent, rebuild
   the carve from ncp_train_annotations.json per
   build_scale_carve.py; if that cannot be done, stop and report.
   Never deliver the file by the browser upload route again.
3. Run E3, then the E4 arms R1, C1, R2, under the ranking-fix
   registration as amended by F5.
4. Pull the small session files off the pod by JupyterLab
   download: the runlog, both per-item prediction files, and the
   E3 and E4 outputs when they exist.
5. Fill the last two poster slots (E3, E4) the same day; the
   print deadline is December 2.
