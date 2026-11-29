"""round 1: score every extracted candidate with ONE scorer (agent09 h9.score), on both tables, and split its rows by
ws60r's place at the known row k.

Columns:
  all      every prediction of the candidate
  inside   only predictions made with 23 <= ws60r[k] <= 77 (ws60r inside the 23 / 77 fence at the known row)
  beyond   only predictions made with ws60r[k] < 23 or > 77
  ctrlE    at the SAME rows as 'all', the kind opposite to the last ws60r-to-oob at or before k (event order alone)
Leads:
  run      h9: event ts - the first row of the unbroken run of same-kind predictions ending at the event; an event is
           predicted when the last prediction before it is its kind
  first    event ts - the earliest correct prediction in the gap before it; an event is predicted when the gap holds
           at least one correct prediction (the agent01 / agent07 reading)
"""
import json
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09')
import numpy as np
import h9

P_DIR = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09/chat/preds'


def first_lead(d, P):
    ev = d['ev']; ei = np.array([e['i'] for e in ev]); ek = [e['kind'] for e in ev]
    win = d['in_window']; first = {}
    for k, kind in sorted(set(P)):
        if not win[k]:
            continue
        j = int(np.searchsorted(ei, k, side='right'))
        if j >= len(ei) or ek[j] != kind:
            continue
        if j not in first:
            first[j] = (d['ts_ms'][ei[j]] - d['ts_ms'][k]) / 60000.0
    return len(first), (float(np.median(list(first.values()))) if first else None)


def ctrl_e(d, P):
    ev = d['ev']; ei = np.array([e['i'] for e in ev]); ek = [e['kind'] for e in ev]
    out = []
    for k, kind in P:
        j = int(np.searchsorted(ei, k, side='right')) - 1
        if j >= 0:
            out.append((k, 'over77' if ek[j] == 'under23' else 'under23'))
    return out


def block(d, P):
    r = h9.score(d, P)
    ne, lf = first_lead(d, P)
    return {'c': r['correct'], 'p': r['predictions'], 'ev': r['events_predicted'], 'lead': r['median_lead_min'],
            'ev_first': ne, 'lead_first': lf, 'per_day': r['per_day']}


def split(d, P):
    w = d['ws60r']
    ins = [(k, q) for k, q in P if 23 <= w[k] <= 77]
    bey = [(k, q) for k, q in P if not (23 <= w[k] <= 77)]
    return {'all': block(d, P), 'inside': block(d, ins), 'beyond': block(d, bey), 'ctrlE': block(d, ctrl_e(d, P))}


def load_cid(cid):
    z = json.load(open(os.path.join(P_DIR, cid + '.json')))
    out = {}
    for k in ('1min', '3min'):
        d = h9.load(k)
        assert z[k]['ts0'] == int(d['ts_ms'][0]) and z[k]['n'] == len(d['ts_ms']), (cid, k, 'rows do not line up')
        out[k] = ([(int(a), b) for a, b in z[k]['P']], z[k]['author'])
    return out


def fmt(b):
    pr = '%d/%d' % (b['c'], b['p'])
    return '%-9s ev %2d lead %6s | first ev %2d lead %6s' % (pr, b['ev'], b['lead'], b['ev_first'], b['lead_first'])


if __name__ == '__main__':
    ids = sys.argv[1:] or sorted((f[:-5] for f in os.listdir(P_DIR)), key=lambda s: (s[0], int(s[1:]) if s[1:].isdigit() else 0))
    res = {}
    for cid in ids:
        z = load_cid(cid)
        res[cid] = {}
        for k in ('1min', '3min'):
            d = h9.load(k)
            P, au = z[k]
            s = split(d, P)
            res[cid][k] = {'author': au, **{x: {kk: vv for kk, vv in s[x].items()} for x in s}}
            print('%-4s %s author %s' % (cid, k, au))
            for x in ('all', 'inside', 'beyond', 'ctrlE'):
                print('      %-6s %s' % (x, fmt(s[x])))
    json.dump(res, open('/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09/chat/r1_scores.json', 'w'))
