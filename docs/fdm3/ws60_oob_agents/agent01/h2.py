"""agent01 helper, sitting 2 - the HIS 1129 rules: events = D.events(d) ('50-crossed'), base taken at ws60r's level.

It reuses h.py's extremum finders (h.extrema, h.last_ext, h.confluence ...). h.py stays as it was so ledger entries 1-25
(every-cross) can be reproduced; h2.run writes entries 26+ with "events_rule": "50-crossed".

Scoring (every idea from 26 on):
  - a prediction is (row T where it is KNOWN, kind). A trough predicts 'over77', a peak predicts 'under23'.
  - it lasts until the next ws60r-to-oob: CORRECT when the first event with row > T is its kind.
  - scored only when T is in the window and a next event exists.
  - lead = event ts_utc - T in minutes; median_lead_min = median over the events predicted of the EARLIEST correct
    prediction's lead.
  - stable lead (my addition, printed beside it): for each event, the earliest prediction from which EVERY prediction of
    the idea up to the event is the event's kind. An event whose last prediction is wrong has no stable lead.
  - first-in-gap: for each event, is the idea's FIRST prediction after the event before it the right kind.
  - base (HIS 1129): the same kind of extremum of the trigger line without the idea's condition, split by ws60r above /
    below 50 at the known row (D.level), weighted by the idea's own predictions in each cell. I take the cells per
    predicted kind as well (trough cells for trough predictions, peak cells for peak predictions), each via
    D.base_at_level.
  - day held: that day's precision > that day's base, the base cells taken from that day's base rows (a cell the day has
    no base row in takes the week's cell). A day with no prediction does not hold.
"""
import json
import os
import sys

import numpy as np

import h

sys.path.insert(0, os.path.dirname(h.DIR))
import data as D  # noqa: E402

DIR = h.DIR
DAYS = h.DAYS
KINDS = ('over77', 'under23')
_C = {}


def load(k):
    if k in _C:
        return _C[k]
    d = dict(h.load(k))
    w = d['ws60r']
    last = {'over77': None, 'under23': None}
    ev = []
    for i in range(1, len(w)):
        if w[i - 1] <= 77 < w[i]:
            kd = 'over77'
        elif w[i - 1] >= 23 > w[i]:
            kd = 'under23'
        else:
            continue
        j = last[kd]
        last[kd] = i
        if j is not None and ((kd == 'over77' and not (w[j:i + 1] < 50).any()) or
                              (kd == 'under23' and not (w[j:i + 1] > 50).any())):
            continue
        ev.append((i, kd))
    ref = [(e['i'], e['kind']) for e in D.events(d)]
    assert [e for e in ev if d['in_window'][e[0]]] == ref, 'events differ from D.events'
    n = len(w)
    nxt = np.full(n, -1, int)
    lst = np.full(n, -1, int)
    j = 0
    for t in range(n):
        while j < len(ev) and ev[j][0] <= t:
            j += 1
        nxt[t] = j if j < len(ev) else -1
        lst[t] = j - 1
    d['ev_all'], d['ev'], d['nxt'], d['lst'] = ev, [e for e in ev if d['in_window'][e[0]]], nxt, lst
    _C[k] = d
    return d


def scored(d, preds):
    """dedupe + filter -> list of (t, kind, ok, q)."""
    out, seen = [], set()
    for t, kind in preds:
        if not d['in_window'][t] or d['nxt'][t] < 0 or (t, kind) in seen:
            continue
        seen.add((t, kind))
        q = d['nxt'][t]
        out.append((t, kind, d['ev_all'][q][1] == kind, q))
    out.sort()
    return out


