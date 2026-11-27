# ---------------------------------------------------------------
# E1 core: encode -> decode -> measure, one run at a time.
# Every run appends one row to results/E1/e1_results.csv, so a
# disconnected Colab session can simply be re-run: finished runs
# are skipped.
# ---------------------------------------------------------------
import os, re, csv, json, time, subprocess, glob
import numpy as np

# ---- settings (the notebook may override these before use) ----
PROJ   = '/content/drive/MyDrive/dvp_project'
WORK   = '/content/work'                # fast local disk for temporary files
W, H, FPS, N = 1920, 1080, 120, 64      # 64 frames = 0.53 s = one GOP (one intra picture)
SEQS   = ['Beauty', 'Bosphorus', 'HoneyBee', 'Jockey']
QPS    = [22, 27, 32, 37]               # x265 and VVenC (same QP scale)
VVENC  = '/usr/local/bin/vvencapp'
THREADS = os.cpu_count()                # recorded with every run

X265_RA = ('bframes=7:b-adapt=0:b-pyramid=1:keyint=64:min-keyint=64:'
           'no-open-gop=1:scenecut=0')   # random access, as in the proposal

def yuv_path(seq):
    return f'{PROJ}/data/{seq}_1920x1080_120fps_64f.yuv'

def res_dir():
    d = f'{PROJ}/results/E1'
    os.makedirs(f'{d}/logs', exist_ok=True)
    os.makedirs(WORK, exist_ok=True)
    return d

def run(cmd, log_file):
    """Run a command, save its full output as a log, return wall-clock seconds."""
    t0 = time.time()
    p = subprocess.run(cmd, capture_output=True, text=True)
    sec = time.time() - t0
    with open(log_file, 'w') as f:
        f.write(' '.join(cmd) + '\n\n' + p.stdout + '\n' + p.stderr)
    if p.returncode != 0:
        raise RuntimeError(f'command failed, see {log_file}')
    return sec

# ---------------- the three encoders ----------------
def raw_in(seq):
    return ['-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{W}x{H}',
            '-r', str(FPS), '-i', yuv_path(seq)]

def encode(encoder, preset, seq, qp, out, log):
    if encoder == 'x265':
        cmd = ['ffmpeg', '-y', '-hide_banner', *raw_in(seq), '-frames:v', str(N),
               '-c:v', 'libx265', '-preset', preset,
               '-x265-params', f'qp={qp}:{X265_RA}', '-f', 'hevc', out]
    elif encoder == 'svtav1':
        cmd = ['ffmpeg', '-y', '-hide_banner', *raw_in(seq), '-frames:v', str(N),
               '-c:v', 'libsvtav1', '-preset', str(preset),
               '-svtav1-params', f'rc=0:qp={qp}:aq-mode=0:keyint={N}:scd=0',
               '-f', 'ivf', out]
    elif encoder == 'vvenc':
        cmd = [VVENC, '-i', yuv_path(seq), '-s', f'{W}x{H}', '-c', 'yuv420',
               '-r', str(FPS), '-f', str(N), '--preset', preset, '-q', str(qp),
               '--qpa', '0', '-ip', str(N), '-t', str(THREADS), '-o', out]
    else:
        raise ValueError(encoder)
    return run(cmd, log)

def payload_bytes(path):
    """Bits the codec actually spent: file size minus container overhead.
    .hevc and .266 are raw bitstreams (no container). An .ivf file has a
    32-byte file header plus a 12-byte header per frame."""
    size = os.path.getsize(path)
    if path.endswith('.ivf'):
        size -= 32 + 12 * N
    return size

