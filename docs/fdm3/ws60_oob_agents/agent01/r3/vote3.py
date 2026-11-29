"""round 3: the five ids I vote for, re-run fresh from their authors' builders (r3/preds via get3.py), one scorer.

Per id and table: C/P, events, median earliest-correct lead, gaps with a wrong, mean17, base at level, days held, per day.
Base (mine, one rule for all five): every xback extremum (agent01 h.allext) of the id's trigger lines, plus every ws3r /
ws10r stretch extremum (agent09 idea68.b, r3/preds/B41.json) when C41c is a member; per kind at ws60r level
(h2.base_level -> D.base_at_level). A day is held when that day's precision > that day's base.
python3 -B vote3.py
"""
import contextlib
import io
import json
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
for p in (ROOT + '/agent01/r3', ROOT + '/agent01', ROOT + '/agent01/r1', ROOT):
    sys.path.append(p)
with contextlib.redirect_stdout(io.StringIO()):
    import h
    import h2
    import score3 as S

TRIG = {'C54': (['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], True), 'C65': (['ws3r', 'ws10r', 'ws15r', 'ws30r'], True),
        'C47': (['ws3r', 'ws5r', 'ws10r'], False), 'C56': (['ws3r'], False), 'C12': (['ws3r'], False)}
AUTH = {'C54': (0.4964, 0.4961), 'C65': (0.633, 0.642), 'C47': (0.5322, 0.5465), 'C56': (0.5045, 0.5058),
        'C12': (0.5355, 0.5371)}


def k_of(d):
    return '1min' if len(d['ts_utc']) > 5000 else '3min'


def pred_fn(cid):
    return lambda d: S.preds(cid, k_of(d))


def base_fn(cid):
    L, b41 = TRIG[cid]

    def f(d):
        B = sum((h.allext(d, x) for x in L), [])
        if b41:
            r = json.load(open(ROOT + '/agent01/r3/preds/B41.json'))[k_of(d)]
            ix = {str(s): i for i, s in enumerate(d['ts_utc'])}
            B += [(ix[t], kk) for t, kk in r]
        return B
    return f


out = {}
print('| id | table | C/P | events | median lead | gaps with a wrong | mean17 | base at level (mine) | base (author) | days held | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |')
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
        print('| %s | %s | %d/%d | %d / 17 | %s | %d | %s | %s | %s | %d / 7 | %s |' % (
            cid, k, x['C'], x['P'], x['ev'], x['lead'], x['wgaps'], x['mean17'], bl['rate'], AUTH[cid][j],
            s['days_held'], ' | '.join('%d/%d' % tuple(pd[dd]) for dd in h2.DAYS)))
json.dump(out, open(ROOT + '/agent01/r3/vote3.json', 'w'), indent=0)