def evaluate(d, preds):
    S = scored(d, preds)
    ev, ts = d['ev_all'], d['ts_ms']
    per_day = {x: [0, 0] for x in DAYS}
    for t, kind, ok, q in S:
        dd = str(d['date'][t])
        per_day[dd][1] += 1
        per_day[dd][0] += ok
    byq = {}
    for t, kind, ok, q in S:
        byq.setdefault(q, []).append((t, ok))
    lead, stable, first_ok, since = {}, {}, 0, []
    for q, L in byq.items():
        first_ok += L[0][1]
        oks = [t for t, ok in L if ok]
        if oks:
            lead[q] = (ts[ev[q][0]] - ts[oks[0]]) / 60000.0
            lq = d['lst'][oks[0]]
            if lq >= 0:
                since.append((ts[oks[0]] - ts[ev[lq][0]]) / 60000.0)
        if L[-1][1]:
            k = len(L) - 1
            while k > 0 and L[k - 1][1]:
                k -= 1
            stable[q] = (ts[ev[q][0]] - ts[L[k][0]]) / 60000.0
    P = len(S)
    C = sum(x[2] for x in S)
    RP = sum(1 for t, kind, ok, q in S if d['lst'][t] >= 0 and ev[d['lst'][t]][1] != kind)
    RC = sum(1 for t, kind, ok, q in S if ok and d['lst'][t] >= 0 and ev[d['lst'][t]][1] != kind)
    med = lambda v: float(np.median(list(v))) if len(v) else None  # noqa: E731
    return {'events': len(d['ev']), 'events_predicted': len(lead), 'predictions': P, 'correct': C,
            'precision': round(C / P, 3) if P else None, 'median_lead_min': med(lead.values()),
            'per_day': per_day,
            'gaps_with_prediction': len(byq), 'first_in_gap_correct': first_ok,
            'stable': {'events': len(stable), 'median_lead_min': med(stable.values())},
            'since_last_event_min': med(since),
            'rev': {'predictions': RP, 'correct': RC, 'precision': round(RC / RP, 3) if RP else None},
            '_S': S}


def _cells(d, S):
    c = {}
    for t, kind, ok, q in S:
        key = (kind, int(d['ws60r'][t] > 50))
        a = c.setdefault(key, [0, 0])
        a[0] += ok
        a[1] += 1
    return c


def base_level(d, s, b):
    """the HIS 1129 base: b's cells (kind x ws60r level) weighted by s's predictions; per kind via D.base_at_level."""
    SI, SB = s['_S'], b['_S']
    tot, n = 0.0, 0
    for kind in KINDS:
        ir = [t for t, k, o, q in SI if k == kind]
        if not ir:
            continue
        br = [t for t, k, o, q in SB if k == kind]
        bo = [o for t, k, o, q in SB if k == kind]
        r, per = D.base_at_level(d, br, bo, ir)
        if np.isnan(r):
            return None
        tot += r * len(ir)
        n += len(ir)
    wk = _cells(d, SB)
    day = {}
    for x in DAYS:
        Ix = [z for z in SI if str(d['date'][z[0]]) == x]
        Bx = _cells(d, [z for z in SB if str(d['date'][z[0]]) == x])
        num = 0.0
        for t, kind, ok, q in Ix:
            key = (kind, int(d['ws60r'][t] > 50))
            c = Bx.get(key) or wk.get(key)
            num += c[0] / c[1]
        day[x] = round(num / len(Ix), 3) if Ix else None
    lv = lambda L: [sum(wk.get((k, L), [0, 0])[0] for k in KINDS), sum(wk.get((k, L), [0, 0])[1] for k in KINDS)]  # noqa
    return {'rate': round(tot / n, 3) if n else None, 'predictions': b['predictions'], 'correct': b['correct'],
            'at_level': {'above50': lv(1), 'below50': lv(0)},
            'cells': {'%s_%s' % (k, 'above50' if L else 'below50'): wk.get((k, L), [0, 0]) for k in KINDS for L in (1, 0)},
            'per_day_rate': day}


def days_held(s, bl):
    n = 0
    for x in DAYS:
        c, p = s['per_day'][x]
        if p and bl['per_day_rate'][x] is not None and c / p > bl['per_day_rate'][x]:
            n += 1
    return n


def fmt(k, s, bl):
    return ('%-4s prec %d/%d=%s base %s | ev %d/%d lead %s | stable %d lead %s | 1st-in-gap %d/%d | since-last %s | '
            'held %d/7' % (k, s['correct'], s['predictions'], s['precision'], bl['rate'] if bl else None,
                           s['events_predicted'], s['events'], s['median_lead_min'], s['stable']['events'],
                           s['stable']['median_lead_min'], s['first_in_gap_correct'], s['gaps_with_prediction'],
                           s['since_last_event_min'], s['days_held']))


