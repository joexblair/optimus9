"""agent10 helper, sitting 2: the conditions shared by ideas 26-50 in one place (no chain of iNN imports).
Every function takes the table d, the prediction rows i (the row where the prediction is KNOWN) and the kinds k
(H.OVER = from a trough, predicts over77; H.UNDER = from a peak, predicts under23). Every read is at or before row i.
"""
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as _sw

import h10 as H

FAST = ('ws3r', 'ws5r', 'ws10r')


def all_ex(d, rule='cross', lines=H.LINES5):
    I, K, V, L = [], [], [], []
    for j, ln in enumerate(lines):
        e = H.extrema(d, ln, rule)
        I.append(e['known']); K.append(e['kind']); V.append(e['val']); L.append(np.full(len(e['kind']), j))
    return np.concatenate(I), np.concatenate(K), np.concatenate(V), np.concatenate(L)


def fast_ex(d, rule='cross'):
    i, k, v, l = all_ex(d, rule, FAST)
    return i, k, v


def sg(k):
    return np.where(k == H.OVER, 1, -1)


def infence(d, i):
    w = d['ws60r'][i]
    return (w >= 23) & (w <= 77)


def far(d, i, k):
    """ws60r on the far half: trough 23..50, peak 50..77."""
    w = d['ws60r'][i]
    return ((k == H.OVER) & (w >= 23) & (w < 50)) | ((k == H.UNDER) & (w > 50) & (w <= 77))


def beyond(d, i, k):
    """ws60r beyond the far fence: trough ws60r < 23, peak ws60r > 77."""
    w = d['ws60r'][i]
    return ((k == H.OVER) & (w < 23)) | ((k == H.UNDER) & (w > 77))


def pos(d, i, k, lines=('ws15r', 'ws30r'), th=15):
    m = np.ones(len(i), bool)
    for ln in lines:
        m &= sg(k) * (d[ln][i] - 50) >= th
    return m


def toward(d, i, k, mins=30, line='ws60r'):
    back = mins // d['step']
    sl = d[line][i] - d[line][np.maximum(i - back, 0)]
    return sg(k) * sl


def roll(x, lb, fn):
    pad = np.r_[np.full(lb, np.nan), x]
    return fn(_sw(pad, lb + 1), axis=1)


def side_run(d, line):
    """per row: the side of 50 the line is on (1 above, -1 below, 0 at 50), the row of its last cross of 50 (the
    first row of the current side), and the running min (below) / max (above) of the line since that cross."""
    x = d[line]
    n = len(x)
    s = np.where(x > 50, 1, np.where(x < 50, -1, 0))
    start = np.zeros(n, int); ext = np.empty(n)
    a = 0; e = x[0]
    for t in range(n):
        if t > 0 and s[t] != s[t - 1]:
            a = t; e = x[t]
        else:
            e = min(e, x[t]) if s[t] < 0 else max(e, x[t])
        start[t] = a; ext[t] = e
    return s, start, ext


def last_cross_row(d, line, up=True):
    """per row: the row of the line's latest cross over 50 (up=True) or under 50 (up=False) at or before that row;
    -1 before the first."""
    x = d[line]
    n = len(x)
    if up:
        c = np.flatnonzero((x[:-1] <= 50) & (x[1:] > 50)) + 1
    else:
        c = np.flatnonzero((x[:-1] >= 50) & (x[1:] < 50)) + 1
    out = np.full(n, -1, int)
    for r in c:
        out[r:] = r
    return out


def union(*pairs):
    i = np.concatenate([p[0] for p in pairs]); k = np.concatenate([p[1] for p in pairs])
    return i, k


def ev_line(d, res):
    """one short line: per event, the lead (min) of its earliest correct prediction, '-' when not predicted."""
    pi, ok, pk = res['_pi'], res['_ok'], res['_pk']
    tgt = d['nxt'][pi]
    out = []
    for e in range(len(d['ev_i'])):
        m = ok & (tgt == e)
        out.append('%d%s:%s' % (e, 'O' if d['ev_k'][e] == H.OVER else 'U',
                                int(((d['ev_i'][e] - pi[m]) * d['step']).max()) if m.any() else '-'))
    return ' '.join(out)


def wrong_line(d, res):
    """the wrong predictions grouped by the event they point at: event:count."""
    pi, ok, pk = res['_pi'], res['_ok'], res['_pk']
    tgt = d['nxt'][pi]
    bad = tgt[~ok]
    u, c = np.unique(bad, return_counts=True)
    return ' '.join('%d:%d' % (a, b) for a, b in zip(u, c)) or 'none'


def go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes_fn=None):
    """run one idea through h10.run (appends one ledger entry), then print the per-event leads and the wrong
    predictions per event on both tables (short)."""
    import os
    path = 'agent10/i%02d.py' % N
    with open(H.HERE + '/ledger.jsonl') as f:
        assert not any('"n": %d,' % N in s for s in f), 'idea %d is already in the ledger' % N
    R, ent = H.run(N, IDEA, LINES, RULE, COND, YES, gen, base, path, yes_fn=yes_fn)
    for k in ('1min', '3min'):
        d = H.load(k)
        print(k, 'events:', ev_line(d, R[k]))
        print(k, 'wrong by event:', wrong_line(d, R[k]), '| base at level', R['base'][k]['precision_at_level'])
    return R, ent


def lev_yes(lift=0.10, ev=8, days=5, prec=None, lead=None):
    """yes when, on BOTH tables: precision >= base at level + lift (and >= prec if given), events_predicted >= ev,
    days held >= days, and median lead >= lead (if given)."""
    def f(R):
        for k in ('1min', '3min'):
            r, b = R[k], R['base'][k]
            if r['precision'] is None or b.get('precision_at_level') is None:
                return False
            if r['precision'] < b['precision_at_level'] + lift or r['events_predicted'] < ev or r['days_held'] < days:
                return False
            if prec is not None and r['precision'] < prec:
                return False
            if lead is not None and (r['median_lead_min'] is None or r['median_lead_min'] < lead):
                return False
        return True
    return f


_PS = {}


def post_seam_dir(d, line, tf, lo=5.0, hi=10.0):
    """HIS 1129 the seam jump: 'the 5-10 minutes after a seam show the true intent of the line'. Per row: the line's
    direction inside the latest completed lo..hi minute window after a seam of its own TF (midnight grid), read as
    x[last row with minutes_since_seam <= hi] - x[first row with minutes_since_seam >= lo] in the same seam bar.
    Known at that last row and carried forward until the next window completes; nan before the first."""
    key = (d['k'], line, tf, lo, hi)
    if key in _PS:
        return _PS[key]
    import data as D
    ms = D.minutes_since_seam(d, tf)
    sid = np.cumsum(D.seam_in_row(d, tf))
    x = d[line]
    n = len(x)
    out = np.full(n, np.nan)
    inw = (ms >= lo) & (ms <= hi)
    idx = np.flatnonzero(inw)
    cur = np.nan
    j = 0
    known = {}
    # group window rows by seam id
    if len(idx):
        g = sid[idx]
        brk = np.flatnonzero(np.diff(g)) + 1
        for grp in np.split(idx, brk):
            if len(grp) >= 2:
                known[grp[-1]] = x[grp[-1]] - x[grp[0]]
    for t in range(n):
        if t in known:
            cur = known[t]
        out[t] = cur
    _PS[key] = out
    return out
