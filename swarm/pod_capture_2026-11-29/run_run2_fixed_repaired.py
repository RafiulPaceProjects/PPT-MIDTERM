# =====================================================================
# REPAIRED COPY, 2026-11-29 (M2 repair demonstration, reviewer response).
# The original run_run2_fixed.py is preserved untouched beside this
# file's source in pod_capture_2026-11-29/. Repairs, all marked
# REPAIRED inline:
#   1. readout_features: one deterministic pass over the records in
#      file order (the original looped over ItemStream, an endless
#      sampling stream with no roster order), each row keyed by its
#      record id, and the FULL act vector kept per example (the
#      original collapsed it to a scalar mean).
#   2. Features are joined to item rosters by item and form id with
#      an exact roster assertion (join_features). No positional
#      slicing anywhere in the feature path (the original sliced
#      X_tune[:len(tune_ids)] and Xp[:300]).
#   3. matched_coverage decides the LOWEST failure risks first (the
#      original sorted descending and decided the riskiest first)
#      and reports coverage from the final decision mask.
#   4. The sensitivity refit uses the same joined matrices.
# =====================================================================

# ---- Setup 1: NRP paths, check the GPU (Drive mount skipped) ----
import os, sys, json, time, hashlib
from pathlib import Path
DRIVE_ROOT = Path('/home/jovyan/laya/run1')
INPUTS = DRIVE_ROOT / 'inputs'
CKPT_ROOT = DRIVE_ROOT / 'work' / 'checkpoints'
RESULTS = DRIVE_ROOT / 'work' / 'results'
WORK = DRIVE_ROOT / 'work'
for p in (CKPT_ROOT, RESULTS, WORK):
    p.mkdir(parents=True, exist_ok=True)
import torch
print('torch', torch.__version__, '| CUDA available:', torch.cuda.is_available())
if torch.cuda.is_available():
    print('GPU:', torch.cuda.get_device_name(0))
else:
    print('WARNING: no GPU in this session. Judging will be very slow.')
# ---- Run 1 only: study code path + image counts (Setup 3 gate already passed via lint_and_gate.py) ----
import sys
sys.path.insert(0, str(WORK))
sys.path.insert(0, str(INPUTS / 'code'))
print('probe images:', sum(1 for _ in (INPUTS / 'probe_images').rglob('*') if _.is_file()))
print('scale tune images:', sum(1 for _ in (INPUTS / 'scale_tune_images').rglob('*') if _.is_file()))
print('code files in WORK:', sorted(p.name for p in WORK.glob('*.py')))
# ---- Checkpoint keeper: 30-minute saves, verify-on-save, resume ----
import hashlib, json, shutil, time
from pathlib import Path

CKPT_INTERVAL_S = 30 * 60   # Rafiul's rule, 2026-11-27: a checkpoint every 30 minutes

