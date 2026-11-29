"""Chat round 3 (agent04): score the fresh captures (chat3/preds) with ONE scorer (chat1/score.py: a call lasts until the
next 50-crossed ws60r-to-oob; (row, kind) once; in-window rows with a next event only), check each against its author's
reported numbers, check each fresh capture row by row against my round-2 capture, and check C65 (agent01's own
r2/new2.py) against my C52 OR C41c union and against the other authors' dumps of the same rule.
Columns as chat2/score2.py: clean = gaps with >= 1 correct call and no wrong one; gw = gaps with a wrong call;
m17e = mean EARLIEST-correct lead over 17 events (miss = 0); m17 = mean CALLED lead (from the first row of the unbroken
correct run that ends at the event) over 17 events; unarmed = calls made while the called kind is not armed.
Run: python3 -B score3.py   -> prints the tables, writes chat3/score3.json"""
import json
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'chat1'))
import score as S  # noqa: E402

P3 = os.path.join(HERE, 'preds')
P2 = os.path.join(HERE, '..', 'chat2', 'preds')
P1 = os.path.join(HERE, '..', 'chat1', 'preds')
# (P, C, events_predicted, median lead, days held) as the round-3 candidate list prints them
REP = {
    'C54': ((282, 282, 17, 536, 7), (217, 217, 17, 534, 7)),
    'C65': ((282, 282, 17, 536, 7), (203, 203, 17, 534, 7)),
    'C47': ((384, 380, 17, 477, 7), (268, 266, 17, 468, 7)),
    'C56': ((216, 212, 17, 477, 7), (165, 161, 17, 462, 7)),
    'C12': ((204, 203, 17, 486, 7), (155, 153, 17, 486, 7)),
    'C1': ((158, 158, 17, 477, 7), (116, 116, 17, 462, 7)),
    'C16': ((149, 149, 15, 536, 7), (131, 131, 15, 534, 7)),
    'C52': ((266, 266, 17, 477, 7), (191, 191, 17, 465, 7)),
    'C55': ((183, 183, 17, 536, 7), (133, 133, 17, 534, 7)),
}
POOL = ['C54', 'C65', 'C47', 'C56', 'C12', 'C1', 'C16', 'C41c', 'C52', 'C55', 'NEW1r2']
OLD = {'C54': 'C54', 'C47': 'C47', 'C56': 'C56', 'C12': 'C12', 'C1': 'C1', 'C16': 'C16', 'C41c': 'C41c',
       'C52': 'C52', 'C55': 'C55', 'NEW1r2': 'C61c', 'C65': 'C61c'}


def load(path):
    return json.load(open(path))


def g(cid, where=P3):
    return load(os.path.join(where, cid + '.json'))


def old(cid):
    for p in (P2, P1):
        f = os.path.join(p, OLD[cid] + '.json')
        if os.path.exists(f):
            return load(f)
    raise SystemExit(cid)


def rows(k, P):
    return set((r, kind) for r, kind, ok, j in S.resolve(k, P))


def armed_mask(k):
    d, ev, evi, evk, idx = S.get(k)
    w = d['ws60r']; n = len(w)
    a_o, a_u = np.zeros(n, bool), np.zeros(n, bool)
    lo = hi = True                          # first cross of each kind counts
    for i in range(n):
        if i > 0 and w[i - 1] <= 77 < w[i]:
            lo = False
        if i > 0 and w[i - 1] >= 23 > w[i]:
            hi = False
        if w[i] < 50:
            lo = True
        if w[i] > 50:
            hi = True
        a_o[i], a_u[i] = lo, hi
    return a_o, a_u


def stats(k, P, B):
    s = S.score(k, P, B)
    byj = {}
    for r, kind, ok, j in S.resolve(k, P):
        byj.setdefault(j, []).append(ok)
    s['clean'] = sum(1 for L in byj.values() if all(L))
    a_o, a_u = armed_mask(k)
    s['unarmed'] = sum(1 for r, kind, ok, j in S.resolve(k, P) if not (a_o[r] if kind == 'over77' else a_u[r]))
    return s


