"""agent08 chat round 1: one scorer for every candidate (its prediction rows captured from its author's code, cap.py).
python3 -B xs.py [CID ...]   (no args = every capt/*.json)  -> prints a markdown table, writes capt/xs.json

Columns (all on the 50-crossed events, 17 per table):
  C/P          correct / predictions (a prediction is correct when the next ws60r-to-oob after its row is its kind)
  ctl          the event-order control AT THE SAME ROWS: predict the opposite of the last counted ws60r-to-oob at or
               before the row; rows before the first event have no last event and are left out (n shown)
  agst         predictions whose side is the SAME as the last counted event (against the alternation): correct / n
  ev_any       events with at least one correct prediction in their gap (most authors' rule)
  ev_last      events whose LAST prediction before them is correct (agent08's rule)
  ev_clean     events whose gap has >= 1 prediction and every prediction in it is correct
  lead_any     median over ev_any of the EARLIEST correct prediction's lead (min)
  lead_run     median over ev_last of the lead from the first row of the unbroken correct run that ends at the event
  mean17       mean over all 17 events of lead_run (0 for an event not in ev_last): coverage and distance in one number
  wilson       Wilson 95% lower bound of ev_clean / 17 (the event is the unit, not the row)
"""
import glob
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
import data as D  # noqa: E402

ME = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08/'
T = ('1min', '3min')
DAYS = ['09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04']
_G = {}


def get(k):
    if k not in _G:
        d = D.load(k)
        ev = D.events(d)
        E = np.array([e['i'] for e in ev]); K = np.array([e['kind'] for e in ev])
        _G[k] = (d, E, K)
    return _G[k]


def wilson(x, n, z=1.96):
    if n == 0:
        return 0.0
    p = x / n
    den = 1 + z * z / n
    c = p + z * z / (2 * n)
    r = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (c - r) / den


def score(k, preds):
    d, E, K = get(k)
    tm = d['ts_ms'] / 60000.0
    P = sorted(set((int(t), s) for t, s in preds if d['in_window'][int(t)]))
    rec = []
    for t, s in P:
        j = int(np.searchsorted(E, t, side='right'))
        if j >= len(E):
            continue
        last = int(np.searchsorted(E, t, side='right')) - 1      # last event with row <= t
        lk = K[last] if last >= 0 else None
        rec.append((t, s, j, K[j] == s, lk))
    n = len(rec); c = sum(r[3] for r in rec)
    ctl = [(r[4] is not None, (('over77' if r[4] == 'under23' else 'under23') == K[r[2]]) if r[4] else False) for r in rec]
    ctl_n = sum(a for a, b in ctl); ctl_c = sum(b for a, b in ctl)
    ag = [r for r in rec if r[4] is not None and r[1] == r[4]]
    nolast = [r for r in rec if r[4] is None]
    by = {}
    for t, s, j, ok, lk in rec:
        by.setdefault(j, []).append((t, ok))
    ev_any, ev_last, ev_clean, la, lr = 0, 0, 0, [], {}
    for j in range(len(E)):
        L = by.get(j, [])
        if not L:
            continue
        oks = [t for t, ok in L if ok]
        if oks:
            ev_any += 1; la.append(tm[E[j]] - tm[oks[0]])
        if all(ok for t, ok in L):
            ev_clean += 1
        if L[-1][1]:
            ev_last += 1
            q = len(L) - 1
            while q > 0 and L[q - 1][1]:
                q -= 1
            lr[j] = tm[E[j]] - tm[L[q][0]]
    pd = {x: [0, 0] for x in DAYS}
    pdc = {x: [0, 0] for x in DAYS}
    for (t, s, j, ok, lk), (a, b) in zip(rec, ctl):
        x = d['date'][t]; pd[x][1] += 1; pd[x][0] += int(ok)
        if a:
            pdc[x][1] += 1; pdc[x][0] += int(b)
    wrong = {}
    for t, s, j, ok, lk in rec:
        if not ok:
            wrong[j] = wrong.get(j, 0) + 1
    return {'C': int(c), 'P': n, 'ctl': [int(ctl_c), int(ctl_n)], 'agst': [int(sum(r[3] for r in ag)), len(ag)],
            'nolast': [int(sum(r[3] for r in nolast)), len(nolast)],
            'ev_any': ev_any, 'ev_last': ev_last, 'ev_clean': ev_clean,
            'lead_any': float(np.median(la)) if la else None,
            'lead_run': float(np.median(list(lr.values()))) if lr else None,
            'mean17': float(sum(lr.values()) / len(E)), 'wilson': round(wilson(ev_clean, len(E)), 3),
            'per_day': pd, 'per_day_ctl': pdc, 'wrong_by_event': {int(a): b for a, b in sorted(wrong.items())},
            'lead_by_event': {int(a): round(b, 1) for a, b in sorted(lr.items())}}


def main(ids):
    out = {}
    for cid in ids:
        p = ME + 'capt/%s.json' % cid
        if not os.path.exists(p):
            continue
        z = json.load(open(p))
        out[cid] = {k: score(k, z[k]['preds']) for k in T}
        out[cid]['author'] = {k: z[k]['author'] for k in T}
    return out


def fmt(o, ids):
    print('| id | table | author C/P, ev, lead | C/P | ctl (same rows) | agst | ev_any / ev_last / ev_clean | lead_any | '
          'lead_run | mean17 | wilson |')
    print('|---|---|---|---|---|---|---|---|---|---|---|')
    for cid in ids:
        if cid not in o:
            continue
        for k in T:
            r, a = o[cid][k], o[cid]['author'][k]
            print('| %s | %s | %s/%s, %s, %s | %d/%d = %.3f | %d/%d = %.3f | %d/%d | %d / %d / %d | %s | %s | %.1f | %.3f |' % (
                cid, k, a['correct'], a['predictions'], a['events_predicted'], a['median_lead_min'],
                r['C'], r['P'], r['C'] / r['P'] if r['P'] else 0, r['ctl'][0], r['ctl'][1],
                r['ctl'][0] / r['ctl'][1] if r['ctl'][1] else 0, r['agst'][0], r['agst'][1],
                r['ev_any'], r['ev_last'], r['ev_clean'], r['lead_any'], r['lead_run'], r['mean17'], r['wilson']))


if __name__ == '__main__':
    ids = sys.argv[1:] or sorted((os.path.basename(p)[:-5] for p in glob.glob(ME + 'capt/C*.json')),
                                 key=lambda s: int(s[1:]))
    o = main(ids)
    json.dump(o, open(ME + 'capt/xs.json', 'w'), indent=0)
    fmt(o, ids)
