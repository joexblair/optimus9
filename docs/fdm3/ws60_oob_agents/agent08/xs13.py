"""agent08 chat round 4: slot 1 and slot 5 - which form of the turn-rule addition holds each slot.
  slot 1 (six lines): C78 = C54 + turn(ws3r ws5r ws10r)  vs  U2 = C54 + turn(ws3r ws5r ws10r ws15r ws30r)
  slot 5 (ws3r ws15r ws30r ws60r): agent10 NEW2 = C12 + turn(ws3r)  vs  C12T = C12 + turn(ws3r ws15r ws30r)
Per event earliest-correct lead, events where they differ only; totals.  python3 -B xs13.py"""
import sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import xs  # noqa: E402
from xs7 import U, earliest, T  # noqa: E402
T5 = 'TL:ws3r,ws5r,ws10r,ws15r,ws30r'
PAIRS = [('C78', ('C1', 'C16', 'C41c', 'A10i52'), 'U2', ('C1', 'C16', 'C41c', T5)),
         ('A10 NEW2', ('C12', 'TL:ws3r'), 'C12T', ('C12', 'TL:ws3r,ws15r,ws30r'))]
d1, E1, K1 = xs.get('1min')
for an, am, bn, bm in PAIRS:
    a, b = U(*am), U(*bm)
    print('| %s vs %s | table | C/P | events | wrong calls | lead17 | mean17 |' % (an, bn))
    print('|---|---|---|---|---|---|---|')
    ea, eb = {}, {}
    for nm, pr, ee in ((an, a, ea), (bn, b, eb)):
        for k in T:
            r = xs.score(k, pr[k]); ee[k] = earliest(k, pr[k])
            print('| %s | %s | %d/%d | %d/17 | %d | %.1f | %.1f |' % (nm, k, r['C'], r['P'], r['ev_any'], r['P'] - r['C'],
                                                                   sum(ee[k].values()) / 17, r['mean17']))
    print()
    print('| # | event (1min row) | kind | %s 1min / 3min | %s 1min / 3min |' % (an, bn))
    print('|---|---|---|---|---|')
    for j in range(17):
        x = [ea[k].get(j, 0) for k in T]; y = [eb[k].get(j, 0) for k in T]
        if x != y:
            print('| %d | %s | %s | %g / %g | %g / %g |' % (j, d1['ts_utc'][E1[j]], K1[j], *x, *y))
    lo = [sum(1 for j in range(17) if eb[k].get(j, 0) > ea[k].get(j, 0)) for k in T]
    sh = [sum(1 for j in range(17) if eb[k].get(j, 0) < ea[k].get(j, 0)) for k in T]
    print('\n%s longer than %s on %d / %d events, shorter on %d / %d\n' % (bn, an, lo[0], lo[1], sh[0], sh[1]))
