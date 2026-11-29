"""agent01 helper - the six lines (from data.py, cached read-only in cache_*.npz), extremum finders, the scorer, the ledger.

Scoring (every idea uses it unless the idea says otherwise):
  - a prediction is (row T where it is KNOWN, predicted kind). A trough predicts 'over77', a peak predicts 'under23'.
  - "the prediction lasts until the next ws60r-to-oob": it is CORRECT when the first event with row > T is its kind.
  - only predictions with T in the window and with a next event are scored (after the last event = unresolved).
  - lead = event ts_utc - T, in minutes. median_lead_min = median over the events predicted of the EARLIEST correct
    prediction's lead (the earliest time the event became predictable).
  - rev = the predictions whose kind differs from the last event at or before T (the hard part: the event that starts a
    new run of events). run-start event = an event whose kind differs from the event before it.
  - day held = that day's precision > that day's base precision (a day with no prediction does not hold).
"""
import json
import os

import numpy as np

DIR = os.path.dirname(os.path.abspath(__file__))
LINES5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')
DAYS = ('09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04')
_C = {}


def load(k):
    if k in _C:
        return _C[k]
    z = np.load(os.path.join(DIR, 'cache_%s.npz' % k))
    d = {x: z[x] for x in z.files}
    d['k'] = k
    d['step'] = {'1min': 1, '3min': 3}[k]           # minutes per row
    d['LB'] = 120 // d['step']                       # the 2 hour lookback in rows
    w = d['ws60r']
    n = len(w)
    ev = []
    for i in range(1, n):
        if w[i - 1] <= 77 < w[i]:
            ev.append((i, 'over77'))
        elif w[i - 1] >= 23 > w[i]:
            ev.append((i, 'under23'))
    d['ev_all'] = ev                                                   # incl. the 2 h before the window
    d['ev'] = [e for e in ev if d['in_window'][e[0]]]
    nxt = np.full(n, -1, int)                                          # index into ev_all of the next event (row > t)
    lst = np.full(n, -1, int)                                          # index into ev_all of the last event (row <= t)
    j = 0
    for t in range(n):
        while j < len(ev) and ev[j][0] <= t:
            j += 1
        nxt[t] = j if j < len(ev) else -1
        lst[t] = j - 1
    d['nxt'], d['lst'] = nxt, lst
    d['runstart'] = [q > 0 and ev[q][1] != ev[q - 1][1] for q in range(len(ev))]
    _C[k] = d
    return d


def cross_state(x):
    """+1 after a cross over 50 (prev <= 50 < cur), -1 after a cross under 50 (prev >= 50 > cur); 0 before any."""
    s = np.zeros(len(x), int)
    cur = 0
    for t in range(1, len(x)):
        if x[t - 1] <= 50 < x[t]:
            cur = 1
        elif x[t - 1] >= 50 > x[t]:
            cur = -1
        s[t] = cur
    return s


def extrema(d, L, rule='xback', k=10.0, lb=None):
    """Peaks and troughs of line L. Returns list of dict(kind 'trough'|'peak', known row, at row, val).

    rule 'xback': after a cross under 50 the line must find a trough; the trough is KNOWN at the row the line crosses
       back over 50; it is the min over the 2 h lookback [T-LB, T], limited to rows after the last peak. Peak mirrored.
    rule 'turn': same search, but the trough is KNOWN at the first row (while below 50) where the line is >= the running
       min + k, or at the cross back over 50, whichever comes first. One trough per below-50 stretch.
    rule 'lb2h': as xback, but the min is over the whole 2 h lookback [T-LB, T] (not limited to rows after the last
       peak); a jagged re-cross whose 2 h min is the same row as the last trough is not a new trough.
    A new extremum must sit on a new row (an argmin equal to the last trough's row is not new).
    """
    x = d[L]
    lb = d['LB'] if lb is None else lb
    n = len(x)
    out = []
    state = 0
    last_row = {'trough': -10 ** 9, 'peak': -10 ** 9}
    done = False                          # extremum already known in this stretch ('turn')
    for t in range(1, n):
        new = 0
        if x[t - 1] <= 50 < x[t] and state != 1:
            new = 1
        elif x[t - 1] >= 50 > x[t] and state != -1:
            new = -1
        if new:
            if state != 0 and not done:   # stretch ends: the extremum is known now
                _emit(out, x, t, lb, state, last_row, free=(rule == 'lb2h'))
            state, done = new, False
            continue
        if rule == 'turn' and state != 0 and not done:
            lo = max(t - lb, last_row['peak' if state == -1 else 'trough'] + 1, 0)
            seg = x[lo:t + 1]
            if state == -1 and x[t] >= seg.min() + k:
                done = _emit(out, x, t, lb, state, last_row)
            elif state == 1 and x[t] <= seg.max() - k:
                done = _emit(out, x, t, lb, state, last_row)
    return out


