"""agent06 helper, sitting 3 (ledger 51-75) - the seam jump (BRIEF READ FIRST item 4) and shared gates.

Scoring is h6b's (HIS 1129 rules): D.events 50-crossed (17 per table), base at ws60r's own level, per side.

Seam reads (HIS 1129 item 4: "the 5-10 minutes after a seam show the true intent of the line"):
  - a line's seam is its own TF bar seam on the midnight grid (ws60r hh:00:00, ws30r hh:00 / hh:30, ws15r every 15 min).
  - r0 = the first row whose read (ts + 55 s) is after the seam (D.seam_in_row True).
  - pre = the row before r0 (the last read before the seam).
  - r10 = the last row of the same seam bar whose read is <= 10 min after the seam (1min and 3min: the row reading
    9.92 min after the seam for ws15r / ws30r / ws60r).
  - jump = x[r0] - x[pre]; post = x[r10] - x[r0] (the direction of the post-jump line); both known at their own row.
"""
import sys
import numpy as np

AG = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
sys.path.insert(0, AG)
sys.path.insert(0, AG + '/agent06')
import h6, h6b  # noqa: E402

TF = {'ws3r': 3, 'ws5r': 5, 'ws10r': 10, 'ws15r': 15, 'ws30r': 30, 'ws60r': 60}


