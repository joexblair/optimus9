"""agent08 chat round 5: slot 1 at every dp of the turn part. C78-form = C1 + C16 + C41c + turn(ws3r ws5r ws10r, dp);
C80-form = C1 + C16 + C41c + turn(all five lines, dp). Per event earliest-correct lead, both tables.
yes_if (set before the run): C80-form is never shorter than C78-form on any event, and adds no wrong call, at every dp.
python3 -B xs18.py"""
import sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import xs  # noqa: E402
from xs7 import U, earliest, T  # noqa: E402
F = lambda *m: U(*m, folder='capt5')  # noqa: E731
print('| dp | table | C78-form C/P | C80-form C/P | events C80 > / = / < C78 | lead17 C78 / C80 | wrong calls C78 / C80 |')
print('|---|---|---|---|---|---|---|')
ok = True
for dp in ('5', '7.5', '10', '12.5', '15', '20'):
    a = F('C1', 'C16', 'C41c', 'TL:ws3r,ws5r,ws10r:' + dp); b = F('C1', 'C16', 'C41c', 'TL:ws3r,ws5r,ws10r,ws15r,ws30r:' + dp)
    for k in T:
        ra, rb = xs.score(k, a[k]), xs.score(k, b[k]); ea, eb = earliest(k, a[k]), earliest(k, b[k])
        x = [eb.get(j, 0) - ea.get(j, 0) for j in range(17)]
        g, e, l = sum(v > 0 for v in x), sum(v == 0 for v in x), sum(v < 0 for v in x)
        ok &= (l == 0 and rb['P'] - rb['C'] <= ra['P'] - ra['C'])
        print('| %s | %s | %d/%d | %d/%d | %d / %d / %d | %.1f / %.1f | %d / %d |' % (dp, k, ra['C'], ra['P'], rb['C'], rb['P'],
              g, e, l, sum(ea.values()) / 17, sum(eb.values()) / 17, ra['P'] - ra['C'], rb['P'] - rb['C']))
print('\nyes_if:', 'yes' if ok else 'no')
