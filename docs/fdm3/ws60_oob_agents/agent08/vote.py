"""agent08 chat round 1: rank every captured candidate from capt/xs.json (xs.py) by one stated rule.
Rule (set before reading the ranking): the event is the unit.
  1. reliability = the LOWER of the two tables' ev_clean (gaps with >= 1 prediction and every prediction correct), of 17
  2. distance    = the LOWER of the two tables' mean17 (mean over all 17 events of the unbroken-correct-run lead, 0 when
                   the event's last prediction is wrong or it has none)
  rank = rank(reliability, high first) + rank(distance, high first); ties -> higher distance. One row per candidate.
Also printed: the ceiling for mean17 (every event called from the row after the previous event; event 0 from the
window open) and, per day, how often the candidate's precision is above / equal to / below the event-order control at
its own rows.
python3 -B vote.py
"""
import json

import numpy as np

import xs

ME = xs.ME
o = json.load(open(ME + 'capt/xs.json'))


def rank(v):
    v = np.asarray(v, float)
    order = (-v).argsort(kind='stable')
    r = np.empty(len(v))
    i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[order[j + 1]] == v[order[i]]:
            j += 1
        r[order[i:j + 1]] = (i + j) / 2 + 1
        i = j + 1
    return r


ids = sorted(o, key=lambda s: int(s[1:]))
rel = [min(o[c][k]['ev_clean'] for k in xs.T) for c in ids]
dis = [min(o[c][k]['mean17'] for k in xs.T) for c in ids]
rs = rank(rel) + rank(dis)
order = sorted(range(len(ids)), key=lambda i: (rs[i], -dis[i]))
for k in xs.T:
    d, E, K = xs.get(k)
    tm = d['ts_ms'] / 60000.0
    w0 = int(np.flatnonzero(d['in_window'])[0])
    gaps = [tm[E[0]] - tm[w0]] + [tm[E[j]] - tm[E[j - 1] + 1] for j in range(1, len(E))]
    print('%s mean17 ceiling %.1f (median gap %.1f)' % (k, float(np.mean(gaps)), float(np.median(gaps))))
print()
print('| rank | id | clean 1min | clean 3min | wilson (lower) | mean17 1min | mean17 3min | C/P 1min | C/P 3min | ctl 1min | ctl 3min | days >ctl / =ctl / <ctl (1min) |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|')
for n, i in enumerate(order, 1):
    c = ids[i]
    a, b = o[c]['1min'], o[c]['3min']
    up = eq = dn = 0
    for x in xs.DAYS:
        cc, pp = a['per_day'][x]; qc, qn = a['per_day_ctl'][x]
        if not pp or not qn:
            continue
        p1, p2 = cc / pp, qc / qn
        up += p1 > p2; eq += p1 == p2; dn += p1 < p2
    print('| %d | %s | %d/17 | %d/17 | %.3f | %.1f | %.1f | %d/%d | %d/%d | %d/%d | %d/%d | %d / %d / %d |' % (
        n, c, a['ev_clean'], b['ev_clean'], min(a['wilson'], b['wilson']), a['mean17'], b['mean17'], a['C'], a['P'],
        b['C'], b['P'], a['ctl'][0], a['ctl'][1], b['ctl'][0], b['ctl'][1], up, eq, dn))