def _last_seam(read_ms, tf_min):
    p = tf_min * 60000
    return (read_ms // p) * p


def seam_in_row(d, tf):
    read = d['ts_ms'].astype(np.int64) + 55000
    out = np.zeros(len(read), bool)
    out[1:] = _last_seam(read[1:], tf) > read[:-1]
    return out


def min_since_seam(d, tf):
    read = d['ts_ms'].astype(np.int64) + 55000
    return (read - _last_seam(read, tf)) / 60000.0


def seams(d, line, k=10.0):
    """list of dicts per seam of `line`'s TF: r0, pre, rk (last row of the bar reading <= k min after the seam),
    jump, post, plus per-row arrays: last_post[t] = post of the latest seam whose rk <= t (nan before any),
    last_jump[t] likewise (known at r0)."""
    key = ('seams', line, k)
    if key in d:
        return d[key]
    tf = TF[line]; x = d[line]
    sr = np.flatnonzero(seam_in_row(d, tf))
    ms = min_since_seam(d, tf)
    n = len(x)
    out = []
    for a, r0 in enumerate(sr):
        if r0 == 0:
            continue
        nxt = sr[a + 1] if a + 1 < len(sr) else n
        rk = r0
        for t in range(r0, nxt):
            if ms[t] <= k:
                rk = t
            else:
                break
        out.append({'r0': int(r0), 'pre': int(r0 - 1), 'rk': int(rk), 'end': int(nxt - 1),
                    'jump': float(x[r0] - x[r0 - 1]), 'post': float(x[rk] - x[r0])})
    lp = np.full(n, np.nan); lj = np.full(n, np.nan); lrk = np.full(n, -1, int)
    j = 0; cur = np.nan; curj = np.nan; currk = -1
    byr0 = {s['r0']: s for s in out}
    byrk = {}
    for s in out:
        byrk.setdefault(s['rk'], []).append(s)
    for t in range(n):
        if t in byr0:
            curj = byr0[t]['jump']
        if t in byrk:
            cur = byrk[t][-1]['post']; currk = t
        lp[t] = cur; lj[t] = curj; lrk[t] = currk
    d[key] = (out, lp, lj, lrk)
    return d[key]


def seam_agree(d, line, T, s, k=10.0, what='post'):
    """the latest completed seam read of `line` at or before T points the predicted way (s=+1 up, s=-1 down)."""
    _, lp, lj, _ = seams(d, line, k)
    v = lp[T] if what == 'post' else lj[T]
    return bool(np.isfinite(v) and v * s > 0)


ESEAM_TXT = ('E-seam: after the line crosses under 50 (a trough-seeking stretch), at each of its own TF seams whose jump '
             'is > 0 (x[r0] > x[r0-1]) the trough is the minimum of the line over the 2 hour lookback inside that '
             'stretch, known at r0 when the minimum sits before r0 and on a different row from the stretch\'s previous '
             'trough (a new trough each time); peaks mirror it (after a cross over 50, a seam jump < 0)')


def ext_seam(d, line):
    key = ('eseam', line)
    if key in d:
        return d[key]
    x = d[line]; lb = d['lb']
    ph = h6.phase(x)
    sr = seam_in_row(d, TF[line])
    out = []; pstart = 0; last_at = -1
    for t in range(1, len(x)):
        if ph[t] != ph[t - 1]:
            pstart = t; last_at = -1
        if ph[t] == 0 or not sr[t]:
            continue
        lo = max(pstart, t - lb)
        seg = x[lo:t + 1]
        if ph[t] == -1 and x[t] > x[t - 1]:
            at = lo + int(np.argmin(seg))
            if at < t and at != last_at:
                out.append({'known': t, 'side': 1, 'at': at, 'val': float(x[at])}); last_at = at
        elif ph[t] == 1 and x[t] < x[t - 1]:
            at = lo + int(np.argmax(seg))
            if at < t and at != last_at:
                out.append({'known': t, 'side': -1, 'at': at, 'val': float(x[at])}); last_at = at
    d[key] = out
    return out


ETURN_TXT = ('E-turn (control for E-seam): the same rule as E-seam with every row in place of the line\'s own seams: '
             'after the line crosses under 50, at each row whose step is > 0 (x[t] > x[t-1]) the trough is the minimum '
             'of the line over the 2 hour lookback inside that stretch, known at t when the minimum sits before t and on '
             'a different row from the stretch\'s previous trough; peaks mirror it')


def ext_turn_any(d, line):
    key = ('eturn', line)
    if key in d:
        return d[key]
    x = d[line]; lb = d['lb']
    ph = h6.phase(x)
    out = []; pstart = 0; last_at = -1
    for t in range(1, len(x)):
        if ph[t] != ph[t - 1]:
            pstart = t; last_at = -1
        if ph[t] == 0:
            continue
        lo = max(pstart, t - lb)
        seg = x[lo:t + 1]
        if ph[t] == -1 and x[t] > x[t - 1]:
            at = lo + int(np.argmin(seg))
            if at < t and at != last_at:
                out.append({'known': t, 'side': 1, 'at': at, 'val': float(x[at])}); last_at = at
        elif ph[t] == 1 and x[t] < x[t - 1]:
            at = lo + int(np.argmax(seg))
            if at < t and at != last_at:
                out.append({'known': t, 'side': -1, 'at': at, 'val': float(x[at])}); last_at = at
    d[key] = out
    return out


ESEAMP_TXT = ('E-seam-post (his literal phrase "the direction of a post-jump line"): the same rule as E-seam with the '
              'post-jump direction in place of the jump: after the line crosses under 50, at each of its own seams whose '
              'post-jump direction x[r10] - x[r0] is > 0, the trough is the minimum of the line over the 2 hour lookback '
              'inside that stretch, known at r10 when the minimum sits before r10 and on a different row from the '
              'stretch\'s previous trough; peaks mirror it (post < 0)')


def ext_seam_post(d, line, k=10.0):
    key = ('eseamp', line, k)
    if key in d:
        return d[key]
    x = d[line]; lb = d['lb']
    ph = h6.phase(x)
    S = seams(d, line, k)[0]
    out = []; last = {}
    pstart = np.zeros(len(x), int); p = 0
    for t in range(1, len(x)):
        if ph[t] != ph[t - 1]:
            p = t
        pstart[t] = p
    for s in S:
        t = s['rk']
        if ph[t] == 0 or ph[s['r0']] != ph[t]:
            continue
        lo = max(pstart[t], t - lb)
        seg = x[lo:t + 1]
        if ph[t] == -1 and s['post'] > 0:
            at = lo + int(np.argmin(seg)); side = 1
        elif ph[t] == 1 and s['post'] < 0:
            at = lo + int(np.argmax(seg)); side = -1
        else:
            continue
        if at < t and last.get(pstart[t]) != at:
            out.append({'known': t, 'side': side, 'at': at, 'val': float(x[at])}); last[pstart[t]] = at
    d[key] = out
    return out
