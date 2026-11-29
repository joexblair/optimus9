"""round 1: refined candidates built on C1 (my idea 95) and C16 (agent04 idea 33).

The idea: C16's fence part reads the extrema of ALL FIVE lines while ws60r is beyond the fence, and on 1min it calls 8
events earlier than the ws3r-only fence part of C1 (per-event table, r1/score.py). C1's band part reaches the 3 events
no fence part reaches. So: the five-line fence part + C1's band part.

  fence5(d, rule)  any extremum of ws3r, ws5r, ws10r, ws15r, ws30r (extremum rule `rule`, known at the cross back over /
                   under 50) known while ws60r[T] < 23 (trough -> over77) / ws60r[T] > 77 (peak -> under23)
  band95(d)        C1's second part: a ws3r xback extremum with ws10r, ws15r, ws30r last xback extrema the same kind AND
                   ws60r's last 60-min seam jump agreeing (> 0 for a trough, < 0 for a peak)
  band99(d)        the same without the seam jump (C3's second part)
  every call is kept only when its kind is armed at T (h5.armed: over77 armed when ws60r has been under 50 since its
  last cross over 77; under23 armed when ws60r has been over 50 since its last cross under 23)

python3 new.py -> writes r1/preds/NEWx.json (same format as extract.py) for score.py
"""
import json
import os
import sys

sys.dont_write_bytecode = True
A1 = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent01'
sys.path.insert(0, A1)
import h  # noqa: E402
import h2  # noqa: E402
import h5  # noqa: E402

L5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')


def fj(d, e, T):
    s = h5.last_step(d, 'ws60r', 60)[T]
    return (e['kind'] == 'trough' and s > 0) or (e['kind'] == 'peak' and s < 0)


def fence_on(d, lines, rule='xback'):
    w = d['ws60r']
    out = []
    for L in lines:
        out += [(t, k) for t, k in h.allext(d, L, rule) if (k == 'over77' and w[t] < 23) or (k == 'under23' and w[t] > 77)]
    return out


def band95(d):
    return h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=fj)


def band99(d):
    return h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'])


NEW = {
    # NEW1 in the round-1 vote: five-line fence + C1 band part, armed
    'NEW1': lambda d: h5.arm_filter(d, fence_on(d, L5) + band95(d)),
    # NEW2 in the round-1 vote: fence on ws3r, ws10r, ws15r, ws30r (no ws5r) + C1 band part, armed (C1's line set)
    'NEW2': lambda d: h5.arm_filter(d, fence_on(d, ('ws3r', 'ws10r', 'ws15r', 'ws30r')) + band95(d)),
    # (working name of NEW1)
    'NEW_A': lambda d: h5.arm_filter(d, fence_on(d, L5) + band95(d)),
    # five-line fence + C3 band part (no seam jump), armed
    'NEW_B': lambda d: h5.arm_filter(d, fence_on(d, L5) + band99(d)),
    # five-line fence alone (xback) - C16 on my extremum rule
    'F5x': lambda d: fence_on(d, L5),
    # five-line fence on lb2h (the whole 2 h lookback, = agent04 Rule A reading)
    'F5w': lambda d: fence_on(d, L5, 'lb2h'),
    # one extra line at a time on the ws3r fence
    'F3_5': lambda d: fence_on(d, ('ws3r', 'ws5r')),
    'F3_10': lambda d: fence_on(d, ('ws3r', 'ws10r')),
    'F3_15': lambda d: fence_on(d, ('ws3r', 'ws15r')),
    'F3_30': lambda d: fence_on(d, ('ws3r', 'ws30r')),
    # NEW_A with the fence read on lb2h (Rule A reading)
    'NEW_Aw': lambda d: h5.arm_filter(d, fence_on(d, L5, 'lb2h') + band95(d)),
}

if __name__ == '__main__':
    for cid, f in NEW.items():
        r = {}
        for k in ('1min', '3min'):
            d = h2.load(k)
            r[k] = {'ts0': int(d['ts_ms'][0]), 'n': int(len(d['ts_ms'])), 'P': sorted(set(f(d)))}
        json.dump(r, open(os.path.join(A1, 'r1', 'preds', cid + '.json'), 'w'))
        print(cid, 'written')