def sha256_of(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()

def safetensors_header_check(path):
    '''The loss-masking audit step-0 check: file size must cover
    8 + header length + the header's declared data end.'''
    import struct
    path = Path(path)
    size = path.stat().st_size
    with open(path, 'rb') as f:
        n = struct.unpack('<Q', f.read(8))[0]
        header = json.loads(f.read(n))
    data_end = 0
    n_tensors = 0
    for name, meta in header.items():
        if name == '__metadata__':
            continue
        n_tensors += 1
        data_end = max(data_end, meta['data_offsets'][1])
    ok = size >= 8 + n + data_end
    return {'ok': ok, 'bytes': size, 'tensors': n_tensors}

class Keeper:
    '''Verified checkpointing to Drive for one run.'''
    def __init__(self, run_slug):
        self.dir = CKPT_ROOT / run_slug
        self.dir.mkdir(parents=True, exist_ok=True)
        self.last_save = time.monotonic()

    def save_verified(self, local_path, name=None):
        '''Copy local_path into this run's Drive checkpoint folder and
        prove the copy: size and sha256 read back and compared.
        Retries 3 times, then raises. Never silently continues.'''
        local_path = Path(local_path)
        name = name or local_path.name
        want_size = local_path.stat().st_size
        want_hash = sha256_of(local_path)
        dest = self.dir / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        for attempt in range(1, 4):
            tmp = self.dir / (name + f'.tmp{attempt}')
            shutil.copy(local_path, tmp)
            if tmp.stat().st_size == want_size and sha256_of(tmp) == want_hash:
                tmp.replace(dest)
                self.last_save = time.monotonic()
                print(f'[keeper] verified save: {name} '
                      f'({want_size} bytes, sha256 {want_hash[:12]}...)')
                return dest
            print(f'[keeper] VERIFY FAILED for {name} (attempt {attempt}); retrying')
            tmp.unlink(missing_ok=True)
        raise IOError(f'checkpoint save could not be verified after 3 attempts: {name}')

    def save_manifest(self, manifest: dict):
        p = WORK / 'manifest.json'
        p.write_text(json.dumps(manifest, indent=1))
        return self.save_verified(p, 'manifest.json')

    def maybe_save(self, local_paths, manifest=None):
        '''Call inside long loops: saves when 30 minutes have elapsed.'''
        if time.monotonic() - self.last_save >= CKPT_INTERVAL_S:
            for p in local_paths:
                if Path(p).exists():
                    self.save_verified(p)
            if manifest is not None:
                self.save_manifest(manifest)
            print('[keeper] 30-minute checkpoint complete')

    def restore(self, name, local_path):
        '''Copy the newest verified checkpoint back to local and prove it.'''
        src = self.dir / name
        if not src.exists():
            print(f'[keeper] no checkpoint named {name} on Drive; starting fresh')
            return False
        local_path = Path(local_path)
        shutil.copy(src, local_path)
        if sha256_of(local_path) != sha256_of(src):
            raise IOError(f'restored checkpoint failed verification: {name}')
        print(f'[keeper] restored verified checkpoint: {name}')
        return True

def config_hash(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()[:16]

print('Keeper ready. Interval:', CKPT_INTERVAL_S // 60, 'minutes.')
# ---- Run 1 shared judging helper (the study's judge_disk pattern) ----
import json, time
import torch
import laya
from PIL import Image
import visualnews_stream as vs
from judge_pilot import V1_NATIVE, V1_FAKE, VCFG, decode_answers
import audit_scorer as A

LABELS = ('pristine', 'falsified')
ITEMS = [json.loads(l) for l in open(INPUTS / 'probe_items.jsonl')]
ITEM_BY_ID = {it['id']: it for it in ITEMS}
PROBE_IMAGES = INPUTS / 'probe_images'

def load_agent(ckpt_dir):
    agent = laya.load_vlm(str(ckpt_dir), device='cuda', dtype='bfloat16',
                          max_len=1024, head_max_len=256)
    print('temperature as published:', [float(x) for x in agent.temperature])
    agent.temperature = [1.0] * len(agent.temperature)  # registered probe setting
    return agent

def judge_rows(agent, rows_spec, out_path, keeper, run_slug):
    '''rows_spec: list of (item, arm, context). Rows are flushed per item;
    (id, arm) pairs already in out_path are skipped, so a re-run resumes.
    The keeper checkpoints the predictions file at least every 30 min.'''
    out_path = Path(out_path)
    done = set()
    if out_path.exists():
        for line in open(out_path):
            r = json.loads(line)
            if r.get('status') == 'ok':
                done.add((r['id'], r['arm']))
    out = open(out_path, 'a')
    n_new = 0
    for it, arm, context in rows_spec:
        if (it['id'], arm) in done:
            continue
        p = PROBE_IMAGES / it['image_path']
        ok, reason, img = vs.verify_image_bytes(p.read_bytes())
        if not ok:
            out.write(json.dumps({'id': it['id'], 'arm': arm, 'gold': it['gold'],
                                  'run_tag': run_slug, 'status': f'skip:{reason}'}) + '\n')
            out.flush()
            continue
        t0 = time.monotonic()
        with torch.inference_mode():
            result = agent.predict({'context': context, 'image': img},
                                   {'native': V1_NATIVE, 'fake': V1_FAKE},
                                   n_permutations=VCFG['n_permutations'],
                                   batch_size=VCFG['batch_size'],
                                   prefix_cache=VCFG['prefix_cache'],
                                   temperature=VCFG['temperature'],
                                   strict=VCFG['strict'])
        dec = decode_answers(result, LABELS)
        out.write(json.dumps({'id': it['id'], 'arm': arm, 'gold': it['gold'],
                              'run_tag': run_slug, 'route': 'pair_only',
                              'status': 'ok',
                              'seconds': round(time.monotonic() - t0, 4), **dec}) + '\n')
        out.flush()
        n_new += 1
        keeper.maybe_save([out_path], manifest={
            'run': run_slug, 'rows_done': len(done) + n_new,
            'config_hash': config_hash({'items': len(ITEMS), 'arm': arm})})
    out.close()
    keeper.save_verified(out_path)
    print(f'{run_slug}: judged {n_new} new rows -> {out_path.name}')
    return out_path

def read_rows(path, arm):
    rows = {}
    for line in open(path):
        r = json.loads(line)
        if r.get('status') == 'ok' and r['arm'] == arm:
            rows[r['id']] = r
    return rows

def arm_scores(rows, ids):
    '''The audited reads (audit_scorer verdict at THR_A 0.5/0.5).'''
    s = A.acc(rows, ids, A.THR_A)
    per = {}
    for gold in LABELS:
        gids = [i for i in ids if rows[i]['gold'] == gold]
        okc = sum(1 for i in gids
                  if A.verdict(rows[i], A.THR_A)[0] == gold
                  and not A.verdict(rows[i], A.THR_A)[1])
        per[gold] = round(okc / len(gids), 4) if gids else None
    return {'headline_acc': round(s['acc_headline'], 4),
            'acc_incl_uncertain': round(s['acc_incl_uncertain'], 4),
            'n_uncertain': s['n_uncertain'], 'n': len(ids),
            'per_class_headline': per}

def paired_resampling_delta(rows_a, rows_b, ids, resamples=10000, seed=20261122):
    '''Interval for (b minus a) headline correctness, per item.
    Headline correctness: decided and correct under the audited verdict.'''
    import random
    def correct(rows, i):
        lab, unc = A.verdict(rows[i], A.THR_A)
        return 1.0 if (not unc and lab == rows[i]['gold']) else 0.0
    diffs = [correct(rows_b, i) - correct(rows_a, i) for i in ids]
    point = sum(diffs) / len(diffs)
    rng = random.Random(seed)
    n = len(diffs)
    est = []
    for _ in range(resamples):
        est.append(sum(diffs[rng.randrange(n)] for _ in range(n)) / n)
    est.sort()
    return {'delta': round(point, 4),
            'ci95': [round(est[int(0.025 * resamples)], 4),
                     round(est[int(0.975 * resamples)], 4)]}
print('Run 1 helpers ready.')
import runlog
runlog.log('run2_race', 'step_start', 'Run 2 sufficiency race launch: cells 17-21 as registered; dependency gate on loop-test-results.json; study stack torch 2.14.1+cu130 + transformers 5.19.0; amendment for 204 tune items recorded, gate decides first')
# ---- Run 2, step 0: dependency gate on the loop test's outputs ----
RUN2 = 'sufficiency-race'
keeper2 = Keeper(RUN2)
loop_results_path = RESULTS / 'loop-test-results.json'
assert loop_results_path.exists(), \
    'DEPENDENCY GATE FAILED: Run 1 (loop test) has no results on Drive. Run it first.'
loop_results = json.loads(loop_results_path.read_text())
print('loop test verdict on record:', loop_results['verdict'])
loop_pass1_path = WORK / 'preds_loop_pass1.jsonl'
if not loop_pass1_path.exists():
    # Run 1's verified checkpoints live under its own slug folder.
    Keeper('loop-test').restore('preds_loop_pass1.jsonl', loop_pass1_path)
pass1 = read_rows(loop_pass1_path, 'P1')
assert len(pass1) == 300, f'loop pass-1 read covers {len(pass1)} items, not 300'
ids = [it['id'] for it in ITEMS if it['id'] in pass1]

# Failure labels, defined once in the PRD: pass-1 verdict not decided-correct.
def is_failure(row):
    lab, unc = A.verdict(row, A.THR_A)
    return not (not unc and lab == row['gold'])
FAIL = {i: is_failure(pass1[i]) for i in pass1}
print(f'pass-1 failures on the probe: {sum(FAIL.values())} of 300')
# ---- Run 2, step 1: the sufficiency pass (wording fixed verbatim in the PRD) ----
SUFF_QUESTION = {"type": "noul",
                 "instructions": "Given only the image, its caption, and the information supplied with them, is the supplied information sufficient to decide whether the caption truthfully describes the image in its original context?",
                 "criteria": {"false": "The supplied information is not sufficient to decide whether the caption truthfully describes the image in its original context.",
                              "true": "The supplied information is sufficient to decide whether the caption truthfully describes the image in its original context."}}

def suff_prob(result):
    '''P(sufficient) from a predict() result for the single suff question.'''
    ans = result['answers']['suff']
    if 'probabilities' in ans and ans['probabilities']:
        return float(ans['probabilities']['true'])
    if 'noul' in ans:   # noul-type answers report P(true) in this field
        return float(ans['noul'])
    raise KeyError(f'cannot read sufficiency probability from answer: {ans}')

def sufficiency_pass(agent, items, images_dir, out_path, keeper, tag):
    out_path = Path(out_path)
    done = set()
    if out_path.exists():
        for line in open(out_path):
            r = json.loads(line)
            if r.get('status') == 'ok':
                done.add(r['id'])
    out = open(out_path, 'a')
    n_new = 0
    for it in items:
        if it['id'] in done:
            continue
        p = Path(images_dir) / it['image_path'] if 'image_path' in it else Path(images_dir) / it['image']
        ok, reason, img = vs.verify_image_bytes(p.read_bytes())
        if not ok:
            out.write(json.dumps({'id': it['id'], 'status': f'skip:{reason}'}) + '\n')
            out.flush()
            continue
        with torch.inference_mode():
            result = agent.predict({'context': it['caption'], 'image': img},
                                   {'suff': SUFF_QUESTION},
                                   n_permutations=VCFG['n_permutations'],
                                   batch_size=VCFG['batch_size'],
                                   prefix_cache=VCFG['prefix_cache'],
                                   temperature=VCFG['temperature'],
                                   strict=VCFG['strict'])
        out.write(json.dumps({'id': it['id'], 'gold': it['gold'],
                              'p_sufficient': suff_prob(result),
                              'status': 'ok'}) + '\n')
        out.flush()
        n_new += 1
        keeper.maybe_save([out_path], manifest={'run': tag, 'rows_done': len(done) + n_new})
    out.close()
    keeper.save_verified(out_path)
    print(f'{tag}: {n_new} new sufficiency rows')
    return out_path

TUNE_ITEMS = [json.loads(l) for l in open(INPUTS / 'scale_tune_items.jsonl')]
suff_probe_path = WORK / 'suff_probe.jsonl'
# Load the scale agent (Run 1 cells define agent_scale; the race runner omits them).
# Same checkpoint and loader as Run 1: scale_probe, bf16, max_len 1024.
agent_scale = load_agent(INPUTS / 'ckpts' / 'scale_probe')
sufficiency_pass(agent_scale, ITEMS, PROBE_IMAGES, suff_probe_path, keeper2, RUN2 + ':probe')
TUNE_IMAGES = INPUTS / 'scale_tune_images'
suff_tune_path = WORK / 'suff_tune.jsonl'
sufficiency_pass(agent_scale, TUNE_ITEMS, TUNE_IMAGES, suff_tune_path, keeper2, RUN2 + ':tune')
print('sufficiency pass done (300 probe + 204 tune)')
# ---- Run 2, steps 2+3: tune pass-1 labels, representations, the frozen probe ----
# Tune pass-1 read: trigger 3's failure labels come from these verdicts.
tune_items_path = WORK / 'tune_items_for_judge.jsonl'
with open(tune_items_path, 'w') as f:
    for it in TUNE_ITEMS:
        f.write(json.dumps(it) + '\n')
tune_preds_path = WORK / 'preds_tune_pass1.jsonl'
done = set()
if tune_preds_path.exists():
    for line in open(tune_preds_path):
        r = json.loads(line)
        if r.get('status') == 'ok':
            done.add((r['id'], r['arm']))
out = open(tune_preds_path, 'a')
for it in TUNE_ITEMS:
    if (it['id'], 'P1') in done:
        continue
    p = TUNE_IMAGES / it['image_path'] if 'image_path' in it else TUNE_IMAGES / it['image']
    ok, reason, img = vs.verify_image_bytes(p.read_bytes())
    if not ok:
        out.write(json.dumps({'id': it['id'], 'arm': 'P1', 'gold': it['gold'],
                              'status': f'skip:{reason}'}) + '\n')
        out.flush()
        continue
    with torch.inference_mode():
        result = agent_scale.predict({'context': it['caption'], 'image': img},
                                     {'native': V1_NATIVE, 'fake': V1_FAKE},
                                     n_permutations=VCFG['n_permutations'],
                                     batch_size=VCFG['batch_size'],
                                     prefix_cache=VCFG['prefix_cache'],
                                     temperature=VCFG['temperature'],
                                     strict=VCFG['strict'])
    dec = decode_answers(result, LABELS)
    out.write(json.dumps({'id': it['id'], 'arm': 'P1', 'gold': it['gold'],
                          'route': 'pair_only', 'status': 'ok', **dec}) + '\n')
    out.flush()
    keeper2.maybe_save([tune_preds_path], manifest={'run': RUN2 + ':tune-pass1'})
out.close()
keeper2.save_verified(tune_preds_path)
tune_rows = read_rows(tune_preds_path, 'P1')
print(f'tune pass-1 rows: {len(tune_rows)} of 200')
assert len(tune_rows) == 204, ('tune pass-1 read is incomplete; the representation '
                               'probe may not be fit on a partial or misaligned set')
# ---- Run 2, step 3 continued: readout features and the logistic probe ----
# Features: the model forward's second output (the readout activations
# the trainer itself uses), the full act vector per item, taken from the
# item's choice-form trainer example and joined by id. The probe is fit
# on tune items ONLY and frozen before probe items are scored (PRD fix 2).
# REPAIRED 2026-11-29: the original text here said mean-pooled; the
# pooling was the scalar-flattening defect and is removed.
import numpy as np
import laya_trainer as lt

torch_mod, laya_mod, vlm_train = lt._laya_modules()
model = agent_scale.model
processor = agent_scale.processor

def readout_features(records_path, dataset='ncp'):
    """REPAIRED 2026-11-29. One deterministic pass over the records in
    file order. The original looped over vlm_train.ItemStream, which is
    an endless sampling stream (draws with replacement, grouped, no
    roster order, no end), and collapsed the forward's act output to
    one scalar per draw with .mean(dim=1). The repair builds each
    example's item directly with make_item (fixed-seed option order,
    one draw per example in file order), keeps the FULL act vector for
    the example, and returns every row keyed by its record id, so no
    downstream step ever aligns features to items by position. A
    make_item failure raises and stops the run (fail closed); the
    stream's silent skip is not carried over."""
    import random as _random
    from laya.vlm import collate_vlm
    examples = lt._examples(vlm_train, str(records_path), form=None, dataset=dataset)
    rng = _random.Random(0)
    pad_id = processor.tokenizer.pad_token_id
    feats, record_ids = [], []
    with torch.inference_mode():
        for ex in examples:
            it = vlm_train.make_item(processor, ex, rng)
            b = collate_vlm([it], pad_id)
            b = {k: (v.to('cuda') if torch.is_tensor(v) else v) for k, v in b.items()}
            logits, act = model(b['input_ids'], b['attention_mask'], b['marker_pos'],
                                b['marker_mask'], b['qtype'],
                                pixel_values=b.get('pixel_values'),
                                pixel_attention_mask=b.get('pixel_attention_mask'),
                                option_span=b.get('option_span'),
                                raw_pixels=b.get('raw_pixels'),
                                image_mask=b.get('image_mask'))
            a = act.float()
            # The full activation vector for this example: the act
            # head's output row, reshaped flat, nothing pooled away.
            feats.append(a.reshape(a.shape[0], -1).cpu().numpy())
            record_ids.append(ex['id'])
    return record_ids, np.concatenate(feats)


def join_features(record_ids, feats, roster_ids, form='native'):
    """REPAIRED 2026-11-29. Join extracted features to items by id, on
    the declared form. Selects each roster item's form record (record
    id '<item>:<form>') and asserts the selection is EXACTLY the
    roster: every roster item once, no duplicates, no extras. Returns
    the feature matrix in roster order. Any mismatch raises; nothing
    is aligned positionally."""
    suffix = ':' + form
    roster = list(roster_ids)
    roster_set = set(roster)
    by_item = {}
    for j, rid in enumerate(record_ids):
        if rid.endswith(suffix):
            item = rid[:-len(suffix)]
            assert item not in by_item, f'duplicate {form} record for {item}'
            by_item[item] = feats[j]
    missing = [i for i in roster if i not in by_item]
    extra = [i for i in by_item if i not in roster_set]
    assert not missing and not extra, (
        f'feature roster mismatch: {len(missing)} roster items without a '
        f'{form} feature row, {len(extra)} feature rows outside the roster')
    return np.stack([by_item[i] for i in roster])

# REPAIRED 2026-11-29: _examples returns the study's two-form records;
# the feature for an item is its choice-form (:native) record's row,
# joined by id through join_features with an exact roster assertion.
# No positional slicing anywhere in the feature path.
tune_ids = [it['id'] for it in TUNE_ITEMS if it['id'] in tune_rows]
tune_record_ids, tune_feats = readout_features(INPUTS / 'scale_tune_records.jsonl')
X_tune = join_features(tune_record_ids, tune_feats, tune_ids)
probe_record_ids, probe_feats = readout_features(INPUTS / 'probe_records.jsonl')
print('feature shapes: tune', X_tune.shape,
      '| probe rows keyed by record id:', len(probe_record_ids))

from sklearn.linear_model import LogisticRegression
y_tune = np.array([1.0 if is_failure(tune_rows[i]) else 0.0 for i in tune_ids])
probe_clf = LogisticRegression(C=1.0, max_iter=1000)
probe_clf.fit(X_tune, y_tune)
PROBE_SCORE = {}   # filled in the scoring cell from the probe-item features
np.save(WORK / 'X_probe.npy', probe_feats)
(WORK / 'X_probe_ids.json').write_text(json.dumps(probe_record_ids))
keeper2.save_verified(WORK / 'X_probe.npy', 'X_probe.npy')
keeper2.save_verified(WORK / 'X_probe_ids.json', 'X_probe_ids.json')
print('representation probe fit on tune items only and frozen:',
      'tune failures', int(y_tune.sum()), 'of', len(y_tune))
# ---- Run 2, step 4: the race, scored exactly as registered ----
from sklearn.metrics import roc_auc_score

suff = {}
for line in open(suff_probe_path):
    r = json.loads(line)
    if r.get('status') == 'ok':
        suff[r['id']] = r
race_ids = [i for i in ids if i in suff]
assert len(race_ids) == 300, f'race covers {len(race_ids)} items, not 300'
y_fail = np.array([1.0 if FAIL[i] else 0.0 for i in race_ids])

score_disagreement = np.array([abs(pass1[i]['probabilities']['falsified']
                                   - pass1[i]['fake_probability']) for i in race_ids])
score_sufficiency = np.array([1.0 - suff[i]['p_sufficient'] for i in race_ids])
# REPAIRED 2026-11-29: probe features joined to the race roster by id,
# exact roster assertion inside join_features; no file-order slice.
Xp = join_features(probe_record_ids, probe_feats, race_ids)
score_probe = probe_clf.predict_proba(Xp)[:, 1]

def auc_interval(score_a, score_b, y, resamples=10000, seed=20261122):
    import random
    rng = random.Random(seed)
    n = len(y)
    diffs = []
    for _ in range(resamples):
        idx = [rng.randrange(n) for _ in range(n)]
        if len(set(y[idx])) < 2:
            continue
        diffs.append(roc_auc_score(y[idx], score_a[idx])
                     - roc_auc_score(y[idx], score_b[idx]))
    diffs.sort()
    m = len(diffs)
    return [round(diffs[int(0.025 * m)], 4), round(diffs[int(0.975 * m)], 4)]

aucs = {'disagreement': round(roc_auc_score(y_fail, score_disagreement), 4),
        'sufficiency': round(roc_auc_score(y_fail, score_sufficiency), 4),
        'representation_probe': round(roc_auc_score(y_fail, score_probe), 4)}
auc_diff_ci = auc_interval(score_sufficiency, score_disagreement, y_fail)

GRID = [round(0.05 * k, 2) for k in range(1, 21)]
def matched_coverage(score, final_mask=None):
    """REPAIRED 2026-11-29. The score is a failure risk, so the decided
    set at each coverage is the k LOWEST-risk items. The original
    sorted descending (np.argsort(-score)) and decided the riskiest
    items first, the reverse of the registered intent; its comment
    claimed the opposite of its code. Coverage is reported from the
    final decision mask, after the optional later-stage final_mask is
    applied, never from the nominal grid point alone."""
    order = np.argsort(score, kind='stable')   # ascending: lowest risk decided first
    n = len(race_ids)
    curve = {}
    for cov in GRID:
        k = int(round(cov * n))
        decided_idx = set(order[:k].tolist()) if cov < 1.0 else set(range(n))
        if final_mask is not None:
            decided_idx &= set(final_mask)
        decided = [race_ids[j] for j in sorted(decided_idx)]
        s = arm_scores({i: pass1[i] for i in decided}, decided) if decided else None
        lost_correct = sum(1 for j in range(n)
                           if j not in decided_idx
                           and not FAIL[race_ids[j]])
        curve[str(cov)] = {'decided_acc': s['headline_acc'] if s else None,
                           'lost_correct': lost_correct,
                           'selective_risk': (round(1 - s['headline_acc'], 4) if s else None),
                           'actual_coverage': round(len(decided) / n, 4)}
    return curve

curves = {'disagreement': matched_coverage(score_disagreement),
          'sufficiency': matched_coverage(score_sufficiency),
          'representation_probe': matched_coverage(score_probe)}
band = [str(round(0.05 * k, 2)) for k in range(5, 16)]   # 0.25 to 0.75 decided
suff_band_ok = all(curves['sufficiency'][c]['decided_acc']
                   >= curves['disagreement'][c]['decided_acc'] for c in band)
if aucs['sufficiency'] > aucs['disagreement'] and auc_diff_ci[0] > 0 and suff_band_ok:
    race_verdict = 'SUFFICIENCY WINS'
elif (aucs['representation_probe'] > aucs['sufficiency']
      and aucs['representation_probe'] > aucs['disagreement']):
    race_verdict = 'PROBE WINS (claim becomes geometric, not typed)'
else:
    race_verdict = 'TIE OR SUFFICIENCY NOT SUPPORTED (disagreement stands)'
# ------ Sensitivity refit (filed amendment, owner-authorized 2026-11-29) ------
# Re-fit the representation probe on 204 minus the last 4 tune items by numeric item-ID
# order (200 items) and re-evaluate the winner with the same rule. The main race
# above is unchanged; this is a descriptive sensitivity check only. If the winner
# flips, the race is reported as fit-set-sensitive.
_sens_sorted = sorted(tune_ids, key=lambda s: int(s.split(':')[-1]))
_sens_keep = set(_sens_sorted[:-4])
_sens_idx = [i for i, _tid in enumerate(tune_ids) if _tid in _sens_keep]
assert len(_sens_idx) == 200
from sklearn.linear_model import LogisticRegression as _LR
_sens_clf = _LR(C=1.0, max_iter=1000)
_sens_clf.fit(X_tune[_sens_idx], y_tune[_sens_idx])   # REPAIRED: X_tune is the id-joined matrix in tune_ids order; no positional slice
_sens_score_probe = _sens_clf.predict_proba(Xp)[:, 1]   # REPAIRED: Xp is the id-joined matrix in race_ids order; no positional slice
_sens_auc_probe = round(roc_auc_score(y_fail, _sens_score_probe), 4)
if aucs['sufficiency'] > aucs['disagreement'] and auc_diff_ci[0] > 0 and suff_band_ok:
    _sens_verdict = 'SUFFICIENCY WINS'
elif _sens_auc_probe > aucs['disagreement'] and _sens_auc_probe > aucs['sufficiency']:
    _sens_verdict = 'PROBE WINS (claim becomes geometric, not typed)'
else:
    _sens_verdict = 'TIE OR SUFFICIENCY NOT SUPPORTED (disagreement stands)'
sensitivity = {'fit_set': '204 minus last 4 by numeric item-ID order (200 items)',
               'dropped_ids': _sens_sorted[-4:],
               'representation_probe_auc': _sens_auc_probe,
               'verdict': _sens_verdict,
               'winner_flipped': _sens_verdict != race_verdict,
               'fit_set_sensitive': _sens_verdict != race_verdict}
print('sensitivity refit (200 items):', json.dumps(sensitivity))
results2 = {'run': RUN2, 'prd': 'swarm_tests/sufficiency-race/PRD.md',
            'split': 'NewsCLIPpings validation, frozen 300 probe; probe fit on 204 tune items only; MMFakeBench test untouched',
            'aucs': aucs, 'sufficiency_minus_disagreement_auc_ci95': auc_diff_ci,
            'matched_coverage_curves': curves,
            'sufficiency_band_check_0.25_0.75': suff_band_ok,
            'verdict': race_verdict, 'sensitivity_refit_200_minus_last4': sensitivity}
rp2 = RESULTS / 'sufficiency-race-results.json'
rp2.write_text(json.dumps(results2, indent=1))
keeper2.save_verified(rp2, 'sufficiency-race-results.json')
print(json.dumps({'aucs': aucs, 'auc diff CI': auc_diff_ci, 'verdict': race_verdict}, indent=1))
print('Results written to Drive:', rp2)
runlog.log('run2_race', 'step_done', 'Run 2 complete: ' + json.dumps(results2))
