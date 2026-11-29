"""agent05 helper for sitting 3 onwards: the HIS 1129 rules (BRIEF READ FIRST).

  - events: data.py's D.events(d) (the 50-crossed rule), applied to my cache of data.py's read. 17 per table.
  - a prediction (k, kind) is made at row k (rows <= k only), lasts until the next ws60r-to-oob after row k, and is
    correct when that next event is the kind it names. Unscored when no event follows it on the tape ('open').
  - an event is predicted when at least one correct prediction has it as its next event; its lead = the event's ts_utc
    minus the EARLIEST such prediction's ts_utc (min). median_lead_min = median over the predicted events.
  - base: the same kind of extremum without the idea's condition, taken at ws60r's level (D.base_at_level): split by
    ws60r above / below 50 at each prediction's row, weighted by where the idea's own predictions sit.
  - a day holds when it has predictions and its precision beats that base.
Extremum finders are h5.extrema (unchanged)."""
import json
import os
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05')
import data as D  # noqa: E402
import h5  # noqa: E402

DAYS = h5.DAYS
_C = {}


def load(which):
    if which in _C:
        return _C[which]
    d0 = h5.load(which)
    d = dict(d0)                                   # shares the arrays; 'which' kept so extrema caches still apply
    evn = D.events(d)
    ev = [(e['i'], e['kind']) for e in evn]
    d['ev'] = ev
    n = len(d['ws60r'])
    nxt = np.full(n, -1, int)
    nxt_i, j = -1, len(ev) - 1
    for t in range(n - 1, -1, -1):
        nxt[t] = nxt_i
        while j >= 0 and ev[j][0] == t:
            nxt_i = j
            j -= 1
    d['nxt'] = nxt
    # the last event before or at each row (index into ev, -1 none) - for context reads only
    prv = np.full(n, -1, int)
    j = -1
    for t in range(n):
        while j + 1 < len(ev) and ev[j + 1][0] <= t:
            j += 1
        prv[t] = j
    d['prv'] = prv
    _C[which] = d
    return d


def score(d, preds):
    ev, nxt, ts_ms, w0 = d['ev'], d['nxt'], d['ts_ms'], d['w0']
    P = C = op = 0
    per_day = {dd: [0, 0] for dd in DAYS}
    by_kind = {'over77': [0, 0], 'under23': [0, 0]}
    earliest, leads_all, rows, ok = {}, [], [], []
    seen = set()
    for k, kind in preds:
        if k < w0 or (k, kind) in seen:
            continue
        seen.add((k, kind))
        j = nxt[k]
        if j < 0:
            op += 1
            continue
        P += 1
        dd = str(d['date'][k])
        per_day[dd][1] += 1
        by_kind[kind][1] += 1
        good = ev[j][1] == kind
        rows.append(k); ok.append(good)
        if good:
            C += 1; per_day[dd][0] += 1; by_kind[kind][0] += 1
            lead = (ts_ms[ev[j][0]] - ts_ms[k]) / 60000.0
            leads_all.append(lead)
            if j not in earliest or lead > earliest[j]:
                earliest[j] = lead
    el = list(earliest.values())
    return {'events': len(ev), 'events_predicted': len(earliest), 'predictions': P, 'correct': C,
            'precision': round(C / P, 3) if P else None,
            'median_lead_min': float(np.median(el)) if el else None,
            'median_lead_correct_min': float(np.median(leads_all)) if leads_all else None,
            'per_day': per_day, 'by_kind': by_kind, 'open': op, 'days_held': None,
            'pred_events': [int(j) for j in sorted(earliest)], 'leads': {int(j): earliest[j] for j in earliest},
            '_rows': rows, '_ok': ok}


def base_level(d, b, r):
    """the base rate at ws60r's level, weighted by the idea's predictions (D.base_at_level)"""
    if not r['_rows'] or not b['_rows']:
        return None, {1: (0, 0), 0: (0, 0)}
    rate, per = D.base_at_level(d, b['_rows'], b['_ok'], r['_rows'])
    return (None if rate != rate else round(float(rate), 3)), per


def days_held(r, base_prec):
    if base_prec is None:
        return 0
    return sum(1 for c, p in r['per_day'].values() if p and c / p > base_prec)


def fmt(r, bl=None):
    pd_ = ' '.join('%s:%d/%d' % (k[-2:], c, p) for k, (c, p) in r['per_day'].items())
    bk = r['by_kind']
    s = ('P=%d C=%d prec=%s ev=%d/%d lead=%s held=%s | O %d/%d U %d/%d | %s' %
         (r['predictions'], r['correct'], r['precision'], r['events_predicted'], r['events'], r['median_lead_min'],
          r['days_held'], bk['over77'][0], bk['over77'][1], bk['under23'][0], bk['under23'][1], pd_))
    if bl is not None:
        s += ' | base@lvl=%s (>50 %d/%d, <=50 %d/%d)' % (bl[0], bl[1][1][0], bl[1][1][1], bl[1][0][0], bl[1][0][1])
    return s


def run(name, fn_preds, fn_base, verbose=True):
    out = {}
    for w in ('1min', '3min'):
        d = load(w)
        r = score(d, fn_preds(d))
        b = score(d, fn_base(d))
        bl = base_level(d, b, r)
        b['precision_at_level'] = bl[0]
        b['at_level'] = {'above50': [int(v) for v in bl[1][1]], 'below50': [int(v) for v in bl[1][0]]}
        r['days_held'] = days_held(r, bl[0])
        out[w] = {'res': r, 'base': b}
        if verbose:
            print('%s %s RES  %s' % (name, w, fmt(r, bl)))
            print('%s %s BASE P=%d C=%d raw=%s' % (name, w, b['predictions'], b['correct'], b['precision']))
    return out


KEYS = ('events', 'events_predicted', 'predictions', 'correct', 'precision', 'median_lead_min',
        'median_lead_correct_min', 'per_day', 'by_kind', 'open', 'days_held', 'pred_events')


def slim(r):
    return {k: r[k] for k in KEYS if k in r}


def slim_base(b):
    s = {k: b[k] for k in ('predictions', 'correct', 'precision', 'per_day', 'by_kind')}
    s['precision_raw'] = s.pop('precision')
    s['precision'] = b['precision_at_level']
    s['at_level'] = b['at_level']
    return s


def yes_std(out, dprec=0.10, min_days=5, min_ev=9):
    for w in ('1min', '3min'):
        r, b = out[w]['res'], out[w]['base']
        if r['precision'] is None or b['precision_at_level'] is None:
            return False
        if not (r['precision'] >= b['precision_at_level'] + dprec and r['days_held'] >= min_days and
                r['events_predicted'] >= min_ev):
            return False
    return True


STD_YES = ('on BOTH tables (50-crossed events, 17 each): precision >= base at ws60r level + 0.10, AND days_held >= 5 '
           'of 7 (a day holds when it has predictions and its precision beats that base), AND events_predicted >= 9 '
           'of 17')
