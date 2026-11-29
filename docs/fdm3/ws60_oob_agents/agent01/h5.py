"""agent01 helper, sitting 4 - readers on top of h.py / h2.py / h3.py (scoring, base and ledger stay in h2.py).

  seam_dir(d, L, tf, a, b)  HIS 1129 seam jump, a second reading: for each seam of line L's own TF (tf minutes, midnight
                            grid), direction = L at the LAST row whose read is <= b minutes after the seam minus L at the
                            FIRST row whose read is >= a minutes after the seam (same bar). KNOWN at the b row.
                            1-minute table, a=5 b=10: hh:05 row (read 5.92 min) -> hh:09 row (read 9.92 min).
                            3-minute table, a=5 b=10: hh:06 row (6.92 min) -> hh:09 row (9.92 min).
  last_dir(d, L, tf, a, b)  per row T: the last KNOWN direction (nan before the first)
  fence(d, L, rule)         any extremum of line L while ws60r is beyond the fence at T (trough while ws60r < 23 -> over77,
                            peak while ws60r > 77 -> under23) - the idea 39 part
  pos(d, t, kind, lines)    positioning at T: every line in lines above ws60r[T] for a trough-call (over77), below for a
                            peak-call (under23)
  last_kind(d, L, rule)     per row T: +1 if L's last extremum KNOWN at or before T is a trough, -1 a peak, 0 none
"""
import numpy as np

import h
import h2
import h3

D = h2.D
_K = {}


def seam_dir(d, L, tf, a=5, b=10):
    key = ('_sd', d['k'], L, tf, a, b)
    if key in _K:
        return _K[key]
    mss = D.minutes_since_seam(d, tf)
    n = len(mss)
    # bar id: rows whose read sits in the same TF bar share the seam
    read = d['ts_ms'] + 55000
    seam = read - (mss * 60000).round().astype(np.int64)
    kn, v = [], []
    i = 0
    while i < n:
        j = i
        while j + 1 < n and seam[j + 1] == seam[i]:
            j += 1
        rows = np.arange(i, j + 1)
        ra = rows[mss[rows] >= a]
        rb = rows[mss[rows] <= b]
        if len(ra) and len(rb) and rb[-1] > ra[0]:
            kn.append(int(rb[-1]))
            v.append(float(d[L][rb[-1]] - d[L][ra[0]]))
        i = j + 1
    _K[key] = (np.array(kn, int), np.array(v))
    return _K[key]


def last_dir(d, L, tf, a=5, b=10):
    key = ('_ld', d['k'], L, tf, a, b)
    if key in _K:
        return _K[key]
    kn, v = seam_dir(d, L, tf, a, b)
    out = np.full(len(d[L]), np.nan)
    for x, y in zip(kn, v):
        out[x] = y
    # forward fill
    last = np.nan
    for t in range(len(out)):
        if not np.isnan(out[t]):
            last = out[t]
        out[t] = last
    _K[key] = out
    return out


def fence(d, L='ws3r', rule='xback'):
    w = d['ws60r']
    return [(t, k) for t, k in h.allext(d, L, rule) if (k == 'over77' and w[t] < 23) or (k == 'under23' and w[t] > 77)]


def pos(d, t, kind, lines=('ws10r', 'ws15r', 'ws30r')):
    w = d['ws60r'][t]
    v = [d[L][t] for L in lines]
    return all(x > w for x in v) if kind in ('trough', 'over77') else all(x < w for x in v)


def last_kind(d, L, rule='xback'):
    key = ('_lk', d['k'], L, rule)
    if key in _K:
        return _K[key]
    out = np.zeros(len(d[L]), int)
    for e in h.extrema(d, L, rule):
        out[e['known']:] = 1 if e['kind'] == 'trough' else -1
    _K[key] = out
    return out


def p60(d, lines=('ws10r', 'ws15r', 'ws30r'), trig='ws3r', agree=('ws30r', 'ws15r', 'ws10r'), filt=None):
    """idea 60 with configurable lines: trig extremum, agree lines' last extremum same kind, pos(lines), extra filt."""
    def f(dd, e, T):
        return pos(dd, T, e['kind'], lines) and (filt is None or filt(dd, e, T))
    return h2.conf(d, trig, list(agree), filt=f)


def gaps(k, P, show=True):
    """per event: kind, n predictions in the gap before it, n wrong, earliest-correct lead."""
    rows = h3.gap_table(k, P)
    if show:
        for r in rows:
            print('   %s %-7s n %3d wrong %2d lead %s' % r)
    return rows


def armed(d):
    """per row T, from ws60r's own crosses at or before T (every cross, the table's rows):
    arm['over77'][T]  = ws60r has been under 50 at some row since its last cross over 77 (or there is no cross over 77 yet)
    arm['under23'][T] = ws60r has been over 50 at some row since its last cross under 23 (or none yet).
    That is the HIS 1129 50-crossed rule read forward: a cross of that kind at the next row would count."""
    key = ('_arm', d['k'])
    if key in _K:
        return _K[key]
    w = d['ws60r']
    n = len(w)
    ao, au = np.zeros(n, bool), np.zeros(n, bool)
    o_ok, u_ok = True, True
    for t in range(n):
        if t > 0 and w[t - 1] <= 77 < w[t]:
            o_ok = False
        if t > 0 and w[t - 1] >= 23 > w[t]:
            u_ok = False
        if w[t] < 50:
            o_ok = True
        if w[t] > 50:
            u_ok = True
        ao[t], au[t] = o_ok, u_ok
    _K[key] = {'over77': ao, 'under23': au}
    return _K[key]


def arm_filter(d, P):
    a = armed(d)
    return [(t, k) for t, k in P if a[k][t]]


def seam_step(d, L, tf):
    """HIS 1129 seam jump, a third reading: the jump itself = L at the first row whose read is after the seam minus L at
    the row before it. KNOWN at that first row. Returns (known rows, steps)."""
    key = ('_ss', d['k'], L, tf)
    if key in _K:
        return _K[key]
    first = np.flatnonzero(D.seam_in_row(d, tf))
    first = first[first > 0]
    v = d[L][first] - d[L][first - 1]
    _K[key] = (first, v)
    return _K[key]


def last_step(d, L, tf):
    key = ('_ls', d['k'], L, tf)
    if key in _K:
        return _K[key]
    kn, v = seam_step(d, L, tf)
    out = np.full(len(d[L]), np.nan)
    j = -1
    for t in range(len(out)):
        while j + 1 < len(kn) and kn[j + 1] <= t:
            j += 1
        if j >= 0:
            out[t] = v[j]
    _K[key] = out
    return out