def score(pred_fn, base_fn, show_days=False, quiet=False):
    res = {}
    for k in ('1min', '3min'):
        d = load(k)
        s = evaluate(d, pred_fn(d))
        b = evaluate(d, base_fn(d))
        bl = base_level(d, s, b) if s['predictions'] else None
        s['days_held'] = days_held(s, bl) if bl else 0
        res[k] = (s, b, bl)
        if not quiet:
            print(fmt(k, s, bl))
            if show_days:
                print('     days', ' '.join('%s:%d/%d(b%s)' % (x, *s['per_day'][x], bl['per_day_rate'][x] if bl else '-')
                                            for x in DAYS))
    return res


def gain(res, k, b2=False):
    s, b, bl = res[k]
    if b2:
        bl = s.get('_b2')
    if not s['predictions'] or not bl or bl['rate'] is None:
        return -1
    return s['correct'] / s['predictions'] - bl['rate']


def std_yes(res, g=0.10, held=5, minp=10):
    return all(gain(res, k) >= g and res[k][0]['days_held'] >= held and res[k][0]['predictions'] >= minp for k in res)


def yes_b2(res, g=0.10, held=5, minp=10):
    """the default yes_if against base2 (precision >= base2 + g, held vs base2 >= held, >= minp predictions)."""
    return all(gain(res, k, True) >= g and days_held(res[k][0], res[k][0]['_b2']) >= held and
               res[k][0]['predictions'] >= minp for k in res)


def _clean(s):
    return {x: s[x] for x in s if not x.startswith('_')}


def _entry(res, n, idea, lines, extremum_rule, condition, yes_if, script, ok):
    return {'n': n, 'idea': idea, 'lines': lines, 'extremum_rule': extremum_rule, 'condition': condition,
            'yes_if': yes_if, 'events_rule': '50-crossed',
            'base': {k: res[k][2] for k in res},
            '1min': _clean(res['1min'][0]), '3min': _clean(res['3min'][0]),
            'result': 'yes' if ok else 'no', 'script': 'agent01/' + script, 'learned': ''}


def run(n, idea, lines, extremum_rule, condition, yes_if, script, pred_fn, base_fn, yes_fn=std_yes, show_days=False,
        path='ledger.jsonl', base2_fn=None, base2_name='base2'):
    res = score(pred_fn, base_fn, show_days)
    if base2_fn is not None:
        for k in res:
            d = load(k)
            s = res[k][0]
            b2 = evaluate(d, base2_fn(d))
            bl2 = base_level(d, s, b2) if s['predictions'] else None
            res[k][0]['_b2'] = bl2
            print('%-4s %s %s (%d/%d plain) held vs it %d/7' % (k, base2_name, bl2['rate'] if bl2 else None, b2['correct'],
                                                               b2['predictions'], days_held(s, bl2) if bl2 else 0))
    ok = bool(yes_fn(res))
    ent = _entry(res, n, idea, lines, extremum_rule, condition, yes_if, script, ok)
    if base2_fn is not None:
        ent[base2_name] = {k: res[k][0]['_b2'] for k in res}
    p = os.path.join(DIR, path)
    rows = [json.loads(r) for r in open(p) if r.strip()] if os.path.exists(p) else []
    rows = [r for r in rows if r['n'] != n] + [ent]
    rows.sort(key=lambda r: r['n'])
    with open(p, 'w') as f:
        for r in rows:
            f.write(json.dumps(r) + '\n')
    print('RESULT n=%s %s' % (n, ent['result']))
    return res


def set_learned(n, text, path='ledger.jsonl'):
    p = os.path.join(DIR, path)
    rows = [json.loads(r) for r in open(p) if r.strip()]
    for r in rows:
        if r['n'] == n:
            r['learned'] = text
    with open(p, 'w') as f:
        for r in rows:
            f.write(json.dumps(r) + '\n')


# ---- prediction builders -------------------------------------------------------------------------------------------
def far_half(d, preds):
    """keep a trough (-> over77) only while ws60r[T] < 50, a peak (-> under23) only while ws60r[T] > 50."""
    w = d['ws60r']
    return [(t, k) for t, k in preds if (k == 'over77' and w[t] < 50) or (k == 'under23' and w[t] > 50)]


