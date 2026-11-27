# ---------------------------------------------------------------
# Tables for E2 and E3. Every BD-rate is shown with the overlapping
# quality range it was computed over (lo-hi), as asked for VMAF.
# A VMAF range whose top is above 99 is marked '*': VMAF is close to
# its ceiling there, so that number is not reliable.
# ---------------------------------------------------------------
import os
import pandas as pd
import e1_core as c, e1_bd as bd

METRICS = [('psnr_y', 'PSNR-Y'), ('psnr_yuv', 'PSNR-YUV'), ('vmaf', 'VMAF')]

def load_all():
    """All measured runs of E1, E2 and E3 in one table."""
    parts = []
    e1 = f'{c.PROJ}/results/E1/e1_results.csv'
    df = pd.read_csv(e1); df = df[df.experiment == 'E1'].copy(); df['config'] = 'baseline'
    parts.append(df)
    for exp in ['E2', 'E3']:
        p = f'{c.PROJ}/results/{exp}/{exp.lower()}_results.csv'
        if os.path.exists(p): parts.append(pd.read_csv(p))
    df = pd.concat(parts, ignore_index=True)
    df['preset'] = df['preset'].astype(str)
    return df

def curve(df, encoder, preset, config, seq):
    return df[(df.encoder == encoder) & (df.preset == str(preset)) &
              (df.config == config) & (df.seq == seq)].sort_values('qp')

def compare(df, anchor, tests, seqs=None):
    """anchor and each test = (label, encoder, preset, config).
    Returns (per-sequence table, mean table)."""
    seqs = seqs or c.SEQS
    rows = []
    for t in tests:
        for seq in seqs:
            a, b = curve(df, *anchor[1:], seq), curve(df, *t[1:], seq)
            if len(a) < 4 or len(b) < 4: continue
            row = {'compared': t[0], 'seq': seq}
            for m, name in METRICS:
                v, lo, hi = bd.bd_rate(a.kbps, a[m], b.kbps, b[m])
                row[f'{name} %'] = round(v, 2)
                row[f'{name} range'] = f'{lo:.2f}-{hi:.2f}' + ('*' if m == 'vmaf' and hi > 99 else '')
            rows.append(row)
    per = pd.DataFrame(rows)
    if per.empty: return per, per
    mean = per.groupby('compared', sort=False)[[f'{n} %' for _, n in METRICS]].mean().round(2)
    mean['sequences'] = per.groupby('compared', sort=False).seq.count()
    return per, mean
