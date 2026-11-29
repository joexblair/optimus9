"""round 2, test N (neighbours): the 0-wrong candidates of the two contested slots each rest on one piece that its author
flagged as chosen in-sample on this week. Does the 0 wrong hold when that piece moves one step?

  slot all six:                  C51 (C1 band jump)   C53 (agent03 5-10 min read)   C54 (C41c's seven knobs)
  slot ws3r ws10r ws15r ws30r ws60r: C52 (C1 band jump)                                C55 (C41c's seven knobs)

T1, the C1 band part's jump (in C51, C52). Base: ws60r at the first row read after the hh:00 seam minus the row before
    (known at that row); a trough needs > 0, a peak < 0. Neighbours: threshold th = -2, -1, +1, +2 (trough > th, peak
    < -th); 'lag2' = the row after the first one minus the row before the seam (known one row later); 'pre2' = the first
    row minus two rows before the seam.
T2, agent03's I read (in C53 = C11 + filter). Base: ws60r at the last row read <= 10 min after hh:00 minus the last row
    read <= 5 min after it, known at the first; over77 needs > 0, under23 < 0, on calls made while 23 <= ws60r <= 77.
    Neighbours: th = -2, -1, +1, +2 on that value; windows (4, 9) and (6, 11) min.
T3, C41c's knobs (in C54 = C1 + C16 + C41c, and C55 = C1 + C41c): the 14 one-step variants of sens_c41.py.

BAR, written before the run: a neighbour HOLDS when the candidate keeps 0 gaps with a wrong call and 17/17 events on
BOTH tables. The piece passes when it holds on at least 2/3 of its neighbours (T1 4 of 6, T2 4 of 6, T3 10 of 14).
Ranking use, set before the run: inside a contested slot, the candidates are ordered by the MEDIAN over {base and its
neighbours} of (gaps with a wrong, 1min + 3min), then by the median of mean17 on the lower table.
python3 -B sens.py
"""
import contextlib
import io
import json
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
A1 = ROOT + '/agent01'
sys.path.insert(0, A1 + '/r2')
sys.path.insert(1, A1)
sys.path.insert(2, A1 + '/r1')
sys.path.insert(3, ROOT)
with contextlib.redirect_stdout(io.StringIO()):
    import data as D
    import h2
    import h5
    import new as N
    import score2 as S

SENS = A1 + '/r2/preds/sens'


# ---------- T1: the C1 band jump
def jump_series(d, mode):
    w = d['ws60r']
    first = np.flatnonzero(D.seam_in_row(d, 60))
    first = first[first > 1]
    out = np.full(len(w), np.nan)
    if mode == 'lag2':
        kn = first + 1
        v = w[np.minimum(kn, len(w) - 1)] - w[first - 1]
    elif mode == 'pre2':
        kn = first
        v = w[first] - w[first - 2]
    else:
        kn = first
        v = w[first] - w[first - 1]
    j = -1
    for t in range(len(w)):
        while j + 1 < len(kn) and kn[j + 1] <= t:
            j += 1
        if j >= 0:
            out[t] = v[j]
    return out


def band(d, th=0.0, mode='base'):
    s = jump_series(d, mode)
    f = lambda d_, e, T: (e['kind'] == 'trough' and s[T] > th) or (e['kind'] == 'peak' and s[T] < -th)  # noqa: E731
    return h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f)


L5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')
L4 = ('ws3r', 'ws10r', 'ws15r', 'ws30r')
T1 = {'base': dict(th=0.0, mode='base'), 'th=-2': dict(th=-2.0), 'th=-1': dict(th=-1.0), 'th=+1': dict(th=1.0),
      'th=+2': dict(th=2.0), 'lag2': dict(mode='lag2'), 'pre2': dict(mode='pre2')}


def c51(d, **kw):
    return h5.arm_filter(d, N.fence_on(d, L5) + band(d, **kw))


def c52(d, **kw):
    return h5.arm_filter(d, N.fence_on(d, L4) + band(d, **kw))


# ---------- T2: agent03's I read on C11
def intent(d, a=5.0, b=10.0):
    """agent03 chat1_seam.intent with the 5 / 10 exposed (same body)."""
    sr = D.seam_in_row(d, 60)
    s = np.flatnonzero(sr)
    w = d['ws60r']
    ms = D.minutes_since_seam(d, 60)
    n = len(w)
    out = np.full(n, np.nan)
    known = {}
    for q in s:
        ra = [i for i in range(q, min(q + 12, n)) if ms[i] <= a and (i == q or not sr[i])]
        rb = [i for i in range(q, min(q + 12, n)) if ms[i] <= b and (i == q or not sr[i])]
        if ra and rb and rb[-1] > ra[-1]:
            known[rb[-1]] = w[rb[-1]] - w[ra[-1]]
    cur = np.nan
    for t in range(n):
        if t in known:
            cur = known[t]
        out[t] = cur
    return out


