"""round 1: score every candidate's dumped predictions (agent07/r1/preds/<CID>.json, made by the author's own code) with
ONE scorer, on both tables, plus two controls at the same rows. Read only; writes agent07/r1/score1.json.

Scoring (the standard reading every author states): a prediction made at its known row T lasts until the next
ws60r-to-oob (D.events, 50-crossed); it is correct when that event is its kind. Rows after the last event are left out.
  P / C            predictions / correct (duplicate (row, kind) merged; only in-window rows)
  ev               events with at least one correct prediction pointing at them (of 17)
  lead_first       median over predicted events: event ts - the earliest correct prediction pointing at it (min)
  lead_stable      median over predicted events: event ts - the first correct prediction after the last wrong one
  clean            events whose gap holds >= 1 prediction and every prediction in it is correct
  dirty            events whose gap holds >= 1 wrong prediction
  ORD              event-order control at the SAME rows: predict the kind opposite to the last event at or before T
                   (rows before the first event in the window are left out of ORD only)
  ORD+             correct predictions the ORD control gets wrong (repeat-kind events the idea calls)
  in-fence         predictions made with 23 <= ws60r[T] <= 77 (not beyond the fence); their own ev / lead_first
  st17             median over all 17 events of the stable lead, a missed event counted as 0 min
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
import io, contextlib  # noqa: E401,E402
with contextlib.redirect_stdout(io.StringIO()):
    import data as D  # noqa: E402

HERE = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r1'
DAYS = ('09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04')
STEP = {'1min': 1, '3min': 3}
_G = {}


def get(k):
    if k not in _G:
        with contextlib.redirect_stdout(io.StringIO()):
            d = D.load(k)
        ev = D.events(d)
        idx = {t: i for i, t in enumerate(d['ts_utc'])}
        evi = np.array([e['i'] for e in ev]); evk = np.array([e['kind'] for e in ev])
        _G[k] = (d, ev, idx, evi, evk)
    return _G[k]


def wilson_lb(c, n, z=1.96):
    if n == 0:
        return 0.0
    p = c / n
    den = 1 + z * z / n
    return (p + z * z / (2 * n) - z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / den


def score(k, preds, sub=True):
    """preds: list of (row, kind) or (row, kind, horizon row): with a horizon the prediction is correct only when the
    next event is its kind AND its row <= the horizon row (the author's own window, agent06 W60)."""
    d, ev, idx, evi, evk = get(k)
    st = STEP[k]
    w = d['ws60r']
    hz = {}
    for p in preds:
        if len(p) > 2 and p[2] is not None:
            hz[(int(p[0]), p[1])] = int(p[2])
    P = sorted(set((int(p[0]), p[1]) for p in preds if d['in_window'][int(p[0])]))
    rows = []
    for i, kk in P:
        j = int(np.searchsorted(evi, i, side='right'))
        if j >= len(evi):
            continue
        ok = evk[j] == kk and ((i, kk) not in hz or evi[j] <= hz[(i, kk)])
        lj = j - 1                                     # last event at or before T (index into the window list)
        ordk = None if lj < 0 else ('under23' if evk[lj] == 'over77' else 'over77')
        fence = (kk == 'over77' and w[i] < 23) or (kk == 'under23' and w[i] > 77)
        inf = 23 <= w[i] <= 77
        rows.append((i, kk, j, bool(ok), ordk, fence, inf))
    by = {}
    for r in rows:
        by.setdefault(r[2], []).append(r)
    lf, ls, st17, clean, dirty = {}, {}, [], 0, 0
    lf_in, called = {}, {}
    for j in range(len(evi)):
        L = by.get(j, [])
        if L and L[-1][3]:                             # called: the last prediction before the event is correct
            q = len(L) - 1
            while q > 0 and L[q - 1][3]:
                q -= 1
            called[j] = (evi[j] - L[q][0]) * st
        cor = [r[0] for r in L if r[3]]
        wr = [r[0] for r in L if not r[3]]
        if L and not wr:
            clean += 1
        if wr:
            dirty += 1
        if cor:
            lf[j] = (evi[j] - min(cor)) * st
            after = [i for i in cor if i > (max(wr) if wr else -1)]
            ls[j] = (evi[j] - min(after)) * st if after else 0
        st17.append(ls.get(j, 0))
        ci = [r[0] for r in L if r[3] and r[6]]
        if ci:
            lf_in[j] = (evi[j] - min(ci)) * st
    n = len(rows); c = sum(r[3] for r in rows)
    o = [r for r in rows if r[4] is not None]
    oc = sum(r[4] == evk[r[2]] for r in o)
    plus = sum(1 for r in rows if r[3] and r[4] is not None and r[4] != r[1])
    nin = [r for r in rows if r[6]]
    per_day = {dd: [0, 0] for dd in DAYS}
    for r in rows:
        dd = d['date'][r[0]]
        per_day[dd][0] += int(r[3]); per_day[dd][1] += 1
    med = lambda v: float(np.median(list(v))) if len(v) else None  # noqa: E731
    return {'P': n, 'C': int(c), 'prec': round(c / n, 4) if n else None, 'ev': len(lf),
            'lead_first': med(lf.values()), 'lead_stable': med(ls.values()), 'st17': float(np.median(st17)),
            'called_ev': len(called), 'called_lead': med(called.values()),
            'called17': float(np.median([called.get(j, 0) for j in range(len(evi))])),
            'per_event_called': {int(j): float(v) for j, v in called.items()},
            'clean': clean, 'dirty': dirty, 'clean_lb': round(wilson_lb(clean, len(evi)), 3),
            'ord': [int(oc), len(o)], 'ord_plus': plus,
            'fence_rows': int(sum(r[5] for r in rows)), 'in_fence': [int(sum(r[3] for r in nin)), len(nin)],
            'in_fence_ev': len(lf_in), 'in_fence_lead_first': med(lf_in.values()),
            'days_wrong': sum(1 for dd in DAYS if per_day[dd][1] > per_day[dd][0]),
            'days_with_pred': sum(1 for dd in DAYS if per_day[dd][1]),
            'per_day': per_day, 'per_event_lead_first': {int(j): float(v) for j, v in lf.items()},
            'per_event_lead_stable': {int(j): float(v) for j, v in ls.items()},
            'in_fence_sub': score(k, [(r[0], r[1]) for r in nin], sub=False) if sub else None}


def load_preds(cid, k):
    d, ev, idx, evi, evk = get(k)
    raw = json.load(open(os.path.join(HERE, 'preds', cid + '.json')))[k]
    return [(idx[r[0]], r[1]) + ((idx[r[2]],) if len(r) > 2 else ()) for r in raw]


def controls(k):
    d, ev, idx, evi, evk = get(k)
    w = d['ws60r']
    rows = np.flatnonzero(d['in_window'])
    ordp, lvl = [], []
    for i in rows:
        j = int(np.searchsorted(evi, i, side='right')) - 1
        if j >= 0:
            ordp.append((i, 'under23' if evk[j] == 'over77' else 'over77'))
        if w[i] < 23:
            lvl.append((i, 'over77'))
        elif w[i] > 77:
            lvl.append((i, 'under23'))
    return {'ORD every row': ordp, 'ws60r beyond the fence, every row': lvl}


if __name__ == '__main__':
    ids = sys.argv[1:] or ['C%d' % i for i in range(1, 51)]
    out = {}
    for k in ('1min', '3min'):
        for name, p in controls(k).items():
            out.setdefault(name, {})[k] = score(k, p)
    for cid in ids:
        if not os.path.exists(os.path.join(HERE, 'preds', cid + '.json')):
            continue
        out[cid] = {k: score(k, load_preds(cid, k)) for k in ('1min', '3min')}
    json.dump(out, open(os.path.join(HERE, 'score1.json'), 'w'), indent=0, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    hdr = ('id | tbl | C/P | ev | lead_first | called ev | called lead | called17 | clean | dirty | ORD at rows | ORD+ |'
           ' in-fence C/P | in-fence called ev | in-fence called lead')
    print(hdr)
    for cid, R in out.items():
        for k in ('1min', '3min'):
            r = R[k]; s_ = r['in_fence_sub']
            print('%s | %s | %d/%d | %d | %s | %d | %s | %s | %d | %d | %d/%d | %d | %d/%d | %d | %s' % (
                cid, k, r['C'], r['P'], r['ev'], r['lead_first'], r['called_ev'], r['called_lead'], r['called17'],
                r['clean'], r['dirty'], r['ord'][0], r['ord'][1], r['ord_plus'], s_['C'], s_['P'], s_['called_ev'],
                s_['called_lead']))
