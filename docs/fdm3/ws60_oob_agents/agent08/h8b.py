"""agent08 helper, sitting 2: per-row causal states of the source lines (read only at or before row t), built on h8.

Every array here is causal: its value at row t uses rows <= t only.
"""
import numpy as np

import h8

DAYS = h8.DAYS
SRC = h8.SRC


def next_kind(table):
    """truth, for diagnostics only: the kind of the next ws60r-to-oob strictly after row t ('' if none)."""
    g = h8.get(table)
    key = 'nextk'
    if key in g:
        return g[key]
    n = len(g['d']['ws60r']); out = np.array([''] * n, dtype=object)
    E, K = g['E'], g['K']
    for t in range(n):
        k = np.searchsorted(E, t, side='right')
        out[t] = K[k] if k < len(E) else ''
    g[key] = out
    return out


def last_oob(table, line, mode='raw', hi=77.0, lo=23.0):
    """per row t: the side of the line's most recent oob cross at or before t: +1 = it crossed over `hi` last,
    -1 = it crossed under `lo` last, 0 = none yet.
    mode 'raw': every cross counts.
    mode '50': a cross counts only when the line has crossed 50 since its last counted cross of the same kind
    (HIS 1129 rule, applied to the line itself)."""
    g = h8.get(table)
    key = ('lastoob', line, mode, hi, lo)
    if key in g:
        return g[key]
    x = g['d'][line]; n = len(x)
    out = np.zeros(n, int); cur = 0
    since_hi = True; since_lo = True   # 50 crossed since the last counted over / under cross
    for t in range(1, n):
        if x[t - 1] >= 50 > x[t]:
            since_hi = True
        if x[t - 1] <= 50 < x[t]:
            since_lo = True
        if x[t - 1] <= hi < x[t] and (mode == 'raw' or since_hi):
            cur = 1; since_hi = False
        if x[t - 1] >= lo > x[t] and (mode == 'raw' or since_lo):
            cur = -1; since_lo = False
        out[t] = cur
    g[key] = out
    return out


def lastext(table, line, rule='x50b'):
    """per row t: (kind of the line's last KNOWN extremum: +1 peak, -1 trough, 0 none; its value; its loc row;
    the row it became known)."""
    g = h8.get(table)
    key = ('lastext', line, rule)
    if key in g:
        return g[key]
    n = len(g['d'][line])
    k = np.zeros(n, int); v = np.full(n, np.nan); loc = np.full(n, -1); kt = np.full(n, -1)
    exs = h8.X(table, line, rule)
    j = 0; ck, cv, cl, ct = 0, np.nan, -1, -1
    for t in range(n):
        while j < len(exs) and exs[j]['t'] <= t:
            e = exs[j]; ck = 1 if e['kind'] == 'peak' else -1; cv = e['val']; cl = e['loc']; ct = e['t']; j += 1
        k[t], v[t], loc[t], kt[t] = ck, cv, cl, ct
    g[key] = (k, v, loc, kt)
    return g[key]


def lastext_of(table, line, kind, rule='x50b'):
    """per row t: value / loc / known row of the line's last known extremum of `kind` ('trough' / 'peak')."""
    g = h8.get(table)
    key = ('lastextof', line, kind, rule)
    if key in g:
        return g[key]
    n = len(g['d'][line])
    v = np.full(n, np.nan); loc = np.full(n, -1); kt = np.full(n, -1)
    exs = [e for e in h8.X(table, line, rule) if e['kind'] == kind]
    j = 0; cv, cl, ct = np.nan, -1, -1
    for t in range(n):
        while j < len(exs) and exs[j]['t'] <= t:
            cv, cl, ct = exs[j]['val'], exs[j]['loc'], exs[j]['t']; j += 1
        v[t], loc[t], kt[t] = cv, cl, ct
    g[key] = (v, loc, kt)
    return g[key]


def concord(table, side_arr, rows=None):
    """diagnostic: at rows in the window (or the given rows) where side_arr != 0, how often the next event matches
    (+1 -> over77, -1 -> under23). Returns correct, n."""
    g = h8.get(table); nk = next_kind(table)
    if rows is None:
        rows = np.arange(g['w0'], len(nk))
    rows = np.asarray(rows, int)
    rows = rows[(rows >= g['w0']) & (side_arr[rows] != 0) & (nk[rows] != '')]
    want = np.where(side_arr[rows] > 0, 'over77', 'under23')
    return int((nk[rows] == want).sum()), int(len(rows))


