"""round 5: the ids I vote for (and the ids they compete with in each slot), one scorer (r5/score5.py), both tables.

Ids (members fresh from their authors' code by get5.py; turn parts from agent10's own h10y.ex_rows + h10x.beyond):
  C78 = C1 + C16 + C41c + turn on ws3r ws5r ws10r      C80 = C1 + C16 + C41c + turn on all five
  C79 = C52 + C41c + turn on ws3r ws10r ws15r ws30r
  C47 (agent10 i58)
  C81 = C56 + turn on ws3r                             C56 (agent04 c48_causal.gen_c)
  C82 = C12 + turn on ws3r ws15r ws30r                 C89 = C12 + turn on ws3r      C12 (agent03 ideas4 99)
Base (mine, one rule, as round 4): every xback extremum of the id's trigger lines, plus every ws3r / ws10r stretch
extremum (agent09 idea68.b) when C41c is a member, plus every turn-rule extremum of the turn part's lines; per kind at
ws60r level (h2.base_level -> D.base_at_level). A day is held when that day's precision > that day's base.
python3 -B vote5.py -> vote5.json / vote5.txt
"""
import contextlib
import io
import json
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
for p in (ROOT + '/agent01/r5', ROOT + '/agent01/r4', ROOT + '/agent01', ROOT + '/agent01/r1', ROOT):
    sys.path.append(p)
with contextlib.redirect_stdout(io.StringIO()):
    import h
    import h2
    import score5 as S
    import get4 as G

L5 = 'ws3r,ws5r,ws10r,ws15r,ws30r'.split(',')
L4 = ['ws3r', 'ws10r', 'ws15r', 'ws30r']
TRIG = {'C78': (L5, True, ['ws3r', 'ws5r', 'ws10r']), 'C80': (L5, True, L5), 'C79': (L4, True, L4),
        'C47': (['ws3r', 'ws5r', 'ws10r'], False, ['ws3r', 'ws5r', 'ws10r']),
        'C81': (['ws3r'], False, ['ws3r']), 'C56': (['ws3r'], False, []),
        'C82': (['ws3r'], False, ['ws3r', 'ws15r', 'ws30r']), 'C89': (['ws3r'], False, ['ws3r']), 'C12': (['ws3r'], False, [])}
AUTH = {'C78': ((431, 431, 536), (327, 327, 534)), 'C80': ((464, 464, 536), (345, 345, 534)),
        'C79': ((382, 382, 536), (286, 286, 534)), 'C47': ((380, 384, 477), (266, 268, 468)),
        'C81': ((279, 283, 477), (221, 225, 468)), 'C56': ((212, 216, 477), (161, 165, 462)),
        'C82': ((327, 328, 486), (251, 253, 486)), 'C89': ((270, 271, 486), (213, 215, 486)),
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
            r = json.load(open(ROOT + '/agent01/r5/preds/B41.json'))[k_of(d)]
            ix = {str(s): i for i, s in enumerate(d['ts_utc'])}
            B += [(ix[t], kk) for t, kk in r]
        if T:
            d['_k'] = k_of(d)
            B += G.my_turn(d, T, allx=True)
        return B
    return f


if __name__ == '__main__':
    out, rows = {}, []
    rows.append('| id | table | C/P | events | median lead | gaps with a wrong | mean17 | run17 | base at level (mine) | days held | author C/P, lead | as the author | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |')
    rows.append('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for cid in TRIG:
        with contextlib.redirect_stdout(io.StringIO()):
            r = h2.score(pred_fn(cid), base_fn(cid), quiet=True)
        out[cid] = {}
        for j, k in enumerate(('1min', '3min')):
            s, b, bl = r[k]
            x = S.score(cid, k)
            pd = s['per_day']
            a = AUTH[cid][j]
            same = 'yes' if (x['C'], x['P'], x['lead']) == a else 'NO'
            out[cid][k] = dict(C=x['C'], P=x['P'], ev=x['ev'], lead=x['lead'], wgaps=x['wgaps'], wgap_events=x['wgap_events'],
                               mean17=x['mean17'], run17=x['run17'], base=bl['rate'], at_level=bl['at_level'],
                               held=s['days_held'], per_day=pd, per_event=x['per_event'], run_event=x['run_event'])
            rows.append('| %s | %s | %d/%d | %d / 17 | %s | %d | %s | %s | %s | %d / 7 | %d/%d, %d | %s | %s |' % (
                cid, k, x['C'], x['P'], x['ev'], x['lead'], x['wgaps'], x['mean17'], x['run17'], bl['rate'], s['days_held'],
                a[0], a[1], a[2], same, ' | '.join('%d/%d' % tuple(pd[dd]) for dd in h2.DAYS)))
    json.dump(out, open(ROOT + '/agent01/r5/vote5.json', 'w'), indent=0)
    txt = '\n'.join(rows)
    open(ROOT + '/agent01/r5/vote5.txt', 'w').write(txt + '\n')
    print(txt)
