"""agent03 chat round 1 ranking (method stated before it was run on the full list):
reliability = Wilson 95% lower bound of (clean episodes / 17), the lower of the two tables (an episode = the gap before
              one ws60r-to-oob; clean = >= 1 correct and 0 wrong predictions in it; 17 per table; the two tables hold
              the same events, so the lower table is used, not the sum)
distance    = cover, the lower of the two tables (sum of the earliest correct leads / sum of the 17 gaps; a missed
              event adds 0)
score       = reliability x distance. python3 chat1_rank.py"""
import json, sys, math
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
import chat1_score as S


def wilson_lb(k, n, z=1.96):
    p = k / n; den = 1 + z * z / n
    return (p + z * z / (2 * n) - z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / den


ids = [c for c in sorted(S.TRIG, key=lambda c: int(c[1:]))] + ['NEW1']
S.TRIG['NEW1'] = S.L5
rows = []
for c in ids:
    o = S.run(c)
    cl = min(o[k]['clean'] for k in o); cov = min(o[k]['cover'] for k in o)
    rel = wilson_lb(cl, 17)
    rows.append((rel * cov, c, o, rel, cov))
rows.sort(key=lambda r: -r[0])
print('| rank | id | 1min C/P | 3min C/P | events 1m / 3m | clean 1m / 3m | wrong episodes 1m / 3m | lead 1m / 3m | lead17 1m / 3m | cover 1m / 3m | order control 1m / 3m | reliability | score |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for i, (sc, c, o, rel, cov) in enumerate(rows, 1):
    a, b = o['1min'], o['3min']
    print('| %d | %s | %d/%d | %d/%d | %d / %d | %d / %d | %d / %d | %s / %s | %.0f / %.0f | %.2f / %.2f | %d/%d / %d/%d | %.3f | %.3f |' % (
        i, c, a['C'], a['P'], b['C'], b['P'], a['ev'], b['ev'], a['clean'], b['clean'], a['wrongep'], b['wrongep'],
        a['lead'], b['lead'], a['lead17'], b['lead17'], a['cover'], b['cover'], a['order'][0], a['order'][1],
        b['order'][0], b['order'][1], rel, sc))