def other_dumps(k):
    """Other authors' dumps of the C52 OR C41c rule (read only)."""
    d, ev, evi, evk, idx = S.get(k)
    out = {}
    pa = os.path.join(ROOT, 'agent02', 'chat2', 'preds')
    if os.path.exists(os.path.join(pa, 'C52.json')):
        out['C66 (agent02 chat2/preds C52.json + C41c.json, its detail2.py NEW1)'] = [
            [t, kd, None] for f in ('C52', 'C41c') for t, kd in load(os.path.join(pa, f + '.json'))[k]]
    f = os.path.join(ROOT, 'agent10', 'xc', 'U61c.json')
    if os.path.exists(f):
        r = load(f)[k]
        ts = d['ts_utc']
        out['C76 (agent10 xc/U61c.json)'] = [[str(ts[int(i)]), kk if isinstance(kk, str) else ('over77' if int(kk) == 1 else 'under23'), None]
                                              for i, kk in zip(r['rows'], r['kinds'])]
    f = os.path.join(ROOT, 'agent01', 'r2', 'preds', 'C41c.json')
    if os.path.exists(f):
        out['agent01 r2/preds/C41c.json vs my C41c'] = [[t, kd, None] for t, kd in load(f)[k]]
    return out


def main():
    res = {}
    print('| id | table | C/P reported | C/P re-run | events rep / re-run | median lead rep / re-run | days held rep / re-run | match | clean gaps | gaps with a wrong | unarmed calls | m17e | m17 (called) | level base (author base rows) |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for cid in POOL:
        G = g(cid); res[cid] = {}
        for t, k in enumerate(('1min', '3min')):
            s = stats(k, G[k], G['b' + k])
            rp = REP.get(cid, (None, None))[t]
            if rp:
                m = (s['P'], s['C'], s['evp'], s['held']) == (rp[0], rp[1], rp[2], rp[4]) and s['lead'] is not None and abs(s['lead'] - rp[3]) < .01
                rs = ('%d/%d' % (rp[1], rp[0]), '%d' % rp[2], '%g' % rp[3], '%d' % rp[4], 'yes' if m else 'NO')
            else:
                rs = ('-', '-', '-', '-', '-')
            res[cid][k] = s
            print('| %s | %s | %s | %d/%d | %s / %d | %s / %g | %s / %d | %s | %d | %d | %d | %.1f | %.1f | %s |' % (
                cid, k, rs[0], s['C'], s['P'], rs[1], s['evp'], rs[2], s['lead'], rs[3], s['held'], rs[4], s['clean'],
                s['gw'], s['unarmed'], s['m17e'], s['m17'], '-' if s['lvl'] is None else '%.3f' % s['lvl']))
    print()
    print('| fresh capture | table | in-window rows fresh | rows round 2 | only fresh | only round 2 | identical |')
    print('|---|---|---|---|---|---|---|')
    for cid in POOL:
        for k in ('1min', '3min'):
            A, B = rows(k, g(cid)[k]), rows(k, old(cid)[k])
            print('| %s vs %s (round 2) | %s | %d | %d | %d | %d | %s |' % (cid, OLD[cid], k, len(A), len(B), len(A - B), len(B - A), 'yes' if A == B else 'no'))
    print()
    print('| dump | table | rows | rows of C65 (agent01 r2/new2.py) | only dump | only C65 | identical |')
    print('|---|---|---|---|---|---|---|')
    for k in ('1min', '3min'):
        R65 = rows(k, g('C65')[k]); R41 = rows(k, g('C41c')[k])
        for name, P in other_dumps(k).items():
            A = rows(k, P); ref = R41 if name.startswith('agent01 r2') else R65
            print('| %s | %s | %d | %d | %d | %d | %s |' % (name, k, len(A), len(ref), len(A - ref), len(ref - A), 'yes' if A == ref else 'no'))
        A = rows(k, g('NEW1r2')[k])
        print('| my C52 OR C41c (chat3) | %s | %d | %d | %d | %d | %s |' % (k, len(A), len(R65), len(A - R65), len(R65 - A), 'yes' if A == R65 else 'no'))
    print()
    DAYS = S.DAYS
    print('| id | table | ' + ' | '.join(DAYS) + ' |')
    print('|---|---|' + '---|' * len(DAYS))
    for cid in ('C54', 'C65', 'C47', 'C56', 'C12'):
        for k in ('1min', '3min'):
            pd = res[cid][k].get('per_day') or {}
            print('| %s | %s | %s |' % (cid, k, ' | '.join('%d/%d' % tuple(pd[x][:2]) if x in pd else '-' for x in DAYS)))
    json.dump(res, open(os.path.join(HERE, 'score3.json'), 'w'), indent=0,
              default=lambda o: o.item() if hasattr(o, 'item') else str(o))


if __name__ == '__main__':
    main()
