"""agent03 chat round 4, test B (same bar as round 3): is the vote ORDER settled by the 17 events, or is it inside the noise?
The unit is the event gap (17 per table), not the call. Two reads per candidate, from chat3/scored.json:
  clean gaps  = events whose gap holds a correct call and no wrong call; Wilson 95% lower bound of clean / 17
  run lead    = per event, the lead from the first row of the unbroken run of correct calls that ends at the event
                (0 when the last call is wrong or there is none); run17 = its mean over the 17 events
Paired bootstrap over the 17 events (resample the event indices with replacement, 20,000 draws, seed 3, the same draws
for every pair): share of draws where A's run17 > B's, share where equal, share where A < B.
BAR, set before the run: an adjacent pair in the vote order is SETTLED when A > B in >= 95% of draws on both tables;
it is OPEN otherwise. A pair is EQUAL-OR-ABOVE when A >= B on every one of the 17 events (then no draw can put B
ahead).
python3 -B chat3_boot.py  -> prints the tables, writes chat3/boot.json"""
import json, math
import numpy as np

DIR = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03/chat4'
R = json.load(open(DIR + '/scored.json'))
ORDER = ['C78', 'C79', 'U2', 'C54', 'C65', 'C47', 'U56', 'C56', 'U12b', 'U13b', 'U12', 'C12', 'C13']
PAIRS = [('C78', 'C54'), ('C79', 'C65'), ('U2', 'C78'), ('C78', 'C79'), ('C79', 'C47'), ('C47', 'U56'),
         ('U56', 'C56'), ('U56', 'U12b'), ('U12b', 'C12'), ('U12b', 'U12'), ('U12b', 'U13b'), ('U13b', 'C13'),
         ('C47', 'C56'), ('U56', 'C12')]


def wilson_lb(k, n, z=1.959964):
    p = k / n
    den = 1 + z * z / n
    c = p + z * z / (2 * n)
    r = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (c - r) / den


rng = np.random.default_rng(3)
DRAWS = rng.integers(0, 17, size=(20000, 17))
out = {'cand': {}, 'pairs': {}}
print('| id | 1min clean gaps | Wilson LB | 3min clean gaps | Wilson LB | run17 1min / 3min |')
print('|---|---|---|---|---|---|')
for c in ORDER:
    a, b = R[c]['1min'], R[c]['3min']
    out['cand'][c] = {k: dict(clean=R[c][k]['clean'], lb=wilson_lb(R[c][k]['clean'], 17), run17=R[c][k]['run17'])
                      for k in ('1min', '3min')}
    print('| %s | %d/17 | %.3f | %d/17 | %.3f | %.1f / %.1f |' % (
        c, a['clean'], wilson_lb(a['clean'], 17), b['clean'], wilson_lb(b['clean'], 17), a['run17'], b['run17']))
print()
print('| A vs B | table | events A > B / A = B / A < B | A > B in draws | A = B | A < B | verdict |')
print('|---|---|---|---|---|---|---|')
for A, B in PAIRS:
    vs = []
    for k in ('1min', '3min'):
        x = np.array(R[A][k]['runlead']); y = np.array(R[B][k]['runlead'])
        dif = x - y
        m = dif[DRAWS].mean(axis=1)
        gt, eq, lt = float((m > 1e-9).mean()), float((np.abs(m) <= 1e-9).mean()), float((m < -1e-9).mean())
        ev = (int((dif > 1e-9).sum()), int((np.abs(dif) <= 1e-9).sum()), int((dif < -1e-9).sum()))
        vs.append((k, ev, gt, eq, lt))
    settled = all(v[2] >= 0.95 for v in vs)
    above = all(v[1][2] == 0 for v in vs)
    verdict = 'SETTLED' if settled else 'OPEN'
    if above:
        verdict += ', equal-or-above on all 17'
    for k, ev, gt, eq, lt in vs:
        print('| %s vs %s | %s | %d / %d / %d | %.3f | %.3f | %.3f | %s |' % (A, B, k, ev[0], ev[1], ev[2], gt, eq, lt,
                                                                          verdict))
    out['pairs']['%s>%s' % (A, B)] = {'verdict': verdict, 'tables': vs}
json.dump(out, open(DIR + '/boot.json', 'w'), indent=1)
