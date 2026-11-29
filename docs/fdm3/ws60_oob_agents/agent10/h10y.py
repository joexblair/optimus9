"""agent10 helper, sitting 3: the conditions shared by ideas 51-75 in one place. Same contract as h10x: every
function takes the table d, the prediction rows i (the row where the prediction is KNOWN) and the kinds k (H.OVER =
from a trough, predicts over77; H.UNDER = from a peak, predicts under23). Every read is at or before row i.
"""
import numpy as np

import h10 as H
import h10x as X

_ST = {}


def ex_rows(d, lines, rule='cross', dp=10.0):
    """trigger extrema of the given lines: known row, kind, extremum row, value, line index."""
    I, K, R, V, L = [], [], [], [], []
    for j, ln in enumerate(lines):
        e = H.extrema(d, ln, rule, dp=dp)
        I.append(e['known']); K.append(e['kind']); R.append(e['row']); V.append(e['val'])
        L.append(np.full(len(e['kind']), j))
    return (np.concatenate(I).astype(int), np.concatenate(K).astype(int), np.concatenate(R).astype(int),
            np.concatenate(V), np.concatenate(L).astype(int))


def near(d, i, k):
    """ws60r on the near half: trough 50..77, peak 23..50."""
    w = d['ws60r'][i]
    return ((k == H.OVER) & (w > 50) & (w <= 77)) | ((k == H.UNDER) & (w >= 23) & (w < 50))


def recross(d, i, k):
    """trough: ws60r under 50 at some row since its last cross over 77 (every such cross; row 0 if none);
    peak: ws60r over 50 at some row since its last cross under 23."""
    w = d['ws60r']
    c77 = np.flatnonzero((w[:-1] <= 77) & (w[1:] > 77)) + 1
    c23 = np.flatnonzero((w[:-1] >= 23) & (w[1:] < 23)) + 1
    out = np.zeros(len(i), bool)
    for j, (t, kk) in enumerate(zip(i, k)):
        c = c77 if kk == H.OVER else c23
        p = c[c <= t]
        a = p[-1] if len(p) else 0
        seg = w[a:t + 1]
        out[j] = (seg < 50).any() if kk == H.OVER else (seg > 50).any()
    return out


def seam_step(d, line, tf):
    """HIS 1129 seam jump, read as the step on the seam: per row, x[s] - x[s-1] where s is the latest row (at or
    before the row) that holds a seam of the line's own TF (D.seam_in_row). Carried forward; nan before the first."""
    key = ('step', d['k'], line, tf)
    if key in _ST:
        return _ST[key]
    import data as D
    s = np.asarray(D.seam_in_row(d, tf), bool)
    x = d[line]
    n = len(x)
    out = np.full(n, np.nan)
    cur = np.nan
    for t in range(1, n):
        if s[t]:
            cur = x[t] - x[t - 1]
        out[t] = cur
    _ST[key] = out
    return out


def post_seam_level(d, line, tf, lo=5.0, hi=10.0):
    """HIS 1129 seam jump, read as the LEVEL: per row, the line's value at the last row with lo <= minutes since its
    own seam <= hi in the latest completed post-seam window. Carried forward until the next window completes."""
    key = ('lvl', d['k'], line, tf, lo, hi)
    if key in _ST:
        return _ST[key]
    import data as D
    ms = np.asarray(D.minutes_since_seam(d, tf))
    sid = np.cumsum(np.asarray(D.seam_in_row(d, tf), int))
    x = d[line]
    n = len(x)
    out = np.full(n, np.nan)
    inw = (ms >= lo) & (ms <= hi)
    idx = np.flatnonzero(inw)
    known = {}
    if len(idx):
        g = sid[idx]
        brk = np.flatnonzero(np.diff(g)) + 1
        for grp in np.split(idx, brk):
            known[grp[-1]] = x[grp[-1]]
    cur = np.nan
    for t in range(n):
        if t in known:
            cur = known[t]
        out[t] = cur
    _ST[key] = out
    return out


def latest_of_kind(d, line, kind, rule='cross'):
    """per row: value, extremum row and known row of the line's latest KNOWN extremum of the given kind
    (H.OVER = trough, H.UNDER = peak); nan / -1 before the first."""
    key = ('lok', d['k'], line, kind, rule)
    if key in _ST:
        return _ST[key]
    e = H.extrema(d, line, rule)
    n = len(d['ws60r'])
    V = np.full(n, np.nan); R = np.full(n, -1, int); KN = np.full(n, -1, int)
    sel = np.flatnonzero(e['kind'] == kind)
    sel = sel[np.argsort(e['known'][sel], kind='stable')]
    for j in sel:
        t = e['known'][j]
        V[t:] = e['val'][j]; R[t:] = e['row'][j]; KN[t:] = t
    _ST[key] = (V, R, KN)
    return V, R, KN
