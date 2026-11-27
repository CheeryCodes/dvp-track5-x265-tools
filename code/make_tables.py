# ---------------------------------------------------------------
# Rebuilds every table and figure of the paper from the raw results
# in results/ (no encoding needed; about one minute).
#
#   python code/make_tables.py
#
# Output: results/tables/*.csv, results/tables/all_tables.md,
#         results/figures/*.png
# ---------------------------------------------------------------
import os, sys, json
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'code'))
import e1_core as c
import analysis as a
c.PROJ = str(ROOT)                       # results/ is read relative to the repository

TAB, FIG = ROOT / 'results' / 'tables', ROOT / 'results' / 'figures'
TAB.mkdir(parents=True, exist_ok=True); FIG.mkdir(parents=True, exist_ok=True)
md = ['# Tables regenerated from results/\n',
      'BD-rate in %: negative = fewer bits than the anchor at equal quality. '
      'Each per-sequence value is followed by the overlapping quality range it was computed over; '
      'a VMAF range reaching above 99 is marked * (VMAF saturated, value not reliable).\n']

def save(name, title, table):
    table.to_csv(TAB / f'{name}.csv')
    md.extend([f'\n## {title}\n', table.to_markdown(), '\n'])
    print(f'\n{title}\n{table}')

# ---------- data ----------
df = a.load_all()
ctrl_csv = ROOT / 'results' / 'CTRL' / 'ctrl_results.csv'
if ctrl_csv.exists():
    ctrl = pd.read_csv(ctrl_csv); ctrl['preset'] = ctrl['preset'].astype(str)
    df = pd.concat([df, ctrl], ignore_index=True)
svt = json.load(open(ROOT / 'results' / 'E1' / 'svt_choice.json'))
SVT1, SVT2 = svt['preset'], svt['preset'] - 1
HM = ('HM 16.22', 'hm', 'ref', 'baseline')
X_MED = ('x265 medium', 'x265', 'medium', 'baseline')
X_SLOW = ('x265 slow', 'x265', 'slow', 'baseline')
V_MED = ('VVenC medium', 'vvenc', 'medium', 'baseline')
V_FAST = ('VVenC fast', 'vvenc', 'fast', 'baseline')
V_G16 = ('VVenC medium GOP 16', 'vvenc', 'medium', 'gop16')
S1 = (f'SVT-AV1 preset {SVT1}', 'svtav1', SVT1, 'baseline')
S2 = (f'SVT-AV1 preset {SVT2}', 'svtav1', SVT2, 'baseline')

def both(name, title, anchor, tests):
    per, mean = a.compare(df, anchor, tests)
    if per.empty: print('skipped (no data):', title); return per, mean
    save(name + '_mean', title + ' (mean of the sequences)', mean)
    save(name + '_per_seq', title + ' (per sequence, with ranges)', per.set_index(['compared', 'seq']))
    return per, mean

# ---------- tables ----------
# t0: E1's x265 and SVT-AV1 runs (first FFmpeg build) against their repeat E1R (build of E2/E3)
e1r_csv = ROOT / 'results' / 'E1R' / 'e1r_results.csv'
if e1r_csv.exists():
    old = a.load_all(use_e1r=False); old = old[old.experiment == 'E1']
    new = pd.read_csv(e1r_csv); new['preset'] = new['preset'].astype(str)
    k = ['encoder', 'preset', 'seq', 'qp']
    m = old.merge(new, on=k, suffixes=('_E1', '_E1R'))
    m['bytes E1R - E1'] = ((m.kbps_E1R - m.kbps_E1) * 1000 * (c.N / c.FPS) / 8).round().astype(int)
    m['PSNR-YUV diff (dB)'] = (m.psnr_yuv_E1R - m.psnr_yuv_E1).round(4)
    m['VMAF diff'] = (m.vmaf_E1R - m.vmaf_E1).round(4)
    save('t0_E1_vs_E1R_runs', 'E1 runs (first FFmpeg build) against their repeat E1R (build of E2 and E3)',
         m.set_index(k)[['kbps_E1', 'kbps_E1R', 'bytes E1R - E1', 'PSNR-YUV diff (dB)', 'VMAF diff']])
    both_old = pd.concat([old.assign(config='first build'), new.assign(config='E1R')], ignore_index=True)
    rows = []
    for enc, pre in m[['encoder', 'preset']].drop_duplicates().itertuples(index=False):
        per, mean = a.compare(both_old, (f'{enc} first build', enc, pre, 'first build'), [(f'{enc} {pre}: E1R vs E1', enc, pre, 'E1R')])
        rows.append(mean)
    sp = ROOT / 'results' / 'E1R' / 'same_pictures.csv'
    if sp.exists():
        t = pd.read_csv(sp)
        save('t0_same_pictures', f'x265: E1 and E1R bitstreams identical once the SEI is removed? {int(t.same_pictures.sum())} of {len(t)}',
             t.set_index(['seq', 'qp']))
    if rows: save('t0_E1R_vs_E1_bdrate', 'BD-rate of the repeat E1R against E1, same encoder and preset (0 = same result)', pd.concat(rows))