def _emit(out, x, t, lb, state, last_row, free=False):
    kind = 'trough' if state == -1 else 'peak'
    opp = 'peak' if kind == 'trough' else 'trough'
    lo = max(t - lb, 0) if free else max(t - lb, last_row[opp] + 1, 0)
    seg = x[lo:t + 1]
    j = lo + int(np.argmin(seg) if kind == 'trough' else np.argmax(seg))
    if j == last_row[kind]:
        return False
    last_row[kind] = j
    out.append({'kind': kind, 'known': t, 'at': j, 'val': float(x[j])})
    return True


def pk(e):
    return 'over77' if e['kind'] == 'trough' else 'under23'


def evaluate(d, preds):
    """preds: iterable of (known_row, predicted_kind). Returns the stats dict (see module doc)."""
    ev = d['ev_all']
    win = d['in_window']
    per_day = {x: [0, 0] for x in DAYS}
    P = C = RP = RC = 0
    best = {}                                            # ev index -> earliest correct known row
    seen = set()
    for t, kind in preds:
        if not win[t] or d['nxt'][t] < 0 or (t, kind) in seen:
            continue
        seen.add((t, kind))
        q = d['nxt'][t]
        ok = ev[q][1] == kind
        P += 1; C += ok
        dd = str(d['date'][t]); per_day[dd][1] += 1; per_day[dd][0] += ok
        lq = d['lst'][t]
        if lq >= 0 and ev[lq][1] != kind:
            RP += 1; RC += ok
        if ok and (q not in best or t < best[q]):
            best[q] = t
    ts = d['ts_ms']
    leads = {q: (ts[ev[q][0]] - ts[t]) / 60000.0 for q, t in best.items()}
    rs = [q for q in leads if d['runstart'][q]]
    nev = len(d['ev'])
    nrs = sum(1 for q in range(len(ev)) if win[ev[q][0]] and d['runstart'][q])
    return {'events': nev, 'events_predicted': len(leads), 'predictions': P, 'correct': C,
            'precision': round(C / P, 3) if P else None,
            'median_lead_min': float(np.median(list(leads.values()))) if leads else None,
            'per_day': per_day,
            'rev': {'predictions': RP, 'correct': RC, 'precision': round(RC / RP, 3) if RP else None},
            'runstart': {'events': nrs, 'events_predicted': len(rs),
                         'median_lead_min': float(np.median([leads[q] for q in rs])) if rs else None}}


def days_held(s, b):
    n = 0
    for x in DAYS:
        c, p = s['per_day'][x]
        bc, bp = b['per_day'][x]
        if p and bp and c / p > bc / bp:
            n += 1
    return n


def line(tag, s, b=None):
    pr = '%d/%d=%s' % (s['correct'], s['predictions'], s['precision'])
    rv = '%d/%d=%s' % (s['rev']['correct'], s['rev']['predictions'], s['rev']['precision'])
    txt = '%-5s %-6s prec %-16s rev %-14s ev %d/%d lead %s | runstart %d/%d lead %s' % (
        d_k(s), tag, pr, rv, s['events_predicted'], s['events'], s['median_lead_min'],
        s['runstart']['events_predicted'], s['runstart']['events'], s['runstart']['median_lead_min'])
    if b is not None:
        txt += ' | held %d/7' % days_held(s, b)
    return txt


def d_k(s):
    return s.get('_k', '')


