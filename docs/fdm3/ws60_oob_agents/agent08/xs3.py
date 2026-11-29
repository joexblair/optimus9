"""agent08 chat round 2: (1) NEW1 = C61 made causal (A01NEW2 OR C41c): base at level, per day, days held;
(2) the in-sample parts removed from the 0-wrong candidates (the 'core' rows); (3) per-event leads of the vote.
python3 -B xs3.py

Base for NEW1 (D.base_at_level): every extremum of the kinds its members read, with no condition: agent01 xback
extrema of ws3r, ws10r, ws15r, ws30r (h.allext) OR agent09 stretch extrema of ws3r, ws10r (idea68.b); a base row is
correct when the next 50-crossed ws60r-to-oob is its kind (trough -> over77, peak -> under23); split by ws60r above /
below 50 at the row, weighted by where NEW1's own predictions sit.
"""
import json
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
import data as D  # noqa: E402
import xs  # noqa: E402
from xs2 import U  # noqa: E402

T = xs.T


def base(k, brows, prows):
    d, E, K = xs.get(k)
    B = sorted(set((t, s) for t, s in brows if d['in_window'][t]))
    rows, ok = [], []
    for t, s in B:
        j = int(np.searchsorted(E, t, side='right'))
        if j < len(E):
            rows.append(t); ok.append(K[j] == s)
    pr = [t for t, s in sorted(set(prows)) if d['in_window'][t] and int(np.searchsorted(E, t, side='right')) < len(E)]
    rate, per = D.base_at_level(d, np.array(rows), np.array(ok), np.array(pr))
    return float(rate), per, int(sum(ok)), len(ok)


if __name__ == '__main__':
    new1 = U('A01NEW2', 'C41c')
    bb = U('B_A01x4', 'B_A09')
    print('## NEW1 = A01NEW2 OR C41c')
    print('| table | C/P | ev_any | lead_any | ev_clean | mean17 | base at level | base rows correct / n | above50 / below50 (correct, n) | per day | held |')
    print('|---|---|---|---|---|---|---|---|---|---|---|')
    for k in T:
        r = xs.score(k, new1[k])
        rate, per, bc, bn = base(k, bb[k], new1[k])
        held = sum(1 for x in xs.DAYS if r['per_day'][x][1] and r['per_day'][x][0] / r['per_day'][x][1] > rate)
        print('| %s | %d/%d | %d | %s | %d | %.1f | %.4f | %d/%d | %s / %s | %s | %d/7 |' % (
            k, r['C'], r['P'], r['ev_any'], r['lead_any'], r['ev_clean'], r['mean17'], rate, bc, bn, per[1], per[0],
            ' '.join('%s %d/%d' % (x, *r['per_day'][x]) for x in xs.DAYS), held))
    print()
    print('## in-sample parts removed (core): C1 seam jump -> C3 band part; C41 seam-step blocks -> C41core; C53 seam filter -> C11')
    print('| id | core = | table | C/P | ev_any | ev_clean | mean17 | wrong by event (event index: wrong calls) |')
    print('|---|---|---|---|---|---|---|---|')
    CORE = [('C54', ('C3', 'C16', 'C41core')), ('NEW1', ('A01NEW2B', 'C41core')), ('C55', ('C3', 'C41core')),
            ('C53', ('C11',)), ('C51', ('A01NEW_B',)), ('C52', ('A01NEW2B',))]
    for cid, mem in CORE:
        pr = U(*mem)
        for k in T:
            r = xs.score(k, pr[k])
            print('| %s | %s | %s | %d/%d | %d | %d | %.1f | %s |' % (cid, '+'.join(mem), k, r['C'], r['P'], r['ev_any'],
                                                                   r['ev_clean'], r['mean17'], r['wrong_by_event'] or '-'))
    print()
    d1, E1, K1 = xs.get('1min')
    V = [('C54', ('C1', 'C16', 'C41c')), ('NEW1', ('A01NEW2', 'C41c')), ('C47', ('C47',)), ('C56', ('C48c4',)),
         ('C12', ('C12',)), ('C53', ('A03NEW1x',)), ('C55', ('C1', 'C41c')), ('C52', ('A01NEW2',))]
    R = {cid: {k: xs.score(k, U(*mem)[k]) for k in T} for cid, mem in V}
    print('## per event: run lead (min) 1min / 3min, "w" = wrong calls in the gap')
    print('| # | event (1min row) | kind | ' + ' | '.join(c for c, _ in V) + ' |')
    print('|---|---|---|' + '---|' * len(V))
    for j in range(len(E1)):
        cells = []
        for c, _ in V:
            s = []
            for k in T:
                r = R[c][k]
                v = r['lead_by_event'].get(j, r['lead_by_event'].get(str(j)))
                w = r['wrong_by_event'].get(j, r['wrong_by_event'].get(str(j)))
                s.append(('%g' % v if v is not None else '0') + ('(%dw)' % w if w else ''))
            cells.append(' / '.join(s))
        print('| %d | %s | %s | %s |' % (j, d1['ts_utc'][E1[j]], K1[j], ' | '.join(cells)))
    print('| | mean17 | | ' + ' | '.join('%.1f / %.1f' % (R[c]['1min']['mean17'], R[c]['3min']['mean17']) for c, _ in V) + ' |')
