"""Chat round 5 (agent04): score the fresh captures (chat5/preds) with ONE scorer (chat1/score.py: a call lasts until the
next 50-crossed ws60r-to-oob; (row, kind) once; in-window rows with a next event only).
1. every id I may vote for against its author's reported numbers (C78 C79 C80 C81 C82 C89 C47 C56 C12, refs C54 C65);
2. the fresh members against my round-4 captures (chat4/preds), row by row;
3. agent10's turn build (T*) against agent01's own build (A01T*, C80-C82's author), row by row, and the unions built
   from each;
4. my unions against the other authors' stored dumps of the same ids (agent01, agent02, agent05, agent10), row by row;
5. per-event earliest-correct lead for the three slot pairs (C78 / C80, C56 / C81, C12 / C89 / C82);
6. per day C/P.
Columns: gw = gaps with a wrong call; m17e = mean earliest-correct lead over 17 events (miss = 0) = lead17;
unarmed = calls made while the called kind is not armed.
Run: python3 -B score5.py -> prints the tables, writes chat5/score5.json"""
import json
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'chat1'))
sys.path.insert(0, os.path.join(HERE, '..', 'chat3'))
import score as S  # noqa: E402
import score3 as S3  # noqa: E402

P5 = os.path.join(HERE, 'preds')
P4 = os.path.join(HERE, '..', 'chat4', 'preds')
# (P, C, events_predicted, median lead, days held) as the round-5 candidate list prints them
REP = {
    'C78': ((431, 431, 17, 536, 7), (327, 327, 17, 534, 7)),
    'C79': ((382, 382, 17, 536, 7), (286, 286, 17, 534, 7)),
    'C80': ((464, 464, 17, 536, 7), (345, 345, 17, 534, 7)),
    'C81': ((283, 279, 17, 477, 7), (225, 221, 17, 468, 7)),
    'C82': ((328, 327, 17, 486, 7), (253, 251, 17, 486, 7)),
    'C89': ((271, 270, 17, 486, 7), (215, 213, 17, 486, 7)),
    'C47': ((384, 380, 17, 477, 7), (268, 266, 17, 468, 7)),
    'C56': ((216, 212, 17, 477, 7), (165, 161, 17, 462, 7)),
    'C12': ((204, 203, 17, 486, 7), (155, 153, 17, 486, 7)),
    'C13': ((197, 196, 17, 477, 7), (152, 150, 17, 462, 7)),
    'C54': ((282, 282, 17, 536, 7), (217, 217, 17, 534, 7)),
    'C65': ((282, 282, 17, 536, 7), (203, 203, 17, 534, 7)),
}
POOL = ['C80', 'C78', 'C79', 'C47', 'C81', 'C56', 'C82', 'C89', 'C12', 'C13', 'C13T3b', 'C54', 'C65',
        'C80a', 'C81a', 'C82a']
MEM = ['C1', 'C16', 'C41c', 'C52', 'C65', 'C47', 'C56', 'C12', 'T3', 'T4', 'T5', 'C54', 'C55', 'C78', 'C79', 'U2']
SAME = [('C80', 'U2 (my round 4)'), ('T5', 'A01T5'), ('T1', 'A01T1'), ('T3q', 'A01T3q'), ('C80', 'C80a'),
        ('C81', 'C81a'), ('C82', 'C82a')]


def g(cid, where=P5):
    return json.load(open(os.path.join(where, cid + '.json')))