def run(n, idea, lines, extremum_rule, condition, yes_if, script, pred_fn, base_fn, yes_fn, show_days=False):
    """pred_fn(d) / base_fn(d) -> list of (known_row, kind). yes_fn(res) -> bool, res = {'1min': (s, b), '3min': ...}."""
    res = {}
    for k in ('1min', '3min'):
        d = load(k)
        s = evaluate(d, pred_fn(d)); s['_k'] = k
        b = evaluate(d, base_fn(d)); b['_k'] = k
        s['days_held'] = days_held(s, b)
        res[k] = (s, b)
        print(line('idea', s, b))
        print(line('base', b))
        if show_days:
            print('      days idea', ' '.join('%s:%d/%d' % (x, *s['per_day'][x]) for x in DAYS))
            print('      days base', ' '.join('%s:%d/%d' % (x, *b['per_day'][x]) for x in DAYS))
    ok = bool(yes_fn(res))
    ent = {'n': n, 'idea': idea, 'lines': lines, 'extremum_rule': extremum_rule, 'condition': condition,
           'yes_if': yes_if, 'base': {k: _clean(res[k][1]) for k in res},
           '1min': _clean(res['1min'][0]), '3min': _clean(res['3min'][0]),
           'result': 'yes' if ok else 'no', 'script': 'agent01/' + script, 'learned': ''}
    path = os.path.join(DIR, 'ledger.jsonl')
    rows = []
    if os.path.exists(path):
        rows = [json.loads(r) for r in open(path) if r.strip()]
    rows = [r for r in rows if r['n'] != n] + [ent]
    rows.sort(key=lambda r: r['n'])
    with open(path, 'w') as f:
        for r in rows:
            f.write(json.dumps(r) + '\n')
    print('RESULT n=%d %s' % (n, ent['result']))
    return res


def _clean(s):
    return {x: s[x] for x in s if x != '_k'}


def set_learned(n, text):
    path = os.path.join(DIR, 'ledger.jsonl')
    rows = [json.loads(r) for r in open(path) if r.strip()]
    for r in rows:
        if r['n'] == n:
            r['learned'] = text
    with open(path, 'w') as f:
        for r in rows:
            f.write(json.dumps(r) + '\n')


def prec_gain(res, k):
    s, b = res[k]
    if not s['predictions'] or not b['predictions']:
        return -1
    return s['correct'] / s['predictions'] - b['correct'] / b['predictions']


def std_yes(res, gain=0.10, held=5, minp=10):
    """the default yes_if: on BOTH tables precision >= base + gain, held on >= held of 7 days, >= minp predictions."""
    return all(prec_gain(res, k) >= gain and res[k][0]['days_held'] >= held and res[k][0]['predictions'] >= minp
               for k in res)


def last_ext(E, T):
    """the last extremum in list E (sorted by known) KNOWN at or before row T, or None."""
    import bisect
    ks = [e['known'] for e in E]
    i = bisect.bisect_right(ks, T) - 1
    return E[i] if i >= 0 else None


def beyond60(d, e):
    """trough below ws60r on its own row / peak above ws60r on its own row."""
    w = d['ws60r'][e['at']]
    return e['val'] < w if e['kind'] == 'trough' else e['val'] > w


def confluence(d, trig, others, rule='xback', k=10.0, need_beyond=True):
    """trigger extremum of line trig beyond ws60r; each line in others has its last known extremum of the same kind,
    beyond ws60r on its own row. Returns preds (known row, kind)."""
    A = extrema(d, trig, rule, k)
    O = [extrema(d, L, rule, k) for L in others]
    out = []
    for e in A:
        if need_beyond and not beyond60(d, e):
            continue
        ok = True
        for B in O:
            f = last_ext(B, e['known'])
            if not (f and f['kind'] == e['kind'] and (beyond60(d, f) or not need_beyond)):
                ok = False
                break
        if ok:
            out.append((e['known'], pk(e)))
    return out


def allext(d, L, rule='xback', k=10.0):
    return [(e['known'], pk(e)) for e in extrema(d, L, rule, k)]


def rev_only(d, preds):
    """keep predictions whose kind differs from the last ws60r-to-oob at or before the known row (known at T)."""
    ev = d['ev_all']
    return [(t, k) for t, k in preds if d['lst'][t] >= 0 and ev[d['lst'][t]][1] != k]