def agree(d, trig, others, rule='xback', k=10.0):
    """trigger extremum of line trig; each line in others has its last extremum KNOWN at or before T of the same kind."""
    return h.confluence(d, trig, others, rule, k, need_beyond=False)


def ext_list(d, L, rule='xback', k=10.0):
    return h.extrema(d, L, rule, k)


def diag(k, preds, maxn=20):
    """short trace: wrong predictions grouped by next event, and events with no correct prediction."""
    d = load(k)
    s = evaluate(d, preds(d) if callable(preds) else preds)
    ev, ts = d['ev_all'], d['ts_utc']
    byq = {}
    for t, kind, ok, q in s['_S']:
        byq.setdefault(q, []).append((t, kind, ok))
    print('%s wrong, by the event they point at (last event before -> next event):' % k)
    for q, L in sorted(byq.items()):
        bad = [x for x in L if not x[2]]
        if bad:
            lq = d['lst'][bad[0][0]]
            print('  next %s %s | last %s | wrong %d of %d, first %s ws60r %.1f, last %s' % (
                ts[ev[q][0]], ev[q][1], ev[lq][1] if lq >= 0 else '-', len(bad), len(L), ts[bad[0][0]],
                d['ws60r'][bad[0][0]], ts[bad[-1][0]]))
    miss = [q for q in range(len(ev)) if d['in_window'][ev[q][0]] and not any(x[2] for x in byq.get(q, []))]
    print('  events with no correct prediction:', ', '.join('%s %s' % (ts[ev[q][0]], ev[q][1]) for q in miss))


def conf(d, trig, others, rule='xback', k=10.0, orule=None, filt=None):
    """trigger extremum e of trig; every line in others has its last extremum known at or before T of the same kind
    (others read with orule, default = rule). filt(d, e, T) -> bool is an extra condition. Returns (T, kind)."""
    A = h.extrema(d, trig, rule, k)
    O = [h.extrema(d, L, orule or rule, k) for L in others]
    out = []
    for e in A:
        T = e['known']
        if all((f := h.last_ext(B, T)) and f['kind'] == e['kind'] for B in O) and (filt is None or filt(d, e, T)):
            out.append((T, h.pk(e)))
    return out


def yes_beat(res, ref, minev):
    """default yes_if AND precision > ref[k] AND events_predicted >= minev on both tables."""
    return std_yes(res) and all(res[k][0]['precision'] > ref[k] and res[k][0]['events_predicted'] >= minev for k in res)


def yes_lead(res, minprec, ref_lead, minev):
    """default yes_if AND precision >= minprec AND median lead > ref_lead[k] AND events predicted >= minev, both tables."""
    return std_yes(res) and all(res[k][0]['precision'] >= minprec and res[k][0]['median_lead_min'] is not None and
                                res[k][0]['median_lead_min'] > ref_lead[k] and res[k][0]['events_predicted'] >= minev
                                for k in res)


def conf_mix(d, trig, others, trig_rule='xback', k=10.0, filt=None):
    """others = list of (line, rule). As conf, with a rule per agreeing line."""
    A = h.extrema(d, trig, trig_rule, k)
    O = [h.extrema(d, L, r, k) for L, r in others]
    out = []
    for e in A:
        T = e['known']
        if all((f := h.last_ext(B, T)) and f['kind'] == e['kind'] for B in O) and (filt is None or filt(d, e, T)):
            out.append((T, h.pk(e)))
    return out


def band(d, P):
    """keep a trough (-> over77) while 23 <= ws60r[T] < 50, a peak (-> under23) while 50 < ws60r[T] <= 77."""
    w = d['ws60r']
    return [(t, k) for t, k in P if (k == 'over77' and 23 <= w[t] < 50) or (k == 'under23' and 50 < w[t] <= 77)]


def w60_ext_row(d, T, kind):
    """row of ws60r's own 2 h lookback min (kind 'trough') / max ('peak') over [T-LB, T] (last row on ties)."""
    lo = max(T - d['LB'], 0)
    seg = d['ws60r'][lo:T + 1]
    v = seg.min() if kind == 'trough' else seg.max()
    return lo + int(np.flatnonzero(seg == v)[-1])
