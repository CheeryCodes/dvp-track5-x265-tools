# ---------------------------------------------------------------
# BD-rate (Bjontegaard delta rate), PCHIP version.
#
# Idea, step by step:
#  1. Each encoder gives 4 points (bitrate R, quality Q) - one per QP.
#  2. Bits grow roughly exponentially with quality, so the curves use
#     log10(R): then they are close to straight and smooth.
#  3. Draw each curve as log10(R) as a function of Q (PCHIP: a smooth
#     curve through the 4 points that never overshoots between them).
#  4. Only compare where BOTH curves exist: the overlapping quality
#     range [lo, hi]. This range is reported with every number.
#  5. Average horizontal gap = (area under test curve - area under
#     anchor curve) / (hi - lo). This is a mean difference of log10(R).
#  6. Turn the log difference back into a ratio: 10**gap.
#     BD-rate = (10**gap - 1) * 100 %. Negative = test needs fewer bits.
# BD-PSNR is the same with the axes swapped: mean vertical gap in dB.
# ---------------------------------------------------------------
import numpy as np
from scipy.interpolate import PchipInterpolator

def _curve(x, y):
    order = np.argsort(x)
    x, y = np.asarray(x, float)[order], np.asarray(y, float)[order]
    if np.any(np.diff(x) <= 0):
        return None                    # not strictly increasing: cannot fit
    return PchipInterpolator(x, y), x[0], x[-1]

def bd_rate(r_anchor, q_anchor, r_test, q_test):
    """Returns (BD-rate in %, lo, hi) with [lo, hi] the overlapping quality range."""
    a = _curve(q_anchor, np.log10(r_anchor))
    t = _curve(q_test, np.log10(r_test))
    if a is None or t is None:
        return np.nan, np.nan, np.nan
    lo, hi = max(a[1], t[1]), min(a[2], t[2])
    if hi <= lo:
        return np.nan, lo, hi          # the curves do not overlap at all
    gap = (t[0].integrate(lo, hi) - a[0].integrate(lo, hi)) / (hi - lo)
    return (10 ** gap - 1) * 100, lo, hi

def bd_psnr(r_anchor, q_anchor, r_test, q_test):
    """Returns (BD-quality, lo, hi): mean quality gap at equal rate, with the
    overlapping range of log10(rate)."""
    a = _curve(np.log10(r_anchor), q_anchor)
    t = _curve(np.log10(r_test), q_test)
    if a is None or t is None:
        return np.nan, np.nan, np.nan
    lo, hi = max(a[1], t[1]), min(a[2], t[2])
    if hi <= lo:
        return np.nan, lo, hi
    return (t[0].integrate(lo, hi) - a[0].integrate(lo, hi)) / (hi - lo), lo, hi