def src_preds(table, cond, srcs=SRC, rule='x50b'):
    """predictions on source extremum rows: cond(t, kind, e, line) -> bool. trough -> over77, peak -> under23."""
    out = []
    for ln in srcs:
        for e in h8.X(table, ln, rule):
            if cond(e['t'], e['kind'], e, ln):
                out.append((e['t'], h8.side_of(e['kind'])))
    return out


def all_src(table, srcs=SRC, rule='x50b'):
    return [p for ln in srcs for p in h8.P(h8.X(table, ln, rule))]


def ceiling(table):
    """the longest a lead can be under h8's scoring: event ts minus the previous event's ts (minutes)."""
    g = h8.get(table); tm = g['tmin']; E = g['E']
    return [float(tm[E[k]] - tm[E[k - 1]]) for k in range(1, len(E))]


def last_event(table):
    """per row t: the kind of the last counted ws60r-to-oob at or before row t (+1 over77, -1 under23, 0 none),
    counted from row 0 of the table with the HIS 1129 50-crossed rule. Rows before the window (the 2 h lookback) are
    read too, so an event there counts as known."""
    g = h8.get(table)
    if 'lastev' in g:
        return g['lastev']
    x = g['d']['ws60r']; n = len(x); out = np.zeros(n, int); cur = 0
    ok_hi = ok_lo = True
    for t in range(1, n):
        if x[t - 1] >= 50 > x[t]:
            ok_hi = True
        if x[t - 1] <= 50 < x[t]:
            ok_lo = True
        if x[t - 1] <= 77 < x[t] and ok_hi:
            cur = 1; ok_hi = False
        if x[t - 1] >= 23 > x[t] and ok_lo:
            cur = -1; ok_lo = False
        out[t] = cur
    g['lastev'] = out
    return out


def last_deep(table, line, hi=77.0, lo=23.0, rule='x50b'):
    """per row t: the kind of the line's last KNOWN extremum (rule, known at its 50 cross) whose value was beyond the
    fence: +1 = a peak > hi, -1 = a trough < lo, 0 = none yet. Shallow extrema leave it unchanged."""
    g = h8.get(table)
    key = ('lastdeep', line, hi, lo, rule)
    if key in g:
        return g[key]
    n = len(g['d'][line]); out = np.zeros(n, int); cur = 0
    ev = {}
    for e in h8.X(table, line, rule):
        if e['kind'] == 'peak' and e['val'] > hi:
            ev[e['t']] = 1
        elif e['kind'] == 'trough' and e['val'] < lo:
            ev[e['t']] = -1
    for t in range(n):
        cur = ev.get(t, cur); out[t] = cur
    g[key] = out
    return out


def lag_oob(table, line, hi=77.0, lo=23.0):
    """per row t: the line's oob side, updated only at its 50 crosses. At a cross under 50 (a peak is known) the state
    becomes +1 when the line went over `hi` since its last cross over 50; at a cross over 50 (a trough is known) it
    becomes -1 when the line went under `lo` since its last cross under 50. Otherwise it keeps its value."""
    g = h8.get(table)
    key = ('lagoob', line, hi, lo)
    if key in g:
        return g[key]
    x = g['d'][line]; n = len(x); out = np.zeros(n, int); cur = 0
    smax = x[0]; smin = x[0]
    for t in range(1, n):
        if x[t - 1] >= 50 > x[t]:
            if smax > hi:
                cur = 1
            smin = x[t]
        elif x[t - 1] <= 50 < x[t]:
            if smin < lo:
                cur = -1
            smax = x[t]
        smax = max(smax, x[t]); smin = min(smin, x[t])
        out[t] = cur
    g[key] = out
    return out


def add_line(table, name, arr):
    """register a derived line (built from rows <= t only) so lag_oob / X can read it."""
    g = h8.get(table)
    g['d'][name] = np.asarray(arr, float)
    for k in [k for k in list(g.get('xc', {})) if k[0] == name]:
        del g['xc'][k]
    for k in [k for k in list(g) if isinstance(k, tuple) and len(k) > 1 and k[1] == name]:
        del g[k]


def mean5(table):
    d = h8.get(table)['d']
    if 'mean5' not in d:
        add_line(table, 'mean5', np.mean([d[l] for l in SRC], axis=0))
    return d['mean5']


TF = {'ws3r': 3, 'ws5r': 5, 'ws10r': 10, 'ws15r': 15, 'ws30r': 30, 'ws60r': 60}


