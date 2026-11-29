"""round 1: score every candidate's predictions with ONE scorer (agent01 h2.evaluate), both tables.

Predictions of other agents come from r1/preds/<cid>.out (their own code, via extract.py); C1-C5 are built here from my
own idea scripts' prediction lines (h2 / h5), without calling h2.run (no ledger write).

Columns per table:
  C/P        correct / predictions (each prediction lasts until the next 50-crossed ws60r-to-oob)
  ev         events with at least one correct prediction / 17
  lead       median over those events of the EARLIEST correct prediction's lead (min)
  stable     events whose run of all-correct predictions reaches the event, and the median lead from the start of that run
  wgaps      gaps (between two events) holding at least one wrong prediction
  gapok      gaps with predictions where EVERY prediction is right / gaps with predictions
  mean17     mean earliest-correct lead over all 17 events, a missed event counted as 0 min
"""
import json
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
A1 = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent01'
sys.path.insert(0, A1)
import h  # noqa: E402
import h2  # noqa: E402
import h5  # noqa: E402

HERE = os.path.join(A1, 'r1')


def fj(d, e, T):
    s = h5.last_step(d, 'ws60r', 60)[T]
    return (e['kind'] == 'trough' and s > 0) or (e['kind'] == 'peak' and s < 0)


import h3  # noqa: E402

MINE = {
    'C1': lambda d: h5.arm_filter(d, h5.fence(d) + h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=fj)),
    'C2': lambda d: h5.fence(d) + h3.opp_last(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'])),
    'C3': lambda d: h5.arm_filter(d, h5.fence(d) + h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'])),
    'C4': lambda d: h5.fence(d),
    'C5': lambda d: h5.arm_filter(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=fj)),
}


def preds(cid, k, d):
    if cid in MINE:
        return MINE[cid](d)
    p = os.path.join(HERE, 'preds', cid + '.out')
    if not os.path.exists(p):
        p = os.path.join(HERE, 'preds', cid + '.json')
        r = json.load(open(p))
    else:
        line = [x for x in open(p) if x.startswith('@@JSON@@')][0]
        r = json.loads(line[len('@@JSON@@'):])
    x = r[k]
    assert x['ts0'] == int(d['ts_ms'][0]) and x['n'] == len(d['ts_ms']), (cid, k, 'rows do not align')
    return [(int(a), b) for a, b in x['P']]


def gapstats(d, s):
    ev, ts = d['ev_all'], d['ts_ms']
    byq = {}
    for t, kind, ok, q in s['_S']:
        byq.setdefault(q, []).append((t, ok))
    wg = sum(1 for L in byq.values() if not all(o for _, o in L))
    per = {}
    for q, (i, kd) in enumerate(ev):
        if not d['in_window'][i]:
            continue
        L = byq.get(q, [])
        oks = [t for t, o in L if o]
        per[d['ts_utc'][i]] = ((ts[i] - ts[oks[0]]) / 60000.0 if oks else None, len(L), sum(1 for _, o in L if not o))
    mean17 = float(np.mean([v[0] or 0 for v in per.values()]))
    return wg, len(byq), per, mean17


def run(cids):
    out = {}
    for cid in cids:
        out[cid] = {}
        for k in ('1min', '3min'):
            d = h2.load(k)
            s = h2.evaluate(d, preds(cid, k, d))
            wg, ng, per, m17 = gapstats(d, s)
            out[cid][k] = {'C': s['correct'], 'P': s['predictions'], 'ev': s['events_predicted'],
                           'lead': s['median_lead_min'], 'st_ev': s['stable']['events'],
                           'st_lead': s['stable']['median_lead_min'], 'wgaps': wg, 'gaps': ng, 'mean17': round(m17, 1),
                           'per_event': per, 'per_day': s['per_day']}
    return out


if __name__ == '__main__':
    cids = sys.argv[1:]
    R = run(cids)
    json.dump(R, open(os.path.join(HERE, 'scored.json'), 'w'), indent=0)
    print('| id | table | C/P | ev | lead | stable ev | stable lead | gaps with a wrong / gaps | mean lead over 17 |')
    print('|---|---|---|---|---|---|---|---|---|')
    for cid in cids:
        for k in ('1min', '3min'):
            x = R[cid][k]
            print('| %s | %s | %d/%d | %d/17 | %s | %d | %s | %d/%d | %s |' % (cid, k, x['C'], x['P'], x['ev'], x['lead'],
                                                                        x['st_ev'], x['st_lead'], x['wgaps'], x['gaps'],
                                                                        x['mean17']))
