"""round 1 cross-check, step 2: score every dumped candidate (agent10/xc/<CID>.json) with ONE scorer.

python3 -B xc_score.py            -> prints the check table and writes agent10/xc/score.json

The one scorer (stated once; the same for every candidate):
  - a prediction = (row T where it is KNOWN, kind). Only T inside the window counts; a (T, kind) pair is counted once.
  - S1 (every candidate): it lasts until the next ws60r-to-oob (first event at a row > T) and is correct when that event
    is its kind. A prediction with no later event is pending and not counted.
  - W (agent06's window, only where the author's prediction carries an end row): also wrong when the event comes at or
    after that end row.
  - events_predicted = events with at least one correct prediction. lead = the event's ts_utc minus the EARLIEST correct
    prediction's ts_utc. med_lead = the median over the events predicted (the number every author reported).
  - lead17 = the same lead per event over ALL 17 events, a missed event counted as 0 min: its median and mean.
  - stable lead = per event, from the first row of the unbroken run of correct predictions that ends at the event's
    last prediction (0 when that last prediction is wrong or there is none). Its median over all 17.
  - wrong events = the events that at least one wrong prediction points at.
  - reliability = 95% Wilson lower bound of correct episodes / (distinct (event, kind) episodes + events missed).
  - ceiling = per event, the minutes from the previous event (the window open for the first): no prediction made
    before the previous event can point at this one, so no lead is longer.
  - order control = the kind opposite to the last ws60r-to-oob at or before T, read at the candidate's own rows
    (rows before the first event are left out of it).
  - common base = every cross-rule extremum of ws3r, ws5r, ws10r, ws15r, ws30r (h10.extrema 'cross'), at ws60r's level
    per kind, weighted by the candidate's predictions (h10.at_level). A day held = that day's precision >= that day's
    common base.
"""
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent10')
import h10 as H  # noqa: E402

XC = H.HERE + '/xc'
REPORTED = {}     # filled from the round-1 task text below


def wil(c, n, z=1.96):
    if n == 0:
        return 0.0
    p = c / n
    return (p + z * z / (2 * n) - z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / (1 + z * z / n)


def common_base(d):
    pi, pk = [], []
    for ln in H.LINES5:
        ex = H.extrema(d, ln, 'cross')
        pi += list(ex['known']); pk += list(ex['kind'])
    return H.score(d, pi, pk)


_B = {}


def score_one(d, rows, kinds, ends=None):
    rows = np.asarray(rows, int); kk = np.array([H.OVER if k == 'over77' else H.UNDER for k in kinds], int)
    res = H.score(d, rows, kk)
    pi, ok, pk = res['_pi'], res['_ok'], res['_pk']
    tgt = d['nxt'][pi]
    ev_i, step, n_ev = d['ev_i'], d['step'], len(d['ev_i'])
    lead = (ev_i[tgt] - pi) * step
    early = np.zeros(n_ev); stab = np.zeros(n_ev)
    for e in range(n_ev):
        m = tgt == e
        if (m & ok).any():
            early[e] = lead[m & ok].max()
        if m.any():
            idx = np.flatnonzero(m)            # pi is sorted (np.unique), so idx is in time order
            if ok[idx[-1]]:
                j = len(idx) - 1
                while j > 0 and ok[idx[j - 1]]:
                    j -= 1
                stab[e] = lead[idx[j]]
    evp = early > 0
    gap = np.diff(np.r_[np.flatnonzero(d['in_window'])[0], ev_i]) * step
    wrong_ev = sorted(set(tgt[~ok].tolist()))
    eps = set(zip(tgt.tolist(), pk.tolist()))
    ep_ok = len(set(np.flatnonzero(evp).tolist()))
    missed = int(n_ev - evp.sum())
    last = d['last_ev'][pi]
    oc_m = last != 0
    oc = [int(((-last[oc_m]) == d['ev_k'][tgt[oc_m]]).sum()), int(oc_m.sum())]
    if d['k'] not in _B:
        _B[d['k']] = common_base(d)
    b = _B[d['k']]
    H.at_level(d, b, res)
    held = H.held(res, b)
    out = {'P': res['predictions'], 'C': res['correct'], 'prec': res['precision'], 'evp': int(evp.sum()),
           'med_lead': res['median_lead_min'],
           'lead17_med': float(np.median(early)), 'lead17_mean': round(float(early.mean()), 1),
           'stable17_med': float(np.median(stab)), 'stable17_mean': round(float(stab.mean()), 1),
           'stable_events': int((stab > 0).sum()),
           'early': early.tolist(), 'stable': stab.tolist(), 'gap': gap.tolist(),
           'lead_share': round(float(early.sum() / gap.sum()), 3),
           'wrong_events': wrong_ev, 'episodes': [ep_ok, len(eps)], 'missed': missed,
           'rel': round(wil(ep_ok, len(eps) + missed), 3),
           'order_control': oc, 'base_common': b['precision_at_level'], 'held': held,
           'per_day': res['per_day']}
    if ends is not None:                                    # the author's own window, where it has one
        e_arr = np.array([len(d['ws60r']) + 10 if x is None else x for x in ends], int)
        keep = {}
        for r, k, x in zip(rows, kk, e_arr):
            keep.setdefault((int(r), int(k)), x)
        okw = np.array([o and ev_i[t] < keep[(int(p), int(q))] for p, q, o, t in zip(pi, pk, ok, tgt)], bool)
        ew = np.zeros(n_ev)
        for e in range(n_ev):
            m = (tgt == e) & okw
            if m.any():
                ew[e] = lead[m].max()
        out['W'] = {'C': int(okw.sum()), 'P': int(len(okw)), 'evp': int((ew > 0).sum()),
                    'med_lead': float(np.median(ew[ew > 0])) if (ew > 0).any() else None}
    return out


def main(ids=None):
    ids = ids or ['C%d' % i for i in range(1, 51)]
    allres = {}
    for cid in ids:
        p = '%s/%s.json' % (XC, cid)
        if not os.path.exists(p):
            continue
        z = json.load(open(p))
        allres[cid] = {}
        for k in ('1min', '3min'):
            d = H.load(k)
            assert z[k]['ts0'] == int(d['ts_ms'][0]) and z[k]['n'] == len(d['ts_ms']), (cid, k, 'rows do not line up')
            allres[cid][k] = score_one(d, z[k]['rows'], z[k]['kinds'], z[k]['ends'])
    json.dump(allres, open(XC + '/score.json', 'w'))
    return allres


if __name__ == '__main__':
    R = main(sys.argv[1:] or None)
    for cid, r in R.items():
        a, b = r['1min'], r['3min']
        print('%-4s | %d/%d ev %d lead %s l17 %s/%s st17 %s wr %s ep %s rel %.3f oc %s base %s held %d | '
              '%d/%d ev %d lead %s l17 %s/%s st17 %s wr %s ep %s rel %.3f oc %s held %d%s' % (
                  cid, a['C'], a['P'], a['evp'], a['med_lead'], a['lead17_med'], a['lead17_mean'], a['stable17_med'],
                  a['wrong_events'], a['episodes'], a['rel'], a['order_control'], a['base_common'], a['held'],
                  b['C'], b['P'], b['evp'], b['med_lead'], b['lead17_med'], b['lead17_mean'], b['stable17_med'],
                  b['wrong_events'], b['episodes'], b['rel'], b['order_control'], b['held'],
                  (' | W1 %s W3 %s' % (a.get('W'), b.get('W'))) if 'W' in a else ''))
