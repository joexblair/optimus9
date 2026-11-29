"""round 5 (copy of r4/score4.py, reads r5/preds; aliases for C78-C82, C89): score every candidate I vote on with ONE scorer (agent01 h2.evaluate), both tables.

Predictions: r2/preds/<src>.json (made by get2.py from each AUTHOR's own code) or my own builders (C1 from idea 95's
prediction lines; C51 / C52 = r1/new.py NEW1 / NEW2). Unions are every (known row, kind) pair of any member, counted
once. A prediction lasts until the next 50-crossed ws60r-to-oob.

Columns per table:
  C/P       correct / predictions (window rows only, predictions after the last event are not scored)
  ev        events with at least one correct prediction / 17
  lead      median over those events of the EARLIEST correct prediction's lead (min)
  wgaps     gaps holding at least one wrong prediction
  mean17    mean earliest-correct lead over all 17 events, a missed event = 0 (min)
  run17     mean over all 17 events of the lead from the first row of the unbroken run of correct predictions that
            ends at the event; an event whose last prediction is wrong, or with none, = 0 (min)
python3 -B score2.py <cid> ...   (cid may be a union a+b+c of srcs)
"""
import json
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
A1 = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent01'
sys.path.insert(0, A1)
sys.path.insert(0, A1 + '/r1')
import io, contextlib  # noqa: E401,E402
with contextlib.redirect_stdout(io.StringIO()):
    import h2  # noqa: E402
    import h5  # noqa: E402
    import new as N  # noqa: E402

HERE = A1 + '/r5'


def fj(d, e, T):
    s = h5.last_step(d, 'ws60r', 60)[T]
    return (e['kind'] == 'trough' and s > 0) or (e['kind'] == 'peak' and s < 0)


MINE = {
    'C1': lambda d: h5.arm_filter(d, h5.fence(d) + h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=fj)),
    'C51': N.NEW['NEW1'],
    'C52': N.NEW['NEW2'],
}
L5 = 'ws3r,ws5r,ws10r,ws15r,ws30r'
ALIAS = {'C54': 'C1+C16+C41c', 'C65': 'C52+C41c',
         # the round-5 ids, members from their authors' code (turn parts from agent10's own code)
         'C78': 'C1+C16+C41c+A10i52', 'C79': 'C52+C41c+A10T4', 'C80': 'C1+C16+C41c+A10TL:' + L5,
         'C81': 'C56+A10TL:ws3r', 'C82': 'C12+A10TL:ws3r,ws15r,ws30r', 'C89': 'C12+A10TL:ws3r',
         # the same ids with my own turn build from the rule text
         'C78m': 'C1+C16+C41c+MYTL:ws3r,ws5r,ws10r', 'C79m': 'C52+C41c+MYTL:ws3r,ws10r,ws15r,ws30r',
         'C80m': 'C1+C16+C41c+MYTL:' + L5, 'C81m': 'C56+MYTL:ws3r', 'C82m': 'C12+MYTL:ws3r,ws15r,ws30r',
         'C89m': 'C12+MYTL:ws3r'}
_D = {}


def dget(k):
    if k not in _D:
        with contextlib.redirect_stdout(io.StringIO()):
            _D[k] = h2.load(k)
    return _D[k]


def src_preds(src, k):
    d = dget(k)
    if src in MINE:
        return sorted(set((int(t), kk) for t, kk in MINE[src](d)))
    r = json.load(open(os.path.join(HERE, 'preds', src + '.json')))
    idx = {str(s): i for i, s in enumerate(d['ts_utc'])}
    return sorted(set((idx[ts], kk) for ts, kk in r[k]))


def preds(cid, k):
    spec = ALIAS.get(cid, cid)
    P = set()
    for s in spec.split('+'):
        P |= set(src_preds(s, k))
    return sorted(P)


def score(cid, k, P=None):
    d = dget(k)
    P = preds(cid, k) if P is None else P
    s = h2.evaluate(d, P)
    ev, ts = d['ev_all'], d['ts_ms']
    byq = {}
    for t, kind, ok, q in s['_S']:
        byq.setdefault(q, []).append((t, ok))
    per, runl = {}, {}
    for q, (i, kd) in enumerate(ev):
        if not d['in_window'][i]:
            continue
        L = byq.get(q, [])
        oks = [t for t, o in L if o]
        per[str(d['ts_utc'][i])] = (ts[i] - ts[oks[0]]) / 60000.0 if oks else 0.0
        r = 0.0
        if L and L[-1][1]:
            j = len(L) - 1
            while j > 0 and L[j - 1][1]:
                j -= 1
            r = (ts[i] - ts[L[j][0]]) / 60000.0
        runl[str(d['ts_utc'][i])] = r
    wg = sorted(str(d['ts_utc'][ev[q][0]]) for q, L in byq.items() if not all(o for _, o in L))
    return {'C': s['correct'], 'P': s['predictions'], 'ev': s['events_predicted'], 'lead': s['median_lead_min'],
            'wgaps': len(wg), 'wgap_events': wg, 'mean17': round(float(np.mean(list(per.values()))), 1),
            'run17': round(float(np.mean(list(runl.values()))), 1), 'per_event': per, 'run_event': runl,
            'per_day': s['per_day'], 'days_all_right': sum(1 for v in s['per_day'].values() if v[1] and v[0] == v[1])}


def run(cids):
    R = {c: {k: score(c, k) for k in ('1min', '3min')} for c in cids}
    return R


if __name__ == '__main__':
    cids = sys.argv[1:]
    R = run(cids)
    json.dump(R, open(os.path.join(HERE, 'scored_%s.json' % ('_'.join(cids)[:60])), 'w'), indent=0)
    print('| id | table | C/P | ev | lead | gaps with a wrong | mean17 | run17 | days with every call right |')
    print('|---|---|---|---|---|---|---|---|---|')
    for c in cids:
        for k in ('1min', '3min'):
            x = R[c][k]
            print('| %s | %s | %d/%d | %d/17 | %s | %d | %s | %s | %d/7 |' % (c, k, x['C'], x['P'], x['ev'], x['lead'],
                                                                      x['wgaps'], x['mean17'], x['run17'],
                                                                      x['days_all_right']))