# ---------------- measuring ----------------
def read_yuv(path, bytes_per_sample):
    """Return Y, U, V as arrays of shape (frames, rows, cols)."""
    dt = np.uint8 if bytes_per_sample == 1 else np.dtype('<u2')
    a = np.fromfile(path, dtype=dt)
    fy, fc = W * H, (W // 2) * (H // 2)
    a = a[: N * (fy + 2 * fc)].reshape(N, fy + 2 * fc)
    y = a[:, :fy].reshape(N, H, W)
    u = a[:, fy:fy + fc].reshape(N, H // 2, W // 2)
    v = a[:, fy + fc:].reshape(N, H // 2, W // 2)
    return y, u, v

def psnr_per_frame(ref, dec):
    """PSNR = 10 log10(255^2 / MSE), computed for each frame, then averaged
    over frames (the convention of the HM/VTM reference software)."""
    err = ref.astype(np.float64) - dec.astype(np.float64)
    mse = np.mean(err ** 2, axis=(1, 2))
    mse = np.maximum(mse, 1e-10)          # a perfect frame would give infinity
    return float(np.mean(10 * np.log10(255.0 ** 2 / mse)))

def measure(bitstream, seq, log):
    """Decode, bring to 8 bits, compute PSNR (Y, U, V, YUV 6:1:1) and VMAF."""
    pix = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0',
                          '-show_entries', 'stream=pix_fmt', '-of', 'csv=p=0',
                          bitstream], capture_output=True, text=True).stdout.strip()
    dec = f'{WORK}/dec.yuv'
    run(['ffmpeg', '-y', '-hide_banner', '-i', bitstream, '-frames:v', str(N),
         '-f', 'rawvideo', '-pix_fmt', pix, dec], log + '.decode.txt')
    ry, ru, rv = read_yuv(yuv_path(seq), 1)
    if pix == 'yuv420p10le':
        # VVenC codes 8-bit input at 10 bits inside. Back to 8 bits with
        # rounding: value8 = (value10 + 2) // 4  (no dithering).
        y, u, v = [np.clip((p.astype(np.int32) + 2) >> 2, 0, 255).astype(np.uint8)
                   for p in read_yuv(dec, 2)]
        # write it back as one 8-bit file (frame by frame: Y, U, V) for VMAF
        with open(dec + '.8', 'wb') as f:
            for i in range(N):
                f.write(y[i].tobytes()); f.write(u[i].tobytes()); f.write(v[i].tobytes())
        os.replace(dec + '.8', dec)
    elif pix == 'yuv420p':
        y, u, v = read_yuv(dec, 1)
    else:
        raise RuntimeError(f'unexpected decoded format {pix}')
    py, pu, pv = psnr_per_frame(ry, y), psnr_per_frame(ru, u), psnr_per_frame(rv, v)
    del y, u, v, ry, ru, rv
    # VMAF (Netflix model vmaf_v0.6.1), decoded first, original second
    vjson = f'{WORK}/vmaf.json'
    run(['ffmpeg', '-hide_banner',
         '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{W}x{H}', '-r', str(FPS), '-i', dec,
         *raw_in(seq), '-frames:v', str(N), '-lavfi',
         f'[0:v][1:v]libvmaf=log_fmt=json:log_path={vjson}:n_threads={THREADS}',
         '-f', 'null', '-'], log + '.vmaf.txt')
    vmaf = json.load(open(vjson))['pooled_metrics']['vmaf']['mean']
    os.remove(dec)
    return dict(psnr_y=py, psnr_u=pu, psnr_v=pv,
                psnr_yuv=(6 * py + pu + pv) / 8, vmaf=vmaf)

# ---------------- one run = one row ----------------
FIELDS = ['experiment', 'encoder', 'preset', 'seq', 'qp', 'frames', 'kbps',
          'psnr_y', 'psnr_u', 'psnr_v', 'psnr_yuv', 'vmaf',
          'enc_sec', 'sec_per_frame', 'threads', 'bitstream']

def done_runs(csv_path):
    if not os.path.exists(csv_path):
        return set()
    with open(csv_path) as f:
        return {(r['encoder'], r['preset'], r['seq'], r['qp']) for r in csv.DictReader(f)}

def one_run(experiment, encoder, preset, seq, qp, csv_path):
    d = res_dir()
    key = (encoder, str(preset), seq, str(qp))
    if key in done_runs(csv_path):
        return None                                   # already measured
    ext = {'x265': 'hevc', 'svtav1': 'ivf', 'vvenc': '266'}[encoder]
    name = f'{encoder}_{preset}_{seq}_qp{qp}'
    bs = f'{d}/bitstreams/{name}.{ext}'
    os.makedirs(f'{d}/bitstreams', exist_ok=True)
    sec = encode(encoder, preset, seq, qp, bs, f'{d}/logs/{name}.encode.txt')
    m = measure(bs, seq, f'{d}/logs/{name}')
    row = dict(experiment=experiment, encoder=encoder, preset=preset, seq=seq, qp=qp,
               frames=N, kbps=payload_bytes(bs) * 8 / (N / FPS) / 1000,
               enc_sec=sec, sec_per_frame=sec / N, threads=THREADS,
               bitstream=os.path.relpath(bs, d), **m)
    new = not os.path.exists(csv_path)
    with open(csv_path, 'a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new: w.writeheader()
        w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items()})
    return row
