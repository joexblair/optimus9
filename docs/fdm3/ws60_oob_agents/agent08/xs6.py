"""agent08 chat round 3: slot 5 is C12 by a tie-break with C13. Per event, the earliest-correct lead (most agents'
lead17) and the unbroken-run lead (mean17) of C12 (fresh capt3) and C13 (round-1 capture, same builder file as C12,
agent03 ideas4). python3 -B xs6.py"""
import sys
import numpy as np
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import xs, xs5  # noqa: E401,E402
R = {'C12': xs5.P('C12'), 'C13': xs5.P('C13', 'capt')}
print('| # | event | table | C12 earliest / run | C13 earliest / run |')
print('|---|---|---|---|---|')
tot = {}
for k in xs.T:
    d, E, K = xs.get(k)
    tm = d['ts_ms'] / 60000.0
    for c, pr in R.items():
        P = [(t, s) for t, s in pr[k] if d['in_window'][t]]
        e = {}
        for t, s in P:
            j = int(np.searchsorted(E, t, side='right'))
            if j < len(E) and K[j] == s and j not in e:
                e[j] = tm[E[j]] - tm[t]
        tot[(c, k)] = (e, xs.score(k, pr[k]))
    for j in range(len(E)):
        a = [tot[(c, k)] for c in R]
        if any(x[0].get(j) != a[0][0].get(j) or x[1]['lead_by_event'].get(j) != a[0][1]['lead_by_event'].get(j) for x in a):
            print('| %d | %s | %s | %s |' % (j, d['ts_utc'][E[j]], k, ' | '.join('%s / %s' % (x[0].get(j, 0), x[1]['lead_by_event'].get(j, 0)) for x in a)))
for k in xs.T:
    print(k, {c: ('earliest lead17 %.1f' % (sum(tot[(c, k)][0].values()) / 17), 'run17 %.1f' % tot[(c, k)][1]['mean17'],
                  '%d/%d' % (tot[(c, k)][1]['C'], tot[(c, k)][1]['P'])) for c in R})
