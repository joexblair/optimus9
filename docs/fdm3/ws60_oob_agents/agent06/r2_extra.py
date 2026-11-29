"""Chat round 2 checks (agent06), all from r2_score.load() and the round-1 scorer:
 1. same-rule pairs: are the (row, kind) sets identical? (C51 / C63, C52 / C64, C56 / C59, C57 / C54, C41 / C41c ...)
 2. base at ws60r level for NEW1 = N61c (C52 + C41c) and NEW2 = N62c (C32 + C41c): the union of the members' own base
    rows (C52: agent01 h.allext xback on ws3r ws10r ws15r ws30r, as agent01 r1/base_new.py B4; C41c: agent09 idea68.b
    as captured by agent04; C32: agent07's base as captured by agent04), the same kind, D.base_at_level
 3. per day C/P for NEW1, NEW2 and the vote
 4. per-event earliest-correct lead and stable lead for the vote, 1min / 3min
 5. gap 2 (2026-09-28 16:26:00 over77 -> 2026-09-29 08:00:00 over77): every call of the six-line and C1-set candidates
Run: python3 -B r2_extra.py > r2_extra.txt
"""
import io
import json
import sys

import numpy as np

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
sys.path.insert(0, ROOT + '/agent06')
import r2_score as R  # noqa: E402
import r1_score as S  # noqa: E402

sys.path.insert(1, ROOT + '/agent01')
o = sys.stdout; sys.stdout = io.StringIO()
import h  # noqa: E402  agent01
import h2  # noqa: E402  agent01
import data as D  # noqa: E402
sys.stdout = o

T = R.T
P = R.load()
VOTE = ['C54', 'N61c', 'C47', 'C56', 'C12']


def q(f, *a):
    o = sys.stdout; sys.stdout = io.StringIO()
    try:
        return f(*a)
    finally:
        sys.stdout = o


print('## 1. same-rule pairs (row, kind) sets')
print('| pair | 1min | 3min |')
print('|---|---|---|')
for a, b in (('C51', 'C63'), ('C52', 'C64'), ('C56', 'C59'), ('C54', 'C57'), ('C41', 'C41w'), ('C41', 'C41c'),
             ('C58', 'C62'), ('C54', 'N60c'), ('C61', 'N61c'), ('C62', 'N62c')):
    cells = []
    for k in T:
        A, B = set(map(tuple, P[a][k])), set(map(tuple, P[b][k]))
        cells.append('identical (%d)' % len(A) if A == B else 'only %s %d, only %s %d' % (a, len(A - B), b, len(B - A)))
    print('| %s / %s | %s | %s |' % (a, b, cells[0], cells[1]))
for a, b in (('C41', 'C41c'),):
    for k in T:
        A, B = set(map(tuple, P[a][k])), set(map(tuple, P[b][k]))
        print('   %s %s rows only in the whole-window C41: %s' % (k, a, sorted(A - B)))

print()
print('## 2. base at ws60r level (union of the members\' base rows, same kind)')
a4 = {c: json.load(open(ROOT + '/agent04/chat1/preds/%s.json' % c)) for c in ('C41c', 'C32')}
print('| id | table | base rows scored | base C/P | above 50 | below 50 | base at level | candidate C/P |')
print('|---|---|---|---|---|---|---|---|')
BASE = {}
for k in T:
    d1 = q(h2.load, k)
    b52 = sorted({(str(d1['ts_utc'][t]), 'over77' if kk == 'trough' else 'under23') if kk in ('trough', 'peak')
                  else (str(d1['ts_utc'][t]), kk)
                  for L in ('ws3r', 'ws10r', 'ws15r', 'ws30r') for t, kk in q(h.allext, d1, L)})
    b41 = {(p[0], p[1]) for p in a4['C41c']['b' + k]}
    b32 = {(p[0], p[1]) for p in a4['C32']['b' + k]}
    BASE[('N61c', k)] = sorted(set(b52) | b41)
    BASE[('N62c', k)] = sorted(b32 | b41)
for cid in ('N61c', 'N62c'):
    for k in T:
        t = S.table(k)
        d, ei, ek = t['d'], t['ei'], t['ek']
        br, bo = [], []
        for s, kind in BASE[(cid, k)]:
            r = t['row'].get(s)
            if r is None or not d['in_window'][r]:
                continue
            j = int(np.searchsorted(ei, r, side='right'))
            if j < len(ei):
                br.append(r); bo.append(ek[j] == kind)
        sc = S.score(k, P[cid][k])
        ir = [r for r, _, _, _ in sc['_rows']]
        lv, per = D.base_at_level(d, br, bo, ir)
        print('| %s | %s | %d | %d/%d | %d/%d | %d/%d | %.3f | %d/%d |' % (
            cid, k, len(br), sum(bo), len(bo), per[1][0], per[1][1], per[0][0], per[0][1], lv, sc['C'], sc['P']))

print()
print('## 3. per day C/P')
print('| id | table | ' + ' | '.join(S.DAYS) + ' |')
print('|---|---|' + '---|' * len(S.DAYS))
for cid in VOTE + ['N62c', 'C53', 'C55']:
    for k in T:
        s = S.score(k, P[cid][k])
        print('| %s | %s | %s |' % (cid, k, ' | '.join('%d/%d' % tuple(s['per_day'][x]) for x in S.DAYS)))

print()
print('## 4. per event: earliest-correct lead / stable lead (min), 1min ; 3min ("w" = gap holds a wrong call)')
cols = VOTE + ['C53', 'C55', 'C51', 'N62c']
print('| event | gap 1min | ' + ' | '.join(cols) + ' |')
print('|---|---|' + '---|' * len(cols))
sc = {(c, k): S.score(k, P[c][k]) for c in cols for k in T}
t1 = S.table('1min')
for j in range(17):
    cells = []
    for c in cols:
        x = []
        for k in T:
            s = sc[(c, k)]
            L = [ok for r, kind, jj, ok in s['_rows'] if jj == j]
            w = 'w' if L and not all(L) else ''
            x.append('%s/%s%s' % (s['_lead1'].get(j, '-'), s['_stab'].get(j, '-'), w))
        cells.append(' ; '.join(x))
    print('| %s %s | %d | %s |' % (t1['d']['ts_utc'][t1['ei'][j]], t1['ek'][j], t1['ceil'][j], ' | '.join(cells)))
print('| m17 (stable) | 582.8 | ' + ' | '.join('%.1f ; %.1f' % (sc[(c, '1min')]['m17'], sc[(c, '3min')]['m17']) for c in cols) + ' |')

print()
print('## 5. gap 2 calls (1min): row, kind, ws60r, which members call it')
t = S.table('1min'); d = t['d']
MEM = {'C54': ('C1', 'C16', 'C41c'), 'N61c': ('C52', 'C41c'), 'C53': ('C53',), 'C51': ('C51',)}
j2 = 2
rows = {}
for cid, mem in MEM.items():
    for m in mem:
        for s, kind in P[m]['1min']:
            r = t['row'][s]
            if d['in_window'][r] and int(np.searchsorted(t['ei'], r, side='right')) == j2:
                rows.setdefault((r, kind), set()).add('%s:%s' % (cid, m))
print('| ts_utc | call | ws60r | lead to 2026-09-29 08:00:00 | in |')
print('|---|---|---|---|---|')
for (r, kind), who in sorted(rows.items()):
    print('| %s | %s | %.1f | %d | %s |' % (d['ts_utc'][r], kind, d['ws60r'][r], t['ei'][j2] - r, ', '.join(sorted(who))))