def seam_dirs(table, line, lo_min=5.0, hi_min=10.0):
    """HIS 1129 the seam jump: for each seam of the line's own TF, the post-seam direction.
    r1 = the first row read after the seam (D.seam_in_row); rk = the last row before the next seam whose read is at
    most `hi_min` minutes after the seam (and at least `lo_min`, else the seam gives no read).
    Returns a list of (known_row rk, r1, direction = x[rk] - x[r1])."""
    g = h8.get(table)
    key = ('seamdir', line, lo_min, hi_min)
    if key in g:
        return g[key]
    d = g['d']; x = d[line]; m = TF[line]
    sr = h8.D.seam_in_row(d, m); ms = h8.D.minutes_since_seam(d, m)
    starts = np.flatnonzero(sr)
    out = []
    for j, r1 in enumerate(starts):
        nxt = starts[j + 1] if j + 1 < len(starts) else len(x)
        cand = [r for r in range(r1, nxt) if ms[r] <= hi_min]
        if not cand:
            continue
        rk = cand[-1]
        if ms[rk] < lo_min or rk == r1:
            continue
        out.append((rk, r1, float(x[rk] - x[r1])))
    g[key] = out
    return out


def seam_state(table, line, hi=77.0, lo=23.0):
    """per row t: the line's state flipped at seams. After the line crosses under 50 it searches a trough: the state
    becomes -1 at the first seam whose post-seam direction (5-10 min) is UP, once the line has gone under `lo` since
    that 50 cross; one flip per cross. After a cross over 50 it searches a peak, mirrored (+1 at the first DOWN seam
    once it has gone over `hi`). Known at the seam read row rk."""
    g = h8.get(table)
    key = ('seamstate', line, hi, lo)
    if key in g:
        return g[key]
    x = g['d'][line]; n = len(x)
    sd = {rk: dr for rk, r1, dr in seam_dirs(table, line)}
    out = np.zeros(n, int); cur = 0; mode = None; done = False; ext = x[0]
    for t in range(1, n):
        if x[t - 1] >= 50 > x[t]:
            mode, done, ext = 'trough', False, x[t]
        elif x[t - 1] <= 50 < x[t]:
            mode, done, ext = 'peak', False, x[t]
        if mode == 'trough':
            ext = min(ext, x[t])
            if not done and ext < lo and t in sd and sd[t] > 0:
                cur, done = -1, True
        elif mode == 'peak':
            ext = max(ext, x[t])
            if not done and ext > hi and t in sd and sd[t] < 0:
                cur, done = 1, True
        out[t] = cur
    g[key] = out
    return out


def ext_seam(table, line):
    """Rule SEAM (HIS 1129 seam jump). After the line crosses under 50 it searches a trough: the trough is KNOWN at the
    first seam read row rk (5-10 min after a seam of its own TF) whose post-seam direction is UP; its value = the min
    over the 2 h lookback [rk-L, rk], loc = that row. One trough per cross under 50. After a cross over 50, a peak
    (first DOWN seam, the 2 h max), mirrored. Returns h8-style dicts."""
    g = h8.get(table)
    cache = g.setdefault('xc', {})
    key = (line, 'seam', None)
    if key in cache:
        return cache[key]
    x = g['d'][line]; L = g['L']; n = len(x)
    sd = {rk: dr for rk, r1, dr in seam_dirs(table, line)}
    out = []; mode = None; done = True
    for t in range(1, n):
        if x[t - 1] >= 50 > x[t]:
            mode, done = 'trough', False
        elif x[t - 1] <= 50 < x[t]:
            mode, done = 'peak', False
        if done or t not in sd:
            continue
        a = max(0, t - L); seg = x[a:t + 1]
        if mode == 'trough' and sd[t] > 0:
            j = a + int(np.argmin(seg)); out.append({'t': t, 'kind': 'trough', 'val': float(x[j]), 'loc': j}); done = True
        elif mode == 'peak' and sd[t] < 0:
            j = a + int(np.argmax(seg)); out.append({'t': t, 'kind': 'peak', 'val': float(x[j]), 'loc': j}); done = True
    cache[key] = out
    return out


def seam_intent(table, line):
    """per row t: the sign of the line's last post-seam direction known at or before t (+1 up, -1 down, 0 none)."""
    g = h8.get(table)
    key = ('seamint', line)
    if key in g:
        return g[key]
    n = len(g['d'][line]); out = np.zeros(n, int); m = {rk: dr for rk, r1, dr in seam_dirs(table, line)}; cur = 0
    for t in range(n):
        if t in m and m[t] != 0:
            cur = 1 if m[t] > 0 else -1
        out[t] = cur
    g[key] = out
    return out
