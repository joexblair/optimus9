"""round 6 (agent10): control rows + fresh re-score of the ids I vote for. Read only.

python3 -B r6/r6_check.py      -> r6/check_r6.md

1. Cache control: agent10's npz table cache (h10.load) against a live data.py D.load: row count, ts_utc, and the six
   lines, value for value. The events are D.events on the live load.
2. Fresh rebuild (r6/run6.sh, this round) against the round-5 snapshot xc/r5snap/: (row, kind) pairs different.
3. One scorer (xc_score.score_one) on both tables: C/P, events, median lead, lead17, gaps with a wrong, days held,
   common base, per day C/P.
"""
import json
import sys

import numpy as np

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
MY = ROOT + '/agent10'
sys.path.insert(0, MY)
sys.path.insert(0, ROOT)
import data as D  # noqa: E402
import h10 as H  # noqa: E402
import xc_score as S  # noqa: E402

XC = MY + '/xc'
SNAP = XC + '/r5snap'
DUMPS = ['C1', 'C12', 'C16', 'C47', 'A01NEW2', 'C41c', 'C48c4', 'C48c8', 'T52', 'T4', 'T5', 'T3', 'T3_15_30',
         'C54', 'U61c', 'C78', 'C79', 'U2', 'C56T', 'C12T3', 'C12T', 'C47T']
IDS = [('C78', 'C78'), ('C79', 'C79'), ('C47', 'C47'), ('C81', 'C56T'), ('C82', 'C12T'),
       ('C80', 'U2'), ('C89', 'C12T3'), ('C56', 'C48c4'), ('C12', 'C12')]
L6 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r')
out = []


def P(s=''):
    out.append(s)
    print(s)


P('# round 6 check (agent10)')
P()
P('## 1. cache control: h10 npz cache vs live data.py')
P()
P('| table | rows cache / live | ts_utc equal | max abs diff, six lines | events live (over77 + under23) | first / last event |')
P('|---|---|---|---|---|---|')
for k in ('1min', '3min'):
    live = D.load(k)
    c = H.load(k)
    n_eq = len(live['ts_utc']) == len(c['ts_utc'])
    ts_eq = n_eq and all(a == b for a, b in zip(live['ts_utc'], c['ts_utc']))
    mx = max(float(np.nanmax(np.abs(np.asarray(live[l], float) - np.asarray(c[l], float)))) for l in L6) if n_eq else -1
    ev = D.events(live)
    no = sum(e['kind'] == 'over77' for e in ev)
    P('| %s | %d / %d | %s | %.6f | %d (%d + %d) | %s / %s |' % (k, len(c['ts_utc']), len(live['ts_utc']), ts_eq, mx,
      len(ev), no, len(ev) - no, live['ts_utc'][ev[0]['i']], live['ts_utc'][ev[-1]['i']]))
P()
P('## 2. fresh rebuild vs round-5 snapshot ((row, kind) pairs, all rows)')
P()
P('| dump | 1min fresh / r5 / different | 3min fresh / r5 / different |')
P('|---|---|---|')
for nm in DUMPS:
    a = json.load(open('%s/%s.json' % (XC, nm)))
    b = json.load(open('%s/%s.json' % (SNAP, nm)))
    cells = []
    for k in ('1min', '3min'):
        sa = set(zip(a[k]['rows'], a[k]['kinds']))
        sb = set(zip(b[k]['rows'], b[k]['kinds']))
        cells.append('%d / %d / %d' % (len(sa), len(sb), len(sa ^ sb)))
    P('| %s | %s | %s |' % (nm, cells[0], cells[1]))
P()
P('## 3. one scorer, both tables')
P()
P('| id | my build | table | C/P | events | median lead | lead17 mean | gaps with a wrong (event #) | days held | common base | per day C/P 09-28 .. 10-04 |')
P('|---|---|---|---|---|---|---|---|---|---|---|')
R = {}
for cid, nm in IDS:
    z = json.load(open('%s/%s.json' % (XC, nm)))
    R[cid] = {}
    for k in ('1min', '3min'):
        d = H.load(k)
        r = S.score_one(d, z[k]['rows'], z[k]['kinds'], None)
        R[cid][k] = r
        pd = ' '.join('%d/%d' % tuple(r['per_day'][dd]) if isinstance(r['per_day'][dd], (list, tuple))
                      else str(r['per_day'][dd]) for dd in H.DAYS)
        P('| %s | %s | %s | %d/%d | %d / 17 | %s | %.1f | %d %s | %s / 7 | %.3f | %s |' % (
            cid, nm, k, r['C'], r['P'], r['evp'], r['med_lead'], r['lead17_mean'], len(r['wrong_events']),
            r['wrong_events'], r['held'], r['base_common'], pd))
json.dump({c: {k: {kk: v for kk, v in R[c][k].items() if kk != 'per_day'} for k in R[c]} for c in R},
          open(MY + '/r6/score_r6.json', 'w'))
P()
P('## 4. per-event earliest-correct lead (min), slot-1 pair, where they differ')
P()
P('| # | event ts_utc (1min) | C78 1m / 3m | C80 1m / 3m |')
P('|---|---|---|---|')
d1 = H.load('1min')
for e in range(17):
    a1, a3 = R['C78']['1min']['early'][e], R['C78']['3min']['early'][e]
    b1, b3 = R['C80']['1min']['early'][e], R['C80']['3min']['early'][e]
    if (a1, a3) != (b1, b3):
        P('| %d | %s | %g / %g | %g / %g |' % (e, d1['ts_utc'][d1['ev_i'][e]], a1, a3, b1, b3))
open(MY + '/r6/check_r6.md', 'w').write('\n'.join(out) + '\n')
