"""agent08 chat round 4: the full numbers of my three new candidates (each = an id OR the turn-rule fence part on that
id's own lines other than ws60r), beside the id they replace, with base at level, per day, held, per-event leads.
  NEW1 = C54 OR turn(ws3r ws5r ws10r ws15r ws30r)   (agent05's U2; C78 is C54 OR turn(ws3r ws5r ws10r))
  NEW2 = C56 OR turn(ws3r)
  NEW3 = C12 OR turn(ws3r ws15r ws30r)
python3 -B xs11.py
"""
import json
import sys

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import xs  # noqa: E402
from xs3 import base  # noqa: E402
from xs7 import P, U, earliest, T  # noqa: E402

A = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/'
T5 = 'TL:ws3r,ws5r,ws10r,ws15r,ws30r'


def a04base(k):
    bb = set()
    for m in ('C1', 'C16', 'C41c'):
        for q in json.load(open(A + 'agent04/chat1/preds/%s.json' % m))['b' + k]:
            bb.add((q[0], q[1]))
    d = xs.get(k)[0]
    idx = {str(s): j for j, s in enumerate(d['ts_utc'])}
    return [(idx[t], s) for t, s in bb]


ROWS = [  # name, members, base-row builder
    ('C78', ('C1', 'C16', 'C41c', 'A10i52'), lambda k: a04base(k) + P('BT:ws3r,ws5r,ws10r')[k]),
    ('NEW1', ('C1', 'C16', 'C41c', T5), lambda k: a04base(k) + P('BT:ws3r,ws5r,ws10r,ws15r,ws30r')[k]),
    ('C79', ('A01NEW2', 'C41c', 'T4'), lambda k: U('B_A01x4', 'B_A09', 'BT:ws3r,ws10r,ws15r,ws30r')[k]),
    ('C56', ('C48c4',), lambda k: P('B_i95')[k]),
    ('NEW2', ('C48c4', 'TL:ws3r'), lambda k: U('B_i95', 'BT:ws3r')[k]),
    ('C12', ('C12',), lambda k: P('B_C12')[k]),
    ('NEW3', ('C12', 'TL:ws3r,ws15r,ws30r'), lambda k: U('B_C12', 'BT:ws3r,ws15r,ws30r')[k]),
    ('C47', ('C47',), None),
]
R, EL = {}, {}
print('| id | table | C/P | events | median lead (earliest) | gaps with a wrong | lead17 | mean17 | base at level (above50 ; below50) | per day C/P | held |')
print('|---|---|---|---|---|---|---|---|---|---|---|')
for name, mem, bf in ROWS:
    pr = U(*mem); R[name] = {}; EL[name] = {}
    for i, k in enumerate(T):
        r = xs.score(k, pr[k]); el = earliest(k, pr[k])
        R[name][k] = r; EL[name][k] = el
        if bf:
            rate, per, bc, bn = base(k, bf(k), pr[k])
            bt = '%.4f (%d/%d; %s ; %s)' % (rate, bc, bn, per[1], per[0])
        else:
            rate = (0.5322, 0.5465)[i]; bt = "%.4f (author's)" % rate
        held = sum(1 for x in xs.DAYS if r['per_day'][x][1] and r['per_day'][x][0] / r['per_day'][x][1] > rate)
        print('| %s | %s | %d/%d | %d/17 | %s | %d | %.1f | %.1f | %s | %s | %d/7 |' % (
            name, k, r['C'], r['P'], r['ev_any'], r['lead_any'], len(r['wrong_by_event']), sum(el.values()) / 17,
            r['mean17'], bt, ' '.join('%d/%d' % tuple(r['per_day'][x]) for x in xs.DAYS), held))
print()
d1, E1, K1 = xs.get('1min')
ids = ['C78', 'NEW1', 'C56', 'NEW2', 'C12', 'NEW3']
print('## per event: earliest-correct lead (min), 1min / 3min; (w) = wrong calls in the gap')
print('| # | event (1min row) | kind | ' + ' | '.join(ids) + ' |')
print('|---|---|---|' + '---|' * len(ids))
for j in range(len(E1)):
    cells = []
    for c in ids:
        s = []
        for k in T:
            e = EL[c][k].get(j); w = R[c][k]['wrong_by_event'].get(j)
            s.append(('%g' % e if e is not None else '0') + ('(%dw)' % w if w else ''))
        cells.append(' / '.join(s))
    print('| %d | %s | %s | %s |' % (j, d1['ts_utc'][E1[j]], K1[j], ' | '.join(cells)))
print()
print('## wrong calls (row, kind)')
for c in ('NEW2', 'NEW3', 'C56', 'C12'):
    for k in T:
        d, E, K = xs.get(k)
        pr = U(*dict((n, m) for n, m, b in ROWS)[c])[k]
        import numpy as np
        bad = [(d['ts_utc'][t], s, round(float(d['ws60r'][t]), 1)) for t, s in pr if d['in_window'][t]
               and np.searchsorted(E, t, side='right') < len(E) and K[np.searchsorted(E, t, side='right')] != s]
        print(c, k, bad)
