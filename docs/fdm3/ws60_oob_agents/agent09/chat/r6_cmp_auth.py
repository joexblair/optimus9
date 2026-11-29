"""round 6 (copy of r5_cmp_auth.py on r6_full/): compare my fresh builds (r6_full/, author code) with the authors' own round-4 row dumps, as (ts_utc, kind)
pairs on in-window rows. Read only."""
import json, sys
sys.dont_write_bytecode = True
import numpy as np
R = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
Z = {k: np.load(R + '/agent09/cache_%s.npz' % k) for k in ('1min', '3min')}
TS = {k: Z[k]['ts_utc'].astype(str) for k in Z}
MS = {k: {int(m): s for m, s in zip(Z[k]['ts_ms'], TS[k])} for k in Z}
W0 = '2026-09-28 00:00:00'


def norm(q):
    if isinstance(q, str):
        return {'over77': 'over77', 'under23': 'under23', 'trough': 'over77', 'peak': 'under23'}[q]
    return 'over77' if int(q) == 1 else 'under23'


def mine(ids, k):
    s = set()
    for c in ids.split('|'):
        s |= set((ts, q) for t, q, ts in json.load(open(R + '/agent09/chat/r6_full/%s_%s_full.json' % (c, k)))['P'])
    return set(x for x in s if x[0] >= W0)


def lst(v, k):
    out = set()
    for a, q in v:
        ts = MS[k][int(a)] if not isinstance(a, str) else a
        out.add((ts, norm(q)))
    return out


def a10(f, k):
    j = json.load(open(f))[k]
    assert int(j['ts0']) == int(Z[k]['ts_ms'][0]), (j['ts0'], TS[k][0])
    return set((TS[k][int(i)], norm(q)) for i, q in zip(j['rows'], j['kinds']))


def a05(name, k):
    v = json.load(open(R + '/agent05/r4_new.json'))[name][k]
    return lst([(x[0], x[1]) for x in v], k)


def files(paths, k):
    s = set()
    for p in paths:
        s |= lst(json.load(open(p))[k], k)
    return s


A2 = R + '/agent02/chat4/preds/'; A3 = R + '/agent03/chat4/'; A1 = R + '/agent01/r4/preds/'
CHECK = [
    ('C80 = C1|C16|C41c|T5', 'C1|C16|C41c|T5', [
        ('agent10 xc/U2.json', lambda k: a10(R + '/agent10/xc/U2.json', k)),
        ('agent02 C1+C16+C41c+T5', lambda k: files([A2 + 'C1.json', A2 + 'C16.json', A2 + 'C41c.json', A2 + 'T5.json'], k)),
        ('agent01 C1(mine)+C16+C41c+MYTL5', lambda k: mine('C1', k) | files([A1 + 'C16.json', A1 + 'C41c.json', A1 + 'MYTL:ws3r,ws5r,ws10r,ws15r,ws30r.json'], k))]),
    ('C79 = C65|T4', 'C65|T4', [('agent05 r4_new C79', lambda k: a05('C79', k)), ('agent10 xc/C79.json', lambda k: a10(R + '/agent10/xc/C79.json', k))]),
    ('C78 = C1|C16|C41c|T52', 'C1|C16|C41c|T52', [('agent05 r4_new C78', lambda k: a05('C78', k)), ('agent10 xc/C78.json', lambda k: a10(R + '/agent10/xc/C78.json', k))]),
    ('C47', 'C47', [('agent02 C47', lambda k: files([A2 + 'C47.json'], k)), ('agent03 auth_C47', lambda k: files([A3 + 'auth_C47.json'], k))]),
    ('C81 = C48c|T3', 'C48c|T3', [
        ('agent10 xc/C56T.json', lambda k: a10(R + '/agent10/xc/C56T.json', k)),
        ('agent05 r4_new NEW1', lambda k: a05('NEW1', k)),
        ('agent02 C56+T3', lambda k: files([A2 + 'C56.json', A2 + 'T3.json'], k)),
        ('agent03 auth_C56+auth_T3', lambda k: files([A3 + 'auth_C56.json', A3 + 'auth_T3.json'], k))]),
    ('C82 = C12|T3q', 'C12|T3q', [
        ('agent02 C12+T3_15_30', lambda k: files([A2 + 'C12.json', A2 + 'T3_15_30.json'], k)),
        ('agent03 auth_C12+auth_T3q', lambda k: files([A3 + 'auth_C12.json', A3 + 'auth_T3q.json'], k)),
        ('agent01 C12+MYTL3', lambda k: files([A1 + 'C12.json', A1 + 'MYTL:ws3r,ws15r,ws30r.json'], k))]),
    ('C89 = C12|T3', 'C12|T3', [
        ('agent10 xc/C12T3.json', lambda k: a10(R + '/agent10/xc/C12T3.json', k)),
        ('agent05 r4_new NEW2', lambda k: a05('NEW2', k))]),
]
print('| id | other build | 1min pairs mine / other / differ | 3min pairs mine / other / differ |')
print('|---|---|---|---|')
for name, ids, others in CHECK:
    for oname, fn in others:
        cells = []
        for k in ('1min', '3min'):
            a = mine(ids, k)
            try:
                b = set(x for x in fn(k) if x[0] >= W0)
                cells.append('%d / %d / %d' % (len(a), len(b), len(a ^ b)))
            except Exception as e:
                cells.append('error %s' % str(e)[:60])
        print('| %s | %s | %s | %s |' % (name.replace('|', ' OR '), oname, cells[0], cells[1]))