def c53(d, P11, th=0.0, a=5.0, b=10.0):
    v = intent(d, a, b)
    w = d['ws60r']
    out = []
    for p, k in P11:
        if 23 <= w[p] <= 77:
            x = v[p]
            if np.isnan(x) or (k == 'over77' and not x > th) or (k == 'under23' and not x < -th):
                continue
        out.append((p, k))
    return out


T2 = {'base': {}, 'th=-2': dict(th=-2.0), 'th=-1': dict(th=-1.0), 'th=+1': dict(th=1.0), 'th=+2': dict(th=2.0),
      'w4-9': dict(a=4.0, b=9.0), 'w6-11': dict(a=6.0, b=11.0)}


def sc(P_by_k):
    return {k: S.score('x', k, sorted(set(P_by_k[k]))) for k in ('1min', '3min')}


def row(tag, r, ev2='2026-09-29 08:00:00', ev0='2026-09-28 03:00:00'):
    a, b = r['1min'], r['3min']
    holds = a['wgaps'] == 0 and b['wgaps'] == 0 and a['ev'] == 17 and b['ev'] == 17
    lo = min(a['mean17'], b['mean17'])
    p2 = (a['per_event'].get(ev2), b['per_event'].get('2026-09-29 08:00:00'))
    p0 = (a['per_event'].get(ev0), b['per_event'].get('2026-09-28 03:00:00'))
    return {'tag': tag, 'C/P': '%d/%d ; %d/%d' % (a['C'], a['P'], b['C'], b['P']), 'ev': (a['ev'], b['ev']),
            'wg': (a['wgaps'], b['wgaps']), 'wg_ev': sorted(set(a['wgap_events']) | set(b['wgap_events'])),
            'm17': (a['mean17'], b['mean17']), 'm17lo': lo, 'lead#0': p0, 'lead#2': p2, 'holds': holds}


if __name__ == '__main__':
    R = {}
    d1, d3 = S.dget('1min'), S.dget('3min')
    dd = {'1min': d1, '3min': d3}
    for cid, fn in (('C51', c51), ('C52', c52)):
        R[cid] = [row(t, sc({k: fn(dd[k], **kw) for k in dd})) for t, kw in T1.items()]
    P11 = {k: S.src_preds('C11', k) for k in dd}
    R['C53'] = [row(t, sc({k: c53(dd[k], P11[k], **kw) for k in dd})) for t, kw in T2.items()]
    # base C53 must equal agent03's own C53 (get2.py)
    ref = {k: S.src_preds('C53', k) for k in dd}
    print('C53 base == agent03 C53:', all(sorted(set(c53(dd[k], P11[k]))) == ref[k] for k in dd))
    C1 = {k: S.src_preds('C1', k) for k in dd}
    C16 = {k: S.src_preds('C16', k) for k in dd}
    tags = ['base'] + sorted(f[5:-5] for f in os.listdir(SENS) if f.startswith('C41c_') and f != 'C41c_base.json')
    idx = {k: {str(s): i for i, s in enumerate(dd[k]['ts_utc'])} for k in dd}
    for cid, mem in (('C54', (C1, C16)), ('C55', (C1,))):
        R[cid] = []
        for t in tags:
            g = json.load(open(os.path.join(SENS, 'C41c_%s.json' % t)))
            P = {k: sorted(set(sum((m[k] for m in mem), [])) | {(idx[k][ts], kk) for ts, kk in g[k]}) for k in dd}
            R[cid].append(row(t, sc(P)))
    json.dump(R, open(A1 + '/r2/sens.json', 'w'), indent=0)
    for cid, L in R.items():
        print('\n###', cid)
        print('| variant | C/P 1min ; 3min | events | gaps with a wrong 1min / 3min | which gaps | mean17 1min / 3min |'
              ' lead #0 | lead #2 | holds |')
        print('|---|---|---|---|---|---|---|---|---|')
        for x in L:
            print('| %s | %s | %d / %d | %d / %d | %s | %.1f / %.1f | %s / %s | %s / %s | %s |' % (
                x['tag'], x['C/P'], x['ev'][0], x['ev'][1], x['wg'][0], x['wg'][1], ', '.join(x['wg_ev']) or '-',
                x['m17'][0], x['m17'][1], x['lead#0'][0], x['lead#0'][1], x['lead#2'][0], x['lead#2'][1],
                'yes' if x['holds'] else 'no'))
        nb = L[1:]
        h_ = sum(x['holds'] for x in nb)
        med_wg = float(np.median([x['wg'][0] + x['wg'][1] for x in L]))
        med_m = float(np.median([x['m17lo'] for x in L]))
        print('%s: holds on %d of %d neighbours (bar %d) -> %s | median wrong gaps (1min+3min) %.1f | median mean17 lower'
              ' table %.1f' % (cid, h_, len(nb), int(np.ceil(len(nb) * 2 / 3)), 'PASS' if h_ >= np.ceil(len(nb) * 2 / 3)
                               else 'FAIL', med_wg, med_m))
