# ---------------------------------------------------------------
# Control runs asked for in the progress-report feedback:
#   * HM 16.22 (the paper's own anchor) on the same four clips
#   * VVenC medium with GOP 16 instead of 32 (isolates the GOP length)
# Measured exactly like E1 (e1_core.measure); results in results/CTRL.
# ---------------------------------------------------------------
import os, csv, time, subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed
import e1_core as base
import dvp_core as d

HM = '/usr/local/bin/TAppEncoderStatic'
HM_CFG = '/usr/local/share/hm/encoder_randomaccess_main.cfg'   # HM's own random-access config (GOP 16)
VVENC_FF = '/usr/local/bin/vvencFFapp'                           # VVenC's expert app: allows --GOPSize

def encode_hm(seq, qp, out, log):
    """HM random access (Main profile, 8-bit), intra period 64 = one intra picture per clip."""
    cmd = [HM, '-c', HM_CFG, '-i', base.yuv_path(seq), '-wdt', str(base.W), '-hgt', str(base.H),
           '-fr', str(base.FPS), '-f', str(base.N), '-q', str(qp), '--InputBitDepth=8',
           f'--IntraPeriod={base.N}', '-b', out, '-o', '/dev/null']
    return base.run(cmd, log)

def encode_vvenc_gop(seq, qp, gop, out, log):
    """VVenC medium as in E1 (QPA off, intra period 64), but with the GOP size set.
    At GOP 32 this gives a bitstream identical to E1's vvencapp run (checked)."""
    cmd = [VVENC_FF, '--preset', 'medium', '-i', base.yuv_path(seq), '-s', f'{base.W}x{base.H}',
           '--InputChromaFormat', '420', '--InputBitDepth', '8', '-fr', str(base.FPS), '-f', str(base.N),
           '-q', str(qp), '--PerceptQPA', '0', '--IntraPeriod', str(base.N), '--GOPSize', str(gop),
           '--Threads', str(base.THREADS), '-b', out]
    return base.run(cmd, log)

CSV = lambda: f'{base.PROJ}/results/CTRL/ctrl_results.csv'

def _paths(encoder, preset, config, seq, qp):
    dd = d.exp_dir('CTRL')
    ext = {'hm': 'hevc', 'vvenc': '266'}[encoder]
    name = f'{encoder}_{preset}_{config}_{seq}_qp{qp}'
    return dd, f'{dd}/bitstreams/{name}.{ext}', f'{dd}/logs/{name}'

def _encode(job):
    encoder, preset, config, seq, qp = job
    dd, bs, log = _paths(*job)
    if os.path.exists(bs):
        return job, float('nan')               # encoded earlier, only the measuring was missing
    tmp = bs + '.part'                         # renamed only when the encoder finished
    if encoder == 'hm':
        sec = encode_hm(seq, qp, tmp, log + '.encode.txt')
    else:
        sec = encode_vvenc_gop(seq, qp, int(config.replace('gop', '')), tmp, log + '.encode.txt')
    os.replace(tmp, bs)
    return job, sec

def _measure_and_save(job, sec):
    encoder, preset, config, seq, qp = job
    dd, bs, log = _paths(*job)
    m = base.measure(bs, seq, log)
    row = dict(experiment='CTRL', encoder=encoder, preset=preset, config=config, seq=seq, qp=qp,
               frames=base.N, kbps=base.payload_bytes(bs) * 8 / (base.N / base.FPS) / 1000,
               enc_sec=sec, sec_per_frame=sec / base.N, threads=base.THREADS, session=d.SESSION,
               bitstream=os.path.relpath(bs, dd), **m)
    new = not os.path.exists(CSV())
    with open(CSV(), 'a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=d.FIELDS)
        if new: w.writeheader()
        w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items()})
    return row

def run_jobs(jobs, parallel=1, show=print):
    """Encode the jobs (several at once if parallel > 1), measuring each one
    as soon as its encode finishes. Jobs already in the results file are skipped."""
    todo = [j for j in jobs if (j[0], str(j[1]), j[2], j[3], str(j[4])) not in d.done(CSV())]
    with ThreadPoolExecutor(max_workers=parallel) as pool:
        futures = [pool.submit(_encode, j) for j in todo]
        for fut in as_completed(futures):
            job, sec = fut.result()
            show(_measure_and_save(job, sec))
