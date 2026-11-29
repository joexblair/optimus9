"""agent09 sitting 4 helpers: the seam jump (HIS 1129, BRIEF READ FIRST item 4) and short steering prints.

Seam reads (causal; every value is known at the row it is stored on):
  - seam rows of a TF: data.seam_in_row(d, tf) (a seam of that TF falls between the previous row's read and this row's).
  - post-seam intent of a line x for one seam S: x[r_end] - x[r1], where r1 = the first row read after S (the jump row)
    and r_end = the last row read <= S + win minutes (win = 10 by default, his "5-10 minutes after a seam"). Known at
    r_end. The jump itself (x[r1] - x[r1 - 1]) is NOT in the intent: his "watching the direction of a post-jump line".
  - intent_at(d, line, tf): per row, the latest known post-seam intent (sign and size) and its seam's r1 row.
"""
import sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09')
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
import numpy as np
import data as D
import h9
import common as C
import s3

TF = {'ws3r': 3, 'ws5r': 5, 'ws10r': 10, 'ws15r': 15, 'ws30r': 30, 'ws60r': 60}


def seams(d, tf, win=10.0):
    """list of (r1, r_end) per seam of TF tf: r1 = first row read after the seam, r_end = last row whose read is
    <= seam + win minutes and before the next seam. Seams with r_end == r1 are kept (intent 0)."""
    sr = np.flatnonzero(D.seam_in_row(d, tf)); mss = D.minutes_since_seam(d, tf)
    out = []
    n = len(d['ts_ms'])
    for j, r1 in enumerate(sr):
        nxt = sr[j + 1] if j + 1 < len(sr) else n
        r = r1
        while r + 1 < nxt and mss[r + 1] <= win:
            r += 1
        out.append((int(r1), int(r)))
    return out


def intent_at(d, line, tf=None, win=10.0):
    """per row: (sign, size, r1) of the latest post-seam intent of `line` known at or before the row (sign 0 before the
    first). Known at r_end."""
    tf = tf or TF[line]; x = d[line]; n = len(x)
    sg = np.zeros(n, int); sz = np.zeros(n); r1a = np.full(n, -1)
    for r1, re in seams(d, tf, win):
        v = x[re] - x[r1]
        sg[re] = 1 if v > 0 else (-1 if v < 0 else 0); sz[re] = v; r1a[re] = r1
    # forward fill from each r_end
    known = np.zeros(n, bool)
    for r1, re in seams(d, tf, win):
        known[re] = True
    last = -1
    S, Z, R = np.zeros(n, int), np.zeros(n), np.full(n, -1)
    for i in range(n):
        if known[i]:
            last = i
        if last >= 0:
            S[i], Z[i], R[i] = sg[last], sz[last], r1a[last]
    return S, Z, R


def jump_at(d, line, tf=None):
    """per row: the size of the latest seam jump x[r1] - x[r1 - 1] of `line`, known at r1."""
    tf = tf or TF[line]; x = d[line]; n = len(x)
    J = np.zeros(n); last = None
    sr = set(np.flatnonzero(D.seam_in_row(d, tf)).tolist())
    for i in range(1, n):
        if i in sr:
            last = x[i] - x[i - 1]
        if last is not None:
            J[i] = last
    return J


def filt(preds, keep):
    return [(k, kd) for k, kd in preds if keep(k, kd)]


def kind_sign(kd):
    return 1 if kd == 'over77' else -1


def lines_at(d, k, lines=('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')):
    return ' '.join('%s=%.0f' % (ln[2:-1], d[ln][k]) for ln in lines)


def ext_seam(d, line, tf=None, win=10.0):
    """fn(x, kind) for h9.both: inside each below-50 stretch [a, b) of `line`, the trough is KNOWN at the r_end row of the
    first seam of the line's own TF whose r1 > a and whose post-seam move x[r_end] - x[r1] > 0 (his "the 5-10 minutes
    after a seam show the true intent of the line"), r_end < b; trough = min of x[a : known row + 1]. No such seam ->
    known at b (the cross back over 50), as the stretch rule. Peaks mirror it (move < 0). One extremum per stretch."""
    tf = tf or TF[line]; SM = seams(d, tf, win)
    r1s = np.array([s[0] for s in SM]); res = np.array([s[1] for s in SM])
    def fn(x, kind):
        runs, _ = h9.side_runs(x); want = -1 if kind == 'trough' else 1; out = []
        for j, (a, b, sd) in enumerate(runs):
            if sd != want or j == 0 or b >= len(x):
                continue
            kn = b
            lo = int(np.searchsorted(r1s, a, side='right'))
            for t in range(lo, len(r1s)):
                if res[t] >= b:
                    break
                mv = x[res[t]] - x[r1s[t]]
                if (kind == 'trough' and mv > 0) or (kind == 'peak' and mv < 0):
                    kn = int(res[t]); break
            seg = x[a:kn + 1] if kn < b else x[a:b]
            e = a + int(np.argmin(seg) if kind == 'trough' else np.argmax(seg))
            out.append({'e': e, 'k': kn, 'v': float(x[e]), 'a': a})
        return out
    return fn


def mk_agree(d, gate, lines=('ws3r', 'ws10r'), fns=None, helper='ws10r', helper_fn=None):
    """predictions: extrema of `lines` (fns[line] or the stretch rule) kept by `gate`; a line other than helper counts
    only when the last extremum of helper (helper_fn or the stretch rule, known <= k) is the same kind."""
    fns = fns or {}
    Z = []
    for ln in lines:
        Z += [dict(z, line=ln) for z in h9.both(fns.get(ln, h9.ext_stretch), d[ln])]
    Z.sort(key=lambda z: z['k'])
    XH = h9.both(helper_fn or h9.ext_stretch, d[helper])
    out = []
    for z in Z:
        if not gate(z):
            continue
        if z['line'] != helper:
            q = h9.last_ext_before(XH, z['k'])
            if q is None or q['ext'] != z['ext']:
                continue
        out.append((z['k'], z['kind']))
    return out


def gate68(d, lo=30):
    import idea62
    return C.both_and(s3.g47(d), idea62.gmin(d, lo))
