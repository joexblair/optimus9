"""round 2 checks, from agent10/xc/score.json (written by xc_score.py) and the xc dumps.

python3 -B r2_check.py > xc/r2_check.md

1. per event: earliest correct lead (min) for the slot candidates, 1min / 3min, with the gap from the previous event.
2. subset checks: is C1 inside A01NEW2 (C52), and is C55 inside U61c, as (row, kind) sets?
3. agent04's gate: m17 of the event-order control at the candidate's own rows (same rows, kind = the opposite of the
   last ws60r-to-oob at or before the row), against the candidate's own m17 (stable lead, mean over 17, missed = 0).
"""
import json
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent10')
import h10 as H  # noqa: E402
import xc_score as XS  # noqa: E402

XC = H.HERE + '/xc'
S = json.load(open(XC + '/score.json'))
SLOT = ['C54', 'U61c', 'C55', 'C53', 'A01NEW1', 'C47', 'C48c8', 'C12']


def rk(cid, k):
    z = json.load(open('%s/%s.json' % (XC, cid)))[k]
    return set(zip(z['rows'], z['kinds']))


print('## 1. earliest correct lead per event (min), 1min / 3min\n')
d1 = H.load('1min')
evts = [d1['ts_utc'][i] for i in d1['ev_i']]
print('| event (1min row) | kind | gap | ' + ' | '.join(SLOT) + ' |')
print('|---|---|---|' + '---|' * len(SLOT))
for e in range(17):
    kd = 'over77' if d1['ev_k'][e] == H.OVER else 'under23'
    g = '%d / %d' % (S['C54']['1min']['gap'][e], S['C54']['3min']['gap'][e])
    cells = []
    for c in SLOT:
        a, b = S[c]['1min'], S[c]['3min']
        w = ('w' if e in a['wrong_events'] else '') + ('/w' if e in b['wrong_events'] else '')
        cells.append('%d / %d%s' % (a['early'][e], b['early'][e], (' (%s)' % w) if w else ''))
    print('| %s | %s | %s | %s |' % (evts[e], kd, g, ' | '.join(cells)))
print('| mean over 17 | | %.1f / %.1f | %s |' % (np.mean(S['C54']['1min']['gap']), np.mean(S['C54']['3min']['gap']),
                                              ' | '.join('%.1f / %.1f' % (S[c]['1min']['lead17_mean'], S[c]['3min']['lead17_mean']) for c in SLOT)))

print('\n## 2. subsets\n')
print('| check | 1min | 3min |')
print('|---|---|---|')
for a, b in (('C1', 'A01NEW2'), ('C55', 'U61c'), ('C54', 'U60c'), ('U60c', 'C54')):
    print('| %s inside %s | %s | %s |' % (a, b, *[str(rk(a, k) <= rk(b, k)) + ' (%d not in)' % len(rk(a, k) - rk(b, k)) for k in ('1min', '3min')]))
for e_ok in ('1min', '3min'):
    pass

print('\n## 3. event-order control at the candidate\'s own rows (agent04 gate)\n')
print('| id | 1min m17: candidate / control | 3min m17: candidate / control |')
print('|---|---|---|')
for c in SLOT + ['C11', 'C61', 'U62c']:
    cells = []
    for k in ('1min', '3min'):
        d = H.load(k)
        z = json.load(open('%s/%s.json' % (XC, c)))[k]
        rows = np.array(z['rows'], int)
        last = d['last_ev'][rows]
        m = (last != 0) & d['in_window'][rows]
        ctl_rows = rows[m]; ctl_k = ['over77' if x == H.UNDER else 'under23' for x in last[m]]
        o = XS.score_one(d, ctl_rows.tolist(), ctl_k)
        cells.append('%.1f / %.1f' % (S[c][k]['stable17_mean'], o['stable17_mean']))
    print('| %s | %s | %s |' % (c, *cells))
