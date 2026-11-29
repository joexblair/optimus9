"""chat round 1 (agent02): one scorer for every candidate's predictions (pulled from its author's code by extract.py).
Rules (the brief's, the same for every candidate):
  - a prediction (row T, kind) counts when T is in the window and a ws60r-to-oob (D.events, 50-crossed) comes after T;
    (T, kind) pairs are deduped. Correct = the first event with row > T is that kind (it lasts until the next event).
  - events_predicted = events with >= 1 correct prediction aimed at them; lead = event ts minus the EARLIEST correct
    prediction aimed at it (minutes); median over predicted events. lead17 = mean over all 17 events, a missed event = 0.
  - stable lead = the earliest prediction after which every prediction up to the event is the event's kind; median.
  - gaps: the 17 stretches [previous event row, event row) (the window open for the first). gap_wrong = gaps holding
    >= 1 wrong prediction (the episode count of the wrong predictions).
  - order control = at the SAME rows, the kind opposite to the last ws60r-to-oob at or before T (rows with no event
    before them are left out of it): C/P.
  - fence share = predictions made while ws60r[T] < 23 or > 77 (beyond the 23 / 77 fence) / all, and the lead from the
    beyond-fence predictions alone (median over the events they predict).
run: python3 score_all.py C1 C11 ...   (default: every file in preds/)"""
import glob
import json
import os
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
import data as D  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
STEP = {'1min': 1, '3min': 3}
DAYS = ['09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04']
_C = {}


def load(k):
    if k not in _C:
        d = D.load(k)
        ev = D.events(d)
        d = dict(d)
        d['k'] = k
        d['ev'] = ev
        d['evi'] = np.array([e['i'] for e in ev])
        d['evk'] = [e['kind'] for e in ev]
        d['row'] = {t: i for i, t in enumerate(d['ts_utc'])}
        start = int(np.flatnonzero(d['in_window'])[0])
        d['gap'] = [(d['evi'][j] - (d['evi'][j - 1] if j else start)) * STEP[k] for j in range(len(ev))]
        _C[k] = d
    return d if False else _C[k]


def score(k, preds):
    d = load(k)
    evi, evk, w = d['evi'], d['evk'], d['ws60r']
    seen, S = set(), []
    for ts, kind in preds:
        T = d['row'][ts]
        if (T, kind) in seen or not d['in_window'][T]:
            continue
        seen.add((T, kind))
        j = int(np.searchsorted(evi, T, side='right'))
        if j >= len(evi):
            continue
        S.append((T, kind, j, evk[j] == kind))
    S.sort()
    P, C = len(S), sum(s[3] for s in S)
    lead, lead_f, byj = {}, {}, {}
    for T, kind, j, ok in S:
        byj.setdefault(j, []).append((T, ok))
        if ok:
            L = (evi[j] - T) * STEP[k]
            lead[j] = max(lead.get(j, 0), L)
            if w[T] < 23 or w[T] > 77:
                lead_f[j] = max(lead_f.get(j, 0), L)
    stable = {}
    for j, L in byj.items():
        t0 = None
        for T, ok in L:
            t0 = (T if t0 is None else t0) if ok else None
        if t0 is not None:
            stable[j] = (evi[j] - t0) * STEP[k]
    pday = {x: [0, 0] for x in DAYS}
    for T, kind, j, ok in S:
        pday[str(d['date'][T])][1] += 1
        pday[str(d['date'][T])][0] += ok
    # order control at the same rows
    oc = [0, 0]
    for T, kind, j, ok in S:
        if j == 0:
            continue
        oc[1] += 1
        oc[0] += (evk[j] != evk[j - 1]) if True else 0
    # the order control's kind at T = opposite of evk[j-1]; correct iff evk[j] == opposite(evk[j-1])
    fence = sum(1 for T, kind, j, ok in S if w[T] < 23 or w[T] > 77)
    gw = len({j for T, kind, j, ok in S if not ok})
    med = lambda v: float(np.median(list(v))) if len(v) else -1  # noqa: E731
    return {'P': P, 'C': C, 'prec': round(C / P, 4) if P else None, 'ev': len(lead), 'lead': med(lead.values()),
            'stable': med(stable.values()), 'lead17': round(sum(lead.values()) / len(evi), 1),
            'gap_wrong': gw, 'gaps_with_pred': len(byj), 'order': oc,
            'fence_share': '%d/%d' % (fence, P), 'lead_fence': med(lead_f.values()), 'ev_fence': len(lead_f),
            'per_day': pday, 'lead_by_event': {int(j): lead.get(j) for j in range(len(evi))},
            'days_all_right': sum(1 for x in DAYS if pday[x][1] and pday[x][0] == pday[x][1]),
            'days_with_pred': sum(1 for x in DAYS if pday[x][1])}


def main(ids):
    out = {}
    for cid in ids:
        p = json.load(open('%s/preds/%s.json' % (HERE, cid)))
        out[cid] = {k: score(k, p[k]) for k in ('1min', '3min')}
    return out


if __name__ == '__main__':
    ids = sys.argv[1:] or sorted([os.path.basename(f)[:-5] for f in glob.glob(HERE + '/preds/*.json')],
                                 key=lambda s: (len(s), s))
    R = main(ids)
    json.dump(R, open(HERE + '/scores.json', 'w'), indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    print('| id | table | C/P | prec | events | median lead | stable | lead17 | gaps w/ wrong | order ctrl C/P | beyond-fence share | lead beyond-fence (ev) | days all right |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for cid, r in R.items():
        for k in ('1min', '3min'):
            x = r[k]
            o = x['order']
            print('| %s | %s | %d/%d | %.4f | %d/17 | %s | %s | %s | %d of %d | %d/%d = %.3f | %s | %s (%d) | %d/%d |' % (
                cid, k, x['C'], x['P'], x['prec'] or 0, x['ev'], x['lead'], x['stable'], x['lead17'], x['gap_wrong'],
                x['gaps_with_pred'], o[0], o[1], o[0] / o[1] if o[1] else 0, x['fence_share'], x['lead_fence'],
                x['ev_fence'], x['days_all_right'], x['days_with_pred']))
