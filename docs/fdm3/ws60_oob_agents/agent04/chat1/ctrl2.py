"""Chat round 1 (agent04): event-order control timed by extrema, and the gate 'beats the event-order control at its own
rows' for unions. alt@X = the rows of X, each kind replaced by the opposite of the last ws60r-to-oob at or before the row
(rows before the first event keep X's kind). Run: python3 ctrl2.py"""
import json, os
import numpy as np
import score as S
HERE = os.path.dirname(os.path.abspath(__file__))


def alt(k, P):
    d, ev, evi, evk, idx = S.get(k)
    out = []
    for t, kind, h in P:
        j = int(np.searchsorted(evi, idx[t], side='right'))
        out.append([t, kind if j == 0 else ('over77' if evk[j - 1] == 'under23' else 'under23'), h])
    return out


def g(c):
    return json.load(open(os.path.join(HERE, 'preds', c + '.json')))


print('| rows | table | rule C/P | rule m17 | alt@rows C/P | alt@rows m17 | alt@rows called |')
print('|---|---|---|---|---|---|---|')
for spec, src in (('C16 base: every Rule A extremum of the 5 lines', ['C16']), ('C11 base: every R1 extremum of the 5 lines', ['C11']),
                  ('C1 base: every xback ws3r extremum', ['C1'])):
    for k in ('1min', '3min'):
        B = [p for c in src for p in g(c)['b' + k]]
        a = S.score(k, alt(k, B), B)
        print('| %s | %s | - | - | %d/%d | %.1f | %d/17 |' % (spec, k, a['C'], a['P'], a['m17'], a['called']))
for spec in ('C1+C16+C41', 'C16+C41', 'C1+C41', 'C11+C41', 'C16+C22'):
    for k in ('1min', '3min'):
        P = [p for c in spec.split('+') for p in g(c)[k]]
        B = [p for c in spec.split('+') for p in g(c)['b' + k]]
        s = S.score(k, P, B); a = S.score(k, alt(k, P), B)
        print('| %s | %s | %d/%d | %.1f | %d/%d | %.1f | %d/17 |' % (spec, k, s['C'], s['P'], s['m17'], a['C'], a['P'], a['m17'], a['called']))
        if spec == 'C1+C16+C41':
            print('|   per day C/P | %s | %s | | | | |' % (k, ' '.join('%s:%d/%d' % (dd, *s['per_day'][dd]) for dd in S.DAYS)))
            print('|   per event called lead | %s | %s | | | | |' % (k, ' '.join('%s=%s' % (e[:11], v[1]) for e, v in s['per_event'].items())))
            print('|   level base / held | %s | %.3f / %d of 7 | | | | |' % (k, s['lvl'], s['held']))