both('t1_reproduction_vs_HM', 'Reproduction: against HM 16.22 (paper Fig. 1: VVenC 1.0.0 medium ≈ -37 %)',
     HM, [V_MED, V_G16, X_MED, S1])
both('t2_E1_vs_x265_medium', 'E1: three encoders against x265 medium', X_MED, [S1, V_MED])
both('t3_E2_vs_x265_medium', 'E2: one preset step, against x265 medium', X_MED, [X_SLOW, S1, S2, V_MED, V_FAST])
both('t4_E2_vs_x265_slow', 'E2: VVenC against the stronger anchor x265 slow', X_SLOW, [V_MED, V_FAST])
steps = []
for lab, x, y in [('x265: medium -> slow', X_MED, X_SLOW), (f'SVT-AV1: {SVT1} -> {SVT2}', S1, S2), ('VVenC: medium -> fast', V_MED, V_FAST)]:
    _, m = a.compare(df, x, [(lab,) + y[1:]]); steps.append(m)
if any(len(m) for m in steps): save('t5_E2_one_step_mean', 'E2: what one preset step changes (mean)', pd.concat(steps))
both('t6_GOP16_vs_GOP32', 'Control: VVenC GOP 16 against GOP 32', V_MED, [V_G16])

import dvp_core as d
e3_tests = [(cfg, 'x265', 'medium', cfg) for cfg in d.ABLATIONS]
per3, mean3 = both('t7_E3_ablation', 'E3 ablation: extra bits when one x265 tool is changed (positive = the tool saves bits)', X_MED, e3_tests)
if not per3.empty:
    cols = ['PSNR-Y %', 'PSNR-YUV %', 'VMAF %']
    med3 = per3.groupby('compared', sort=False)[cols].median().round(2)
    save('t7_E3_ablation_median', 'E3 ablation (median of the sequences; used in the paper because of the Beauty outlier)', med3)

tcsv = ROOT / 'results' / 'timing' / 'timing.csv'
if tcsv.exists():
    t = pd.read_csv(tcsv); t['preset'] = t['preset'].astype(str)
    g = t.groupby(['encoder', 'preset', 'config'], sort=False).sec_per_frame
    tt = pd.DataFrame({'mean s/frame': g.mean().round(3), 'min': g.min().round(3), 'max': g.max().round(3), 'runs': g.count()})
    tt['x x265 medium'] = (tt['mean s/frame'] / tt.loc[('x265', 'medium', 'baseline'), 'mean s/frame']).round(2)
    save('t8_timing', f'Encoding time, one session ({t.session.nunique()} session id), QP 32', tt)

# t10: the same comparisons with the SEI bytes removed from the bit rate (check only)
sei = []
for exp in ['E1', 'E1R', 'E2', 'E3', 'CTRL']:
    p = ROOT / 'results' / exp / 'sei_bytes.csv'
    if p.exists(): sei.append(pd.read_csv(p).assign(experiment=exp))
if sei:
    sei = pd.concat(sei, ignore_index=True)
    dn = df.merge(sei[['experiment', 'bitstream', 'sei_bytes']], on=['experiment', 'bitstream'], how='left')
    missing = dn.sei_bytes.isna() & dn.encoder.isin(['x265', 'vvenc', 'hm'])
    dn['sei_bytes'] = dn.sei_bytes.fillna(0)
    has = dn.encoder.isin(['x265', 'vvenc', 'hm'])
    sei_tab = dn[has].groupby('encoder', sort=False).sei_bytes.agg(['min', 'max', 'count'])
    sei_tab['runs without a check'] = missing[has].groupby(dn.encoder[has], sort=False).sum()
    save('t10_sei_bytes', 'SEI bytes per bitstream, by encoder', sei_tab)
    dn['kbps'] = dn.kbps - dn.sei_bytes * 8 / (c.N / c.FPS) / 1000
    checks = [('VVenC medium vs HM 16.22', HM, V_MED), ('x265 medium vs HM 16.22', HM, X_MED),
              ('VVenC medium vs x265 medium', X_MED, V_MED), ('VVenC fast vs x265 slow', X_SLOW, V_FAST)] + \
             [(f'E3 {cfg} vs x265 medium', X_MED, (cfg, 'x265', 'medium', cfg)) for cfg in d.ABLATIONS]
    rows = []
    for lab, anc, tst in checks:
        p1, m1 = a.compare(df, anc, [(lab,) + tst[1:]]); p2, m2 = a.compare(dn, anc, [(lab,) + tst[1:]])
        if m1.empty or m2.empty: continue
        rows.append({'comparison': lab,
                     'PSNR-Y % (mean), as reported': m1['PSNR-Y %'].iloc[0], 'PSNR-Y % (mean), without SEI': m2['PSNR-Y %'].iloc[0],
                     'PSNR-YUV % (median), as reported': round(p1['PSNR-YUV %'].median(), 2),
                     'PSNR-YUV % (median), without SEI': round(p2['PSNR-YUV %'].median(), 2),
                     'VMAF % (median), as reported': round(p1['VMAF %'].median(), 2), 'VMAF % (median), without SEI': round(p2['VMAF %'].median(), 2)})
    if rows: save('t10_without_sei', 'Check: BD-rate with the SEI bytes removed from the bit rate', pd.DataFrame(rows).set_index('comparison'))

