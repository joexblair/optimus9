"""agent10 helper, sitting 4: the conditions shared by ideas 76-100. Same contract as h10x / h10y: every function
takes the table d, the prediction rows i (the row where the prediction is KNOWN) and the kinds k (H.OVER = from a
trough, predicts over77; H.UNDER = from a peak, predicts under23). Every read is at or before row i.
"""
import numpy as np

import h10 as H
import h10x as X
import h10y as Y

_Z = {}


def fast(d, rule='cross'):
    """the trigger: ws3r / ws5r / ws10r extrema (row known, kind)."""
    i, k, r, v, l = Y.ex_rows(d, X.FAST, rule)
    return i, k


def base_far(d):
    i, k = fast(d)
    m = X.far(d, i, k)
    return i[m], k[m]


def base_fence(d):
    i, k = fast(d)
    m = X.infence(d, i)
    return i[m], k[m]


def base_near(d):
    i, k = fast(d)
    m = Y.near(d, i, k)
    return i[m], k[m]


def seam_steps(d, line, tf, nback=2):
    """per row: the steps x[s] - x[s-1] on the line's latest nback seam rows (column 0 = latest). nan before."""
    key = ('steps', d['k'], line, tf, nback)
    if key in _Z:
        return _Z[key]
    import data as D
    s = np.flatnonzero(np.asarray(D.seam_in_row(d, tf), bool))
    s = s[s > 0]
    x = d[line]
    n = len(x)
    out = np.full((n, nback), np.nan)
    st = x[s] - x[s - 1]
    j = -1
    for t in range(n):
        while j + 1 < len(s) and s[j + 1] <= t:
            j += 1
        for b in range(nback):
            if j - b >= 0:
                out[t, b] = st[j - b]
    _Z[key] = out
    return out


def prev_of_kind(d, line, kind, rule='cross'):
    """per row: value of the line's latest known extremum of the given kind AND of the one before it (same kind)."""
    key = ('pok', d['k'], line, kind, rule)
    if key in _Z:
        return _Z[key]
    e = H.extrema(d, line, rule)
    n = len(d['ws60r'])
    V0 = np.full(n, np.nan); V1 = np.full(n, np.nan)
    sel = np.flatnonzero(e['kind'] == kind)
    sel = sel[np.argsort(e['known'][sel], kind='stable')]
    prev = np.nan
    for j in sel:
        t = e['known'][j]
        V1[t:] = prev; V0[t:] = e['val'][j]
        prev = e['val'][j]
    _Z[key] = (V0, V1)
    return V0, V1


def run_ext_since_cross(d, line):
    """per row: side of 50, row of the last cross of 50, running min (below) / max (above) since it."""
    key = ('sr', d['k'], line)
    if key not in _Z:
        _Z[key] = X.side_run(d, line)
    return _Z[key]


def count_since(d, i, k, rows_known, kinds, start_rows):
    """per prediction: how many extrema of the given kind == k were known in (start_rows[j], i[j]]."""
    out = np.zeros(len(i), int)
    o = np.argsort(rows_known)
    rk = rows_known[o]; kk = kinds[o]
    for j, (t, kj, a) in enumerate(zip(i, k, start_rows)):
        lo = np.searchsorted(rk, a, 'right'); hi = np.searchsorted(rk, t, 'right')
        out[j] = int((kk[lo:hi] == kj).sum())
    return out


def fence_cross_row(d):
    """per row: the row of ws60r's latest cross of 23 or of 77, in either direction, at or before that row (0 if
    none)."""
    w = d['ws60r']
    c = np.flatnonzero(((w[:-1] - 23) * (w[1:] - 23) < 0) | ((w[:-1] - 77) * (w[1:] - 77) < 0)
                       | ((w[:-1] == 23) | (w[:-1] == 77))) + 1
    out = np.zeros(len(w), int)
    for r in c:
        out[r:] = r
    return out


def max_step_since(d, line, tf, i, k, start):
    """per prediction: the largest seam step of the line toward the predicted side (sg(k) * step) over the seam rows
    s with start[j] <= s <= i[j]; nan when there is none."""
    import data as D
    s = np.flatnonzero(np.asarray(D.seam_in_row(d, tf), bool)); s = s[s > 0]
    x = d[line]
    st = x[s] - x[s - 1]
    out = np.full(len(i), np.nan)
    for j, (t, kk, a) in enumerate(zip(i, k, start)):
        lo = np.searchsorted(s, a, 'left'); hi = np.searchsorted(s, t, 'right')
        if hi > lo:
            out[j] = (X.sg(np.array([kk]))[0] * st[lo:hi]).max()
    return out


def seam_med(d, line, tf):
    """median |x[s] - x[s-1]| over every seam row s of the line's own TF on the table."""
    import data as D
    s = np.flatnonzero(np.asarray(D.seam_in_row(d, tf), bool)); s = s[s > 0]
    return float(np.median(np.abs(d[line][s] - d[line][s - 1])))


def post_seam_move(d, line, tf, lo=5.0, hi=10.0):
    """HIS 1129 seam jump ('the 5-10 minutes after a seam show the true intent of the line'): per row, the line's move
    from the row before its latest seam (x[s-1], the last read of the closed bar) to the last row of the completed
    lo..hi minute window after that seam. Known at that last row, carried forward until the next window completes."""
    key = ('psm', d['k'], line, tf, lo, hi)
    if key in _Z:
        return _Z[key]
    import data as D
    ms = np.asarray(D.minutes_since_seam(d, tf))
    sr = np.asarray(D.seam_in_row(d, tf), bool)
    x = d[line]
    n = len(x)
    out = np.full(n, np.nan)
    cur = np.nan
    s = -1
    pend = None
    for t in range(n):
        if sr[t] and t > 0:
            s = t
            pend = None
        if s > 0 and lo <= ms[t] <= hi:
            pend = x[t] - x[s - 1]
            last_in = t
        if pend is not None and (t + 1 >= n or ms[t + 1] > hi or sr[t + 1]):
            cur = pend
            pend = None
        out[t] = cur
    _Z[key] = out
    return out
