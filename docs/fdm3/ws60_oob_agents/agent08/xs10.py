"""agent08 chat round 4, test T10: does the turn-rule fence part change who holds each slot when it is allowed on
EVERY id, not only on the ones it was tried on?
Pool: every causal id with a capture (C1-C50 without C41 / C48, C51-C56, C59 = C56, C63-C79 as their members), plus,
for each id whose lines include ws60r, the same id OR the turn-rule fence part (agent10 h10.extrema rule='turn', dp 10;
trough known while ws60r < 23 -> over77, peak known while ws60r > 77 -> under23) on the id's own lines other than
ws60r ('id+t'). One id per line set.
Rules (both set in earlier rounds, not changed here):
  R-common: events (lower table) -> gaps with a wrong (1min + 3min) -> lead17 (earliest-correct, lower table)
  R-08    : rank(clean gaps, lower) + rank(mean17 run lead, lower); tie -> mean17, then precision
python3 -B xs10.py
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import xs  # noqa: E402
from xs7 import earliest, fn, T  # noqa: E402
from vote2 import LINES, rank  # noqa: E402

ME = xs.ME


def load(cid):
    for folder in ('capt4', 'capt3', 'capt'):
        p = ME + '%s/%s.json' % (folder, fn(cid))
        if os.path.exists(p):
            z = json.load(open(p))
            return {k: set((int(q[0]), q[1]) for q in z[k]['preds']) for k in T}
    raise FileNotFoundError(cid)


def U(*m):
    G = [load(c) for c in m]
    return {k: sorted(set().union(*[g[k] for g in G])) for k in T}


S6 = 'ws3r ws5r ws10r ws15r ws30r ws60r'
S1 = 'ws3r ws10r ws15r ws30r ws60r'
MEM = {c: (c,) for c in LINES if c.startswith('C') and c[1:].isdigit() and int(c[1:]) <= 50 and c not in ('C41', 'C48')}
MEM.update({'C41c': ('C41c',), 'C51': ('A01NEW1',), 'C52': ('A01NEW2',), 'C53': ('A03NEW1x',),
            'C54': ('C1', 'C16', 'C41c'), 'C55': ('C1', 'C41c'), 'C56': ('C48c4',),
            'C65': ('A01NEW2', 'C41c'), 'C71': ('C32', 'C41c'), 'C60c': ('A01NEW1', 'C41c'),
            'C78': ('C1', 'C16', 'C41c', 'A10i52'), 'C79': ('A01NEW2', 'C41c', 'T4')})
LN = dict(LINES)
LN.update({'C41c': 'ws3r ws10r ws15r ws30r', 'C65': S1, 'C71': 'ws3r ws10r ws15r ws30r', 'C60c': S6, 'C78': S6, 'C79': S1})
pool = {}
for c, m in MEM.items():
    pool[c] = (m, LN[c])
    ls = LN[c].split()
    if 'ws60r' in ls and c not in ('C78', 'C79'):
        tl = 'TL:' + ','.join(x for x in ls if x != 'ws60r')
        if tl == 'TL:ws3r,ws5r,ws10r':
            tl = 'A10i52'
        if tl == 'TL:ws3r,ws10r,ws15r,ws30r':
            tl = 'T4'
        pool[c + '+t'] = (m + (tl,), LN[c])
S = {}
for c, (m, ls) in pool.items():
    pr = U(*m)
    S[c] = {}
    for k in T:
        r = xs.score(k, pr[k]); el = earliest(k, pr[k])
        r['lead17'] = sum(el.values()) / 17.0
        S[c][k] = r
ids = list(S)


def lo(c, f):
    return min(f(S[c][k]) for k in T)


def best_per_set(order):
    seen, out = set(), []
    for c in order:
        if pool[c][1] in seen:
            continue
        seen.add(pool[c][1]); out.append(c)
    return out


oc = sorted(ids, key=lambda c: (-lo(c, lambda r: r['ev_any']), sum(len(S[c][k]['wrong_by_event']) for k in T),
                                -lo(c, lambda r: r['lead17'])))
rel = [lo(c, lambda r: r['ev_clean']) for c in ids]
dis = [lo(c, lambda r: r['mean17']) for c in ids]
prc = [lo(c, lambda r: r['C'] / r['P'] if r['P'] else 0) for c in ids]
rs = rank(rel) + rank(dis)
o8 = [ids[i] for i in sorted(range(len(ids)), key=lambda i: (rs[i], -dis[i], -prc[i]))]
for name, order in (('R-common', oc), ('R-08', o8)):
    print('## %s: the top 8 line sets' % name)
    print('| rank | id | lines | 1min C/P | 3min C/P | events 1m / 3m | gaps with a wrong 1m + 3m | clean gaps 1m / 3m | lead17 1m / 3m | mean17 1m / 3m |')
    print('|---|---|---|---|---|---|---|---|---|---|')
    for i, c in enumerate(best_per_set(order)[:8]):
        a, b = S[c]['1min'], S[c]['3min']
        print('| %d | %s | %s | %d/%d | %d/%d | %d / %d | %d + %d | %d / %d | %.1f / %.1f | %.1f / %.1f |' % (
            i + 1, c, pool[c][1], a['C'], a['P'], b['C'], b['P'], a['ev_any'], b['ev_any'], len(a['wrong_by_event']),
            len(b['wrong_by_event']), a['ev_clean'], b['ev_clean'], a['lead17'], b['lead17'], a['mean17'], b['mean17']))
    print()
json.dump({c: {k: {x: S[c][k][x] for x in ('C', 'P', 'ev_any', 'ev_clean', 'lead17', 'mean17', 'wrong_by_event')} for k in T} for c in S},
          open(ME + 'capt4/xs10.json', 'w'), indent=0, default=float)