# total encoding time of every reported run (decoding and measuring not included)
runs = df                                   # E1, E2, E3 and the control runs
if 'enc_sec' in runs:
    g = runs.groupby(['experiment', 'encoder'], sort=False).enc_sec
    t9 = pd.DataFrame({'runs': g.count(), 'encoding hours': (g.sum() / 3600).round(2)})
    t9.loc[('all', ''), :] = [t9.runs.sum(), t9['encoding hours'].sum().round(2)]
    save('t9_run_times', 'Encoding time of all reported runs (Colab, 2 threads; decoding and measuring not included)', t9)

# ---------- figures (black and white) ----------
if not per3.empty:
    x = np.arange(len(med3)); w = 0.38
    fig, ax = plt.subplots(figsize=(7, 3.4))
    ax.bar(x - w/2, med3['PSNR-YUV %'], w, color='0.25', label='by PSNR-YUV')
    ax.bar(x + w/2, med3['VMAF %'], w, color='white', edgecolor='black', hatch='//', label='by VMAF')
    ax.axhline(0, color='black', lw=0.8); ax.set_xticks(x); ax.set_xticklabels(med3.index, rotation=15)
    ax.set_ylabel('extra bits vs x265 medium (BD-rate %, median)'); ax.legend(frameon=False); ax.grid(axis='y', color='0.85')
    fig.tight_layout(); fig.savefig(FIG / 'fig_E3_ablation.png', dpi=200); plt.close(fig)

if tcsv.exists():
    pts = [(X_MED, 'o'), (X_SLOW, 'o'), (S1, 's'), (S2, 's'), (V_FAST, '^'), (V_MED, '^')]
    _, mA = a.compare(df, X_MED, [p[0] for p in pts[1:]])
    fig, ax = plt.subplots(figsize=(5.5, 3.6))
    for (lab, enc, pre, cfg), mk in pts:
        tm = tt.loc[(enc, str(pre), cfg), 'x x265 medium']
        bd = 0.0 if lab == 'x265 medium' else mA.loc[lab, 'PSNR-Y %']
        ax.plot(tm, bd, mk, color='black', mfc='white'); ax.annotate(lab, (tm, bd), textcoords='offset points', xytext=(5, 5), fontsize=8)
    ax.set_xscale('log'); ax.set_xlabel('encoding time relative to x265 medium'); ax.set_ylabel('BD-rate vs x265 medium (PSNR-Y, %)')
    ax.grid(color='0.85'); fig.tight_layout(); fig.savefig(FIG / 'fig_E2_time_vs_bdrate.png', dpi=200); plt.close(fig)

curves = [(X_MED, 'k-', 'o'), (S1, 'k--', 's'), (V_MED, 'k:', '^'), (HM, 'k-.', 'D')]
for seq in c.SEQS:
    fig, ax = plt.subplots(1, 2, figsize=(9, 3.4))
    for (lab, enc, pre, cfg), ls, mk in curves:
        q = a.curve(df, enc, pre, cfg, seq).sort_values('kbps')
        if q.empty: continue
        ax[0].plot(q.kbps, q.psnr_yuv, ls, marker=mk, mfc='white', label=lab); ax[1].plot(q.kbps, q.vmaf, ls, marker=mk, mfc='white', label=lab)
    for i, yl in enumerate(['PSNR-YUV 6:1:1 (dB)', 'VMAF']):
        ax[i].set_xscale('log'); ax[i].set_xlabel('bitrate (kbit/s)'); ax[i].set_ylabel(yl); ax[i].grid(True, color='0.85')
    ax[0].legend(frameon=False, fontsize=8); fig.suptitle(f'{seq}, 64 frames, random access'); fig.tight_layout()
    fig.savefig(FIG / f'fig_rd_{seq}.png', dpi=200); plt.close(fig)

(TAB / 'all_tables.md').write_text('\n'.join(md))
print('\nwritten:', TAB, FIG)
