"""round 4: the ids I vote for and my new candidates, one scorer (r4/score4.py), both tables.

Ids:
  C78  = C1 + C16 + C41c + A10i52 (agent05; turn part from agent10's own i52.gen)
  C79  = C52 + C41c + A10T4 (agent05; turn part from agent10's own h10y.ex_rows + h10x.beyond)
  C47, C54, C65, C56, C12 as in round 3 (members fresh from their authors' builders)
  NEW1 = C54 + the turn-rule fence part on all five of C54's fence lines (ws3r ws5r ws10r ws15r ws30r), my build MYTL
  NEW2 = C56 + the turn-rule fence part on ws3r
  NEW3 = C12 + the turn-rule fence part on ws3r ws15r ws30r
Base (mine, one rule): every xback extremum of the id's trigger lines, plus every ws3r / ws10r stretch extremum (agent09
idea68.b) when C41c is a member, plus every turn-rule extremum of the turn part's lines; per kind at ws60r level
(h2.base_level -> D.base_at_level). A day is held when that day's precision > that day's base.
Also: dp sweep of the turn part (5 .. 20) and a cut test of my turn build (12 cuts per table).
python3 -B vote4.py
"""
import contextlib
import io
import json
import sys

import numpy as np

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
for p in (ROOT + '/agent01/r4', ROOT + '/agent01', ROOT + '/agent01/r1', ROOT):
    sys.path.append(p)
with contextlib.redirect_stdout(io.StringIO()):
    import h
    import h2
    import score4 as S
    import get4 as G
    import data as D

L5 = 'ws3r,ws5r,ws10r,ws15r,ws30r'
S.ALIAS.update({'NEW1': 'C1+C16+C41c+MYTL:' + L5, 'NEW2': 'C56+MYTL:ws3r', 'NEW3': 'C12+MYTL:ws3r,ws15r,ws30r'})
# id: (xback trigger lines, C41c member, turn lines)
TRIG = {'NEW1': (L5.split(','), True, L5.split(',')), 'C78': (L5.split(','), True, ['ws3r', 'ws5r', 'ws10r']),
        'C79': (['ws3r', 'ws10r', 'ws15r', 'ws30r'], True, ['ws3r', 'ws10r', 'ws15r', 'ws30r']),
        'C47': (['ws3r', 'ws5r', 'ws10r'], False, ['ws3r', 'ws5r', 'ws10r']),
        'NEW2': (['ws3r'], False, ['ws3r']), 'NEW3': (['ws3r'], False, ['ws3r', 'ws15r', 'ws30r']),
        'C54': (L5.split(','), True, []), 'C65': (['ws3r', 'ws10r', 'ws15r', 'ws30r'], True, []),
        'C56': (['ws3r'], False, []), 'C12': (['ws3r'], False, [])}
AUTH = {'C78': ((431, 431, 536), (327, 327, 534)), 'C79': ((382, 382, 536), (286, 286, 534)),
        'C47': ((380, 384, 477), (266, 268, 468)), 'C54': ((282, 282, 536), (217, 217, 534)),
        'C65': ((282, 282, 536), (203, 203, 534)), 'C56': ((212, 216, 477), (161, 165, 462)),
        'C12': ((203, 204, 486), (153, 155, 486))}


def k_of(d):
    return '1min' if len(d['ts_utc']) > 5000 else '3min'


def pred_fn(cid):
    return lambda d: S.preds(cid, k_of(d))


def base_fn(cid):
    L, b41, T = TRIG[cid]

    def f(d):
        B = sum((h.allext(d, x) for x in L), [])
        if b41:
            r = json.load(open(ROOT + '/agent01/r4/preds/B41.json'))[k_of(d)]
            ix = {str(s): i for i, s in enumerate(d['ts_utc'])}
            B += [(ix[t], kk) for t, kk in r]
        if T:
            d['_k'] = k_of(d)
            B += G.my_turn(d, T, allx=True)
        return B
    return f


def cut_test(lines, cuts=12):
    """rebuild my turn part on the table cut at row c; every call at a row <= c must be the same as on the full table."""
    res = {}
    for k in ('1min', '3min'):
        d = D.load(k)
        d['_k'] = k
        full = set(G.my_turn(d, lines))
        n = len(d['ws60r'])
        bad = 0
        for c in np.linspace(n // 8, n - 2, cuts).astype(int):
            dc = {kk: (v[:c + 1] if hasattr(v, '__len__') and len(v) == n else v) for kk, v in d.items()}
            part = set(G.my_turn(dc, lines))
            bad += part != {p for p in full if p[0] <= c}
        res[k] = '%d of %d cuts the same' % (cuts - bad, cuts)
    return res


if __name__ == '__main__':
    out = {}
    print('| id | table | C/P | events | median lead | gaps with a wrong | mean17 | base at level (mine) | days held | author C/P, lead | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for cid in TRIG:
        with contextlib.redirect_stdout(io.StringIO()):
            r = h2.score(pred_fn(cid), base_fn(cid), quiet=True)
        out[cid] = {}
        for j, k in enumerate(('1min', '3min')):
            s, b, bl = r[k]
            x = S.score(cid, k)
            pd = s['per_day']
            out[cid][k] = dict(C=x['C'], P=x['P'], ev=x['ev'], lead=x['lead'], wgaps=x['wgaps'], wgap_events=x['wgap_events'],
                               mean17=x['mean17'], base=bl['rate'], at_level=bl['at_level'], held=s['days_held'],
                               per_day=pd, base_day=bl['per_day_rate'], per_event=x['per_event'])
            a = AUTH.get(cid)
            au = '%d/%d, %d' % a[j] if a else '-'
            print('| %s | %s | %d/%d | %d / 17 | %s | %d | %s | %s | %d / 7 | %s | %s |' % (
                cid, k, x['C'], x['P'], x['ev'], x['lead'], x['wgaps'], x['mean17'], bl['rate'], s['days_held'], au,
                ' | '.join('%d/%d' % tuple(pd[dd]) for dd in h2.DAYS)))
    json.dump(out, open(ROOT + '/agent01/r4/vote4.json', 'w'), indent=0)

    print('\ndp sweep of the turn part (my build), C/P and mean17 per table')
    print('| dp | NEW1 1min | NEW1 3min | C79 (mine) 1min | C79 (mine) 3min | NEW2 1min | NEW2 3min | NEW3 1min | NEW3 3min |')
    print('|---|---|---|---|---|---|---|---|---|')
    for dp in ('5', '7.5', '10', '12.5', '15', '20'):
        sfx = '' if dp == '10' else 'dp' + dp
        ids = {'NEW1': 'C1+C16+C41c+MYTL:' + L5 + sfx, 'C79': 'C52+C41c+MYTL:ws3r,ws10r,ws15r,ws30r' + sfx,
               'NEW2': 'C56+MYTL:ws3r' + sfx, 'NEW3': 'C12+MYTL:ws3r,ws15r,ws30r' + sfx}
        cells = []
        for c, u in ids.items():
            for k in ('1min', '3min'):
                x = S.score(u, k)
                cells.append('%d/%d, %d/17, %s' % (x['C'], x['P'], x['ev'], x['mean17']))
        print('| %s | %s |' % (dp, ' | '.join(cells)))

    print('\ncut test of my turn build (all five lines; every subset is per line, so it covers each)')
    print(cut_test(L5.split(',')))
