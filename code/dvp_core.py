# ---------------------------------------------------------------
# E2 and E3 runs, built on the E1 code (e1_core.py) so that every
# experiment encodes, decodes and measures in exactly the same way.
#
# What is new here:
#   * a "config" for x265: extra x265 settings added after the
#     random-access settings, e.g. 'no-sao=1' (used by the E3 ablation)
#   * one results file per experiment (results/E2, results/E3)
#   * an encode-only timing run, so that all timings can be measured
#     again in ONE Colab session (results/timing/timing.csv)
# ---------------------------------------------------------------
import os, csv, time, uuid, subprocess
import e1_core as base

# E3 ablation: one change at a time against x265 medium with every tool on
ABLATIONS = {
    'no-deblock':        'no-deblock=1',             # deblocking filter off
    'no-sao':            'no-sao=1',                 # sample adaptive offset off
    'no-deblock-no-sao': 'no-deblock=1:no-sao=1',    # both in-loop filters off
    'bframes3':          'bframes=3',                # shorter B-frame groups (4 frames)
    'bframes0':          'bframes=0',                # no B-frames at all (I, P, P, ...)
}

SESSION = uuid.uuid4().hex[:8]       # a new id every time the notebook restarts

def exp_dir(exp):
    d = f'{base.PROJ}/results/{exp}'
    os.makedirs(f'{d}/logs', exist_ok=True)
    os.makedirs(f'{d}/bitstreams', exist_ok=True)
    os.makedirs(base.WORK, exist_ok=True)
    return d

def encode(encoder, preset, config, seq, qp, out, log):
    """Same as E1, plus x265 configs. 'baseline' means no extra setting."""
    if encoder == 'x265':
        extra = '' if config == 'baseline' else ':' + ABLATIONS[config]
        cmd = ['ffmpeg', '-y', '-hide_banner', *base.raw_in(seq), '-frames:v', str(base.N),
               '-c:v', 'libx265', '-preset', preset,
               '-x265-params', f'qp={qp}:{base.X265_RA}{extra}:scenecut=0', '-f', 'hevc', out]
        # (later settings override earlier ones, so 'bframes=3' replaces 'bframes=7')
        return base.run(cmd, log)
    return base.encode(encoder, preset, seq, qp, out, log)

FIELDS = ['experiment', 'encoder', 'preset', 'config', 'seq', 'qp', 'frames', 'kbps',
          'psnr_y', 'psnr_u', 'psnr_v', 'psnr_yuv', 'vmaf',
          'enc_sec', 'sec_per_frame', 'threads', 'session', 'bitstream']

def _key(r):
    return (r['encoder'], str(r['preset']), r['config'], r['seq'], str(r['qp']))

def done(csv_path):
    if not os.path.exists(csv_path):
        return set()
    with open(csv_path) as f:
        return {_key(r) for r in csv.DictReader(f)}

def one_run(exp, encoder, preset, config, seq, qp):
    d = exp_dir(exp)
    csv_path = f'{d}/{exp.lower()}_results.csv'
    if (encoder, str(preset), config, seq, str(qp)) in done(csv_path):
        return None                                            # already measured
    ext = {'x265': 'hevc', 'svtav1': 'ivf', 'vvenc': '266'}[encoder]
    name = f'{encoder}_{preset}_{config}_{seq}_qp{qp}'
    bs = f'{d}/bitstreams/{name}.{ext}'
    sec = encode(encoder, preset, config, seq, qp, bs, f'{d}/logs/{name}.encode.txt')
    m = base.measure(bs, seq, f'{d}/logs/{name}')
    row = dict(experiment=exp, encoder=encoder, preset=preset, config=config, seq=seq, qp=qp,
               frames=base.N, kbps=base.payload_bytes(bs) * 8 / (base.N / base.FPS) / 1000,
               enc_sec=sec, sec_per_frame=sec / base.N, threads=base.THREADS, session=SESSION,
               bitstream=os.path.relpath(bs, d), **m)
    new = not os.path.exists(csv_path)
    with open(csv_path, 'a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new: w.writeheader()
        w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items()})
    return row

# ---------------- timing only (no measuring) ----------------
TFIELDS = ['encoder', 'preset', 'config', 'seq', 'qp', 'repeat', 'enc_sec', 'sec_per_frame', 'threads', 'session']

def time_run(encoder, preset, config, seq, qp, repeat):
    """Encode once to a temporary file and record only the time."""
    d = f'{base.PROJ}/results/timing'
    os.makedirs(d, exist_ok=True); os.makedirs(base.WORK, exist_ok=True)
    csv_path = f'{d}/timing.csv'
    if os.path.exists(csv_path):
        with open(csv_path) as f:
            for r in csv.DictReader(f):
                if (r['encoder'], r['preset'], r['config'], r['seq'], r['qp'], r['repeat']) == \
                   (encoder, str(preset), config, seq, str(qp), str(repeat)):
                    return None
    ext = {'x265': 'hevc', 'svtav1': 'ivf', 'vvenc': '266'}[encoder]
    out = f'{base.WORK}/timing.{ext}'
    sec = encode(encoder, preset, config, seq, qp, out, f'{base.WORK}/timing_log.txt')
    os.remove(out)
    row = dict(encoder=encoder, preset=preset, config=config, seq=seq, qp=qp, repeat=repeat,
               enc_sec=round(sec, 3), sec_per_frame=round(sec / base.N, 4),
               threads=base.THREADS, session=SESSION)
    new = not os.path.exists(csv_path)
    with open(csv_path, 'a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=TFIELDS)
        if new: w.writeheader()
        w.writerow(row)
    return row
