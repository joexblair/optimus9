"""agent03 chat round 1: my own implementations of C1, C46, C47 written from their RULE TEXT only (no author code), so
the reproduction is independent of the author's script. Writes chat1/mine_C1x.json, mine_C46x.json, mine_C47x.json and
prints the row-set match against the author's dump (auth_*.json, in-window rows with a next event).
python3 chat1_mine.py"""
import json, sys
import numpy as np
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
sys.path.insert(1, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
import data as D
import h3 as H
import chat1_score as S
DIR = S.DIR


def cross_rows(x):
    ov = np.flatnonzero((x[:-1] <= 50) & (x[1:] > 50)) + 1
    un = np.flatnonzero((x[:-1] >= 50) & (x[1:] < 50)) + 1
    return ov, un


def ext_known(x, lb, prev_limited=True):
    """trough KNOWN at the cross back over 50 after a cross under 50 (peak mirror); value = min over the 2 h lookback
    ending at the cross, rows after the previous extremum's row. Returns list of (known, kind, row)."""
    ov, un = cross_rows(x)
    cr = sorted([(i, 'up') for i in ov] + [(i, 'dn') for i in un])
    out, prev, side = [], -1, None
    for t, s in cr:
        if side is None:
            side = s; continue
        if s == side:
            continue
        kind = 'trough' if s == 'up' else 'peak'
        lo = max(t - lb, prev + 1 if prev_limited else 0, 0)
        seg = x[lo:t + 1]
        r = lo + int(np.argmin(seg) if kind == 'trough' else np.argmax(seg))
        out.append((t, kind, r)); prev = r; side = s
    return out


def ext_turn(x, lb, dp=10.0):
    ov, un = cross_rows(x)
    cr = sorted([(i, 'up') for i in ov] + [(i, 'dn') for i in un])
    out, prev = [], -1
    for j, (a, s) in enumerate(cr):
        b = cr[j + 1][0] if j + 1 < len(cr) else None
        seg = x[a:(b if b is not None else len(x))]
        if s == 'dn':     # below 50 from a: trough
            hit = np.flatnonzero(seg - np.minimum.accumulate(seg) >= dp)
        else:
            hit = np.flatnonzero(np.maximum.accumulate(seg) - seg >= dp)
        if len(hit):
            t = a + int(hit[0])
        elif b is not None:
            t = b
        else:
            continue
        kind = 'trough' if s == 'dn' else 'peak'
        lo = max(t - lb, prev + 1, 0)
        r = lo + int(np.argmin(x[lo:t + 1]) if kind == 'trough' else np.argmax(x[lo:t + 1]))
        out.append((t, kind, r)); prev = r
    return out


def latest(n, ex):
    K = np.array([''] * n, object); R = np.full(n, -1)
    for t, k, r in sorted(ex):
        K[t:] = k; R[t:] = r
    return K, R


def since_cross_ok(w):
    """over77 'armed' / recross: ws60r under 50 at some row since its last cross over 77 (true if none yet);
    under23: over 50 since its last cross under 23."""
    n = len(w); ao, au = np.zeros(n, bool), np.zeros(n, bool); o = u = True
    for t in range(n):
        if t and w[t - 1] <= 77 < w[t]: o = False
        if t and w[t - 1] >= 23 > w[t]: u = False
        if w[t] < 50: o = True
        if w[t] > 50: u = True
        ao[t], au[t] = o, u
    return ao, au


def seam_jump(d):
    s = np.flatnonzero(D.seam_in_row(d, 60)); s = s[s > 0]
    out = np.full(d['n'], np.nan); w = d['ws60r']
    for a, b in zip(s, list(s[1:]) + [d['n']]):
        out[a:b] = w[a] - w[a - 1]
    return out


def last_cross_row(x, up=True):
    ov, un = cross_rows(x); c = ov if up else un
    out = np.full(len(x), -1); 
    for i in c:
        out[i:] = i
    return out


def c1(d):
    w = d['ws60r']; n = d['n']; lb = d['L2h']
    ao, au = since_cross_ok(w); J = seam_jump(d)
    K = {L: latest(n, ext_known(d[L], lb))[0] for L in ('ws10r', 'ws15r', 'ws30r')}
    out = []
    for t, k, r in ext_known(d['ws3r'], lb):
        kind = 'over77' if k == 'trough' else 'under23'
        fence = (k == 'trough' and w[t] < 23) or (k == 'peak' and w[t] > 77)
        agree = all(K[L][t] == k for L in K) and ((k == 'trough' and J[t] > 0) or (k == 'peak' and J[t] < 0))
        if (fence or agree) and (ao[t] if kind == 'over77' else au[t]):
            out.append((t, kind))
    return out


def c46(d):
    w = d['ws60r']; n = d['n']; lb = d['L2h']; m120 = 120 // d['step']
    ao, au = since_cross_ok(w)
    KR = {L: latest(n, ext_known(d[L], lb)) for L in ('ws10r', 'ws15r', 'ws30r')}
    up30, dn30 = last_cross_row(d['ws30r'], True), last_cross_row(d['ws30r'], False)
    out = set()
    for L in ('ws3r', 'ws5r', 'ws10r'):
        for t, k, r in ext_known(d[L], lb):
            agree = all(KR[M][0][t] == k for M in KR)
            near15 = agree and abs(r - KR['ws15r'][1][t]) <= m120
            if k == 'trough':
                a = w[t] < 23
                b = 23 <= w[t] < 50 and agree and near15
                c = 50 < w[t] <= 77 and ao[t] and agree and (near15 or (up30[t] >= 0 and t - up30[t] > m120))
                if a or b or c: out.add((t, 'over77'))
            else:
                a = w[t] > 77
                b = 50 < w[t] <= 77 and agree and near15
                c = 23 <= w[t] < 50 and au[t] and agree and (near15 or (dn30[t] >= 0 and t - dn30[t] > m120))
                if a or b or c: out.add((t, 'under23'))
    return sorted(out)


def c47(d):
    w = d['ws60r']; lb = d['L2h']
    ao, au = since_cross_ok(w); J = seam_jump(d)
    out = set()
    for L in ('ws3r', 'ws5r', 'ws10r'):
        for t, k, r in ext_turn(d[L], lb):
            if k == 'trough' and w[t] < 23: out.add((t, 'over77'))
            if k == 'peak' and w[t] > 77: out.add((t, 'under23'))
        for t, k, r in ext_known(d[L], lb):
            if k == 'trough' and 50 < w[t] <= 77 and ao[t] and J[t] > 0: out.add((t, 'over77'))
            if k == 'peak' and 23 <= w[t] < 50 and au[t] and J[t] < 0: out.add((t, 'under23'))
    return sorted(out)


def scored_rows(d, preds):
    r = H.score_x(d, preds)
    return set((p, k) for p, k, ok in r['_rows'])


if __name__ == '__main__':
    for cid, f in (('C1', c1), ('C46', c46), ('C47', c47)):
        P = {}
        for k in ('1min', '3min'):
            d = H.get(k); pr = f(d)
            P[k] = [(int(d['ts_ms'][t]), kk) for t, kk in pr]
            A, _ = S.load_preds(cid)
            a = scored_rows(d, S.preds_rows(d, A[k])); m = scored_rows(d, pr)
            print('%s %s mine %d author %d same %d only-mine %s only-author %s' % (
                cid, k, len(m), len(a), len(m & a), [d['ts_utc'][p] + ' ' + kk for p, kk in sorted(m - a)][:6],
                [d['ts_utc'][p] + ' ' + kk for p, kk in sorted(a - m)][:6]))
        json.dump(P, open('%s/mine_%sx.json' % (DIR, cid), 'w'))
