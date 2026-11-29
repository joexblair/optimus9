"""chat round 5 (agent02): slot 1 under the shared rule, per bootstrap draw. Same draws as score5.py section 4
(numpy default_rng(3), 20,000 draws of 17 event indices). Per draw: lead17 of C78 and C80 on each table; the shared rule
ranks by lead17 on the lower table, then lead17 on the higher table, then the lower id. Both have 17 / 17 events and 0
wrong gaps on every draw (0 wrong calls), so those two steps tie.
run: python3 -B slot1_draws.py > logs_slot1_draws.txt"""
import json
import numpy as np

R = json.load(open('scores5.json'))['R']
rng = np.random.default_rng(3)
DR = rng.integers(0, 17, size=(20000, 17))
L = {c: {k: np.array([R[c][k]['lead_by_event'][str(j)] or 0 for j in range(17)], float) for k in ('1min', '3min')}
     for c in ('C78', 'C80')}
m = {c: {k: L[c][k][DR].mean(axis=1) for k in L[c]} for c in L}
lo = {c: np.minimum(m[c]['1min'], m[c]['3min']) for c in m}
hi = {c: np.maximum(m[c]['1min'], m[c]['3min']) for c in m}
e = 1e-9
c80 = (lo['C80'] > lo['C78'] + e) | ((np.abs(lo['C80'] - lo['C78']) <= e) & (hi['C80'] > hi['C78'] + e))
c78s = (lo['C78'] > lo['C80'] + e) | ((np.abs(lo['C80'] - lo['C78']) <= e) & (hi['C78'] > hi['C80'] + e))
tie = ~c80 & ~c78s
print('| slot 1 under the shared rule, 20,000 draws | share |')
print('|---|---|')
print('| C80 first by lead17 | %.3f |' % c80.mean())
print('| C78 first by lead17 | %.3f |' % c78s.mean())
print('| tie on both tables (lower id C78 first) | %.3f |' % tie.mean())
print('| full week: lead17 lower table C78 / C80 | %.1f / %.1f |' % (min(R['C78'][k]['lead17'] for k in R['C78']), min(R['C80'][k]['lead17'] for k in R['C80'])))