def ext(k):
    """other authors' stored dumps (read only) -> {label: (my id, [[ts, kind, None], ...])}"""
    d, ev, evi, evk, idx = S.get(k)
    ts = d['ts_utc']
    out = {}

    def tsk(L):
        return [[t, kd, None] for t, kd in ((x[0], x[1]) for x in L)]

    a1 = os.path.join(ROOT, 'agent01', 'r4', 'preds')
    L5 = 'ws3r,ws5r,ws10r,ws15r,ws30r'
    for lab, mine, f in (('agent01 r4/preds MYTL:' + L5, 'T5', 'MYTL:' + L5), ('agent01 r4/preds MYTL:ws3r', 'T1', 'MYTL:ws3r'),
                         ('agent01 r4/preds MYTL:ws3r,ws15r,ws30r', 'T3q', 'MYTL:ws3r,ws15r,ws30r')):
        p = os.path.join(a1, f + '.json')
        if os.path.exists(p):
            out[lab] = (mine, tsk(json.load(open(p))[k]))
    a2 = os.path.join(ROOT, 'agent02', 'chat4', 'preds')
    for lab, mine, mem in (('agent02 chat4 C1+C16+C41c+T5 (C83)', 'C80', ('C1', 'C16', 'C41c', 'T5')),
                           ('agent02 chat4 C56+T3 (C84)', 'C81', ('C56', 'T3')),
                           ('agent02 chat4 C12+T3_15_30 (C85)', 'C82', ('C12', 'T3_15_30'))):
        if all(os.path.exists(os.path.join(a2, m + '.json')) for m in mem):
            out[lab] = (mine, tsk([x for m in mem for x in json.load(open(os.path.join(a2, m + '.json')))[k]]))
    p = os.path.join(ROOT, 'agent05', 'r4_new.json')
    if os.path.exists(p):
        A = json.load(open(p))
        for nm, mine in (('C78', 'C78'), ('C79', 'C79'), ('NEW1', 'C81'), ('NEW2', 'C89')):
            out['agent05 r4_new.json %s (%s)' % (nm, mine)] = (mine, tsk(A[nm][k]))
    for nm, mine in (('U2', 'C80'), ('C56T', 'C81'), ('C12T', 'C82'), ('C12T3', 'C89'), ('C78', 'C78'), ('C79', 'C79'),
                     ('T5', 'T5'), ('T3_15_30', 'T3q')):
        p = os.path.join(ROOT, 'agent10', 'xc', nm + '.json')
        if os.path.exists(p):
            q = json.load(open(p))[k]
            out['agent10 xc/%s.json (%s)' % (nm, mine)] = (mine, [[str(ts[int(i)]), kk if isinstance(kk, str) else
                                                                    ('over77' if int(kk) == 1 else 'under23'), None]
                                                                   for i, kk in zip(q['rows'], q['kinds'])])
    return out


def main():
    res = {}
    print('| id | table | C/P reported | C/P re-run | events rep / re-run | median lead rep / re-run | days held rep / re-run | match | gaps with a wrong | unarmed | lead17 | base at level (author base rows) |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for cid in POOL:
        G = g(cid); res[cid] = {}
        for t, k in enumerate(('1min', '3min')):
            s = S3.stats(k, G[k], G['b' + k]); res[cid][k] = s
            rp = REP.get(cid.rstrip('a') if cid.endswith('a') and cid[:-1] in REP else cid, (None, None))[t]
            if rp:
                m = (s['P'], s['C'], s['evp'], s['held']) == (rp[0], rp[1], rp[2], rp[4]) and s['lead'] is not None and abs(s['lead'] - rp[3]) < .01
                rs = ('%d/%d' % (rp[1], rp[0]), '%d' % rp[2], '%g' % rp[3], '%d' % rp[4], 'yes' if m else 'NO')
            else:
                rs = ('-',) * 5
            print('| %s | %s | %s | %d/%d | %s / %d | %s / %g | %s / %d | %s | %d | %d | %.1f | %s |' % (
                cid, k, rs[0], s['C'], s['P'], rs[1], s['evp'], rs[2], s['lead'], rs[3], s['held'], rs[4], s['gw'],
                s['unarmed'], s['m17e'], '-' if s['lvl'] is None else '%.3f' % s['lvl']))
    print()
    print('| fresh (chat5) | vs | table | rows fresh | rows other | only fresh | only other | identical |')
    print('|---|---|---|---|---|---|---|---|')
    for cid in MEM:
        for k in ('1min', '3min'):
            src = 'C80' if cid == 'U2' else cid
            A = S3.rows(k, g(src)[k]); B = S3.rows(k, g(cid, P4)[k])
            print('| %s | %s (my round 4) | %s | %d | %d | %d | %d | %s |' % (src, cid, k, len(A), len(B), len(A - B), len(B - A), 'yes' if A == B else 'no'))
    for a, b in SAME[1:]:
        for k in ('1min', '3min'):
            A = S3.rows(k, g(a)[k]); B = S3.rows(k, g(b)[k])
            print('| %s | %s | %s | %d | %d | %d | %d | %s |' % (a, b, k, len(A), len(B), len(A - B), len(B - A), 'yes' if A == B else 'no'))
    for k in ('1min', '3min'):
        for lab, (mine, P) in ext(k).items():
            A = S3.rows(k, g(mine)[k]); B = S3.rows(k, P)
            print('| %s | %s | %s | %d | %d | %d | %d | %s |' % (mine, lab, k, len(A), len(B), len(A - B), len(B - A), 'yes' if A == B else 'no'))
    print()
    PEV = ['C78', 'C80', 'C56', 'C81', 'C12', 'C89', 'C82', 'C47', 'C79']
    for k in ('1min', '3min'):
        d, ev, evi, evk, idx = S.get(k)
        st = S.STEP[k]
        keys = list(res['C80'][k]['per_event'])
        win0 = int(np.flatnonzero(d['in_window'])[0])
        print('| # (%s) | event | kind | gap (min) | %s |' % (k, ' | '.join(PEV)))
        print('|---|---|---|---|' + '---|' * len(PEV))
        for j, key in enumerate(keys):
            gap = (evi[j] - (evi[j - 1] if j else win0)) * st
            print('| %d | %s | %s | %d | %s |' % (j, d['ts_utc'][evi[j]], evk[j], gap, ' | '.join(
                '-' if res[c][k]['per_event'][key][0] is None else '%d' % res[c][k]['per_event'][key][0] for c in PEV)))
        print()
    print('| A | B | table | events A longer | events A shorter | equal | lead17 A / B | wrong calls A / B |')
    print('|---|---|---|---|---|---|---|---|')
    for a, b in (('C80', 'C78'), ('C81', 'C56'), ('C82', 'C89'), ('C82', 'C12'), ('C89', 'C12'), ('C79', 'C65'), ('C80', 'C54')):
        for k in ('1min', '3min'):
            U, B = res[a][k]['per_event'], res[b][k]['per_event']
            lu = [(U[e][0] or 0) for e in U]; lb = [(B[e][0] or 0) for e in U]
            lo = sum(x > y for x, y in zip(lu, lb)); sh = sum(x < y for x, y in zip(lu, lb))
            print('| %s | %s | %s | %d | %d | %d | %.1f / %.1f | %d / %d |' % (a, b, k, lo, sh, 17 - lo - sh, res[a][k]['m17e'],
                  res[b][k]['m17e'], res[a][k]['P'] - res[a][k]['C'], res[b][k]['P'] - res[b][k]['C']))
    print()
    print('| superset check | table | rows of B not in A | wrong rows A / B |')
    print('|---|---|---|---|')
    for a, b in (('C80', 'C78'), ('C81', 'C56'), ('C82', 'C89'), ('C82', 'C12')):
        for k in ('1min', '3min'):
            A = S3.rows(k, g(a)[k]); B = S3.rows(k, g(b)[k])
            print('| %s contains %s | %s | %d | %d / %d |' % (a, b, k, len(B - A), res[a][k]['P'] - res[a][k]['C'], res[b][k]['P'] - res[b][k]['C']))
    print()
    print('| id | table | ' + ' | '.join(S.DAYS) + ' |')
    print('|---|---|' + '---|' * len(S.DAYS))
    for cid in ('C80', 'C79', 'C47', 'C81', 'C82'):
        for k in ('1min', '3min'):
            pd = res[cid][k]['per_day']
            print('| %s | %s | %s |' % (cid, k, ' | '.join('%d/%d' % tuple(pd[x][:2]) for x in S.DAYS)))
    json.dump(res, open(os.path.join(HERE, 'score5.json'), 'w'), indent=0,
              default=lambda o: o.item() if hasattr(o, 'item') else str(o))


if __name__ == '__main__':
    main()
