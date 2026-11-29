"""agent04 helper: the six lines (read only, via ../data.py, cached in the scratchpad), the extremum rules, the scoring.

SCORING (fixed for every idea in this ledger, stated here once and in every entry):
  - a prediction = (row k where it is KNOWN, kind). A trough predicts 'over77', a peak predicts 'under23' (his rule).
  - the prediction lasts until the next ws60r-to-oob (the first event at a row > k). It is correct if that next
    event is the predicted kind. A prediction with no event after it on the tape is 'unresolved' and left out of
    correct / predictions (counted on its own).
  - only predictions known at rows inside the window (2026-09-28 00:00:00 on) count.
  - an event is predicted if at least one correct prediction has it as its next event; its lead = event ts_utc minus
    the EARLIEST such prediction's ts_utc (minutes).
  - 'fresh' events = events whose kind differs from the event before it (the first event in the window counts as
    fresh); the rest are re-crosses of the same side. Reported as a sub-count.
  - per day = by the date of the prediction's known row. A day holds if that day's precision is above the base
    precision of that day (or equal when the base is 1.0); a day with no prediction does not hold.
"""
import json
import os
import pickle
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
SCR = '/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad/'
LINES5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')
STEP = {'1min': 1, '3min': 3}
DAYS = ('09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04')


def load(k):
    p = SCR + 'a04_%s.pkl' % k
    if os.path.exists(p):
        return pickle.load(open(p, 'rb'))
    import data as D
    d = D.load(k)
    ev = D.events(d)
    os.makedirs(SCR, exist_ok=True)
    pickle.dump((d, ev), open(p, 'wb'))
    return d, ev


def L2h(k):
    """rows in the 2 hour lookback (rows k-L .. k)."""
    return 120 // STEP[k]


# ---------------------------------------------------------------- extremum rules
def ext_A(x, L):
    """Rule A. At each cross over 50 (x[i-1] <= 50 < x[i]) the trough = the lowest row of x over rows i-L .. i (the
    2 hour lookback); known at row i. At each cross under 50 (x[i-1] >= 50 > x[i]) the peak = the highest row over
    i-L .. i; known at row i. A trough (peak) whose row is the same row as the last trough (peak) found is not new
    and is skipped. Returns list of dicts: t ('T'/'P'), pos (row of the extremum), v (its value), k (known row)."""
    out, lastT, lastP = [], -1, -1
    for i in range(1, len(x)):
        lo = max(0, i - L)
        if x[i - 1] <= 50 < x[i]:
            p = lo + int(np.argmin(x[lo:i + 1]))
            if p != lastT:
                out.append({'t': 'T', 'pos': p, 'v': float(x[p]), 'k': i}); lastT = p
        elif x[i - 1] >= 50 > x[i]:
            p = lo + int(np.argmax(x[lo:i + 1]))
            if p != lastP:
                out.append({'t': 'P', 'pos': p, 'v': float(x[p]), 'k': i}); lastP = p
    return out


def ext_B(x, L, delta):
    """Rule B. A cross under 50 (x[i-1] >= 50 > x[i]) opens a trough search. From that row on, the candidate trough
    is the lowest row over the 2 hour lookback (rows T-L .. T), and only rows after the last peak's row. The trough
    is known at the first row T where x[T] >= candidate + delta (or at the cross back over 50 if that comes first).
    The search then closes; the next cross over 50 opens a peak search (mirror: x[T] <= candidate - delta)."""
    out, mode, lastpos = [], None, -1
    for i in range(1, len(x)):
        if x[i - 1] >= 50 > x[i]:
            mode = 'T'
        elif x[i - 1] <= 50 < x[i]:
            if mode == 'T':           # cross back over 50 before the rise: known here (Rule A fallback)
                lo = max(0, i - L, lastpos + 1)
                p = lo + int(np.argmin(x[lo:i + 1]))
                out.append({'t': 'T', 'pos': p, 'v': float(x[p]), 'k': i}); lastpos = p
            mode = 'P'
            continue
        if mode is None:
            continue
        lo = max(0, i - L, lastpos + 1)
        if mode == 'T':
            p = lo + int(np.argmin(x[lo:i + 1]))
            if x[i] >= x[p] + delta:
                out.append({'t': 'T', 'pos': p, 'v': float(x[p]), 'k': i}); lastpos = p; mode = 'Tdone'
        elif mode == 'P':
            p = lo + int(np.argmax(x[lo:i + 1]))
            if x[i] <= x[p] - delta:
                out.append({'t': 'P', 'pos': p, 'v': float(x[p]), 'k': i}); lastpos = p; mode = 'Pdone'
    return out


def ext_C(x, L):
    """Rule C. Rule A, but a trough that went under 23 is known earlier: after a cross under 50, the first row where
    the line crosses back over 23 (prev <= 23 < this row) after being under 23. The trough = the lowest row over the
    2 hour lookback (rows T-2h .. T) and after the last peak's row. Mirror for peaks with 77. If the line gets back to
    50 first, it is known at the cross of 50 (Rule A). One trough per cross under 50, one peak per cross over 50."""
    out, mode, lastpos = [], None, -1
    for i in range(1, len(x)):
        lo = max(0, i - L, lastpos + 1)
        if x[i - 1] <= 50 < x[i]:
            if mode == 'T':
                p = lo + int(np.argmin(x[lo:i + 1]))
                out.append({'t': 'T', 'pos': p, 'v': float(x[p]), 'k': i}); lastpos = p
            mode = 'P'
            continue
        if x[i - 1] >= 50 > x[i]:
            if mode == 'P':
                p = lo + int(np.argmax(x[lo:i + 1]))
                out.append({'t': 'P', 'pos': p, 'v': float(x[p]), 'k': i}); lastpos = p
            mode = 'T'
            continue
        if mode == 'T' and x[i - 1] <= 23 < x[i]:
            p = lo + int(np.argmin(x[lo:i + 1]))
            out.append({'t': 'T', 'pos': p, 'v': float(x[p]), 'k': i}); lastpos = p; mode = 'Tdone'
        elif mode == 'P' and x[i - 1] >= 77 > x[i]:
            p = lo + int(np.argmax(x[lo:i + 1]))
            out.append({'t': 'P', 'pos': p, 'v': float(x[p]), 'k': i}); lastpos = p; mode = 'Pdone'
    return out


def last_ext_at(ext, k, t):
    """the last extremum of type t ('T'/'P') known at or before row k, or None."""
    best = None
    for e in ext:
        if e['k'] > k:
            break
        if e['t'] == t:
            best = e
    return best


def index_known(ext):
    """arrays to query 'last extremum known at or before row k' fast."""
    ks = np.array([e['k'] for e in ext], int)
    return ks


def last_of(ext, ks, k, t):
    j = int(np.searchsorted(ks, k, side='right')) - 1
    while j >= 0:
        if ext[j]['t'] == t:
            return ext[j]
        j -= 1
    return None


# ---------------------------------------------------------------- scoring
def score(d, ev, preds, k):
    """preds: list of (row, kind). Returns the summary dict for one table."""
    step = STEP[k]
    evi = np.array([e['i'] for e in ev], int)
    evk = [e['kind'] for e in ev]
    fresh = [j == 0 or evk[j] != evk[j - 1] for j in range(len(ev))]
    iw = d['in_window']
    per_day = {dd: [0, 0] for dd in DAYS}
    C = P = U = 0
    first = {}
    for (r, kind) in sorted(preds):
        if not iw[r]:
            continue
        j = int(np.searchsorted(evi, r, side='right'))
        if j >= len(evi):
            U += 1
            continue
        P += 1
        ok = evk[j] == kind
        dd = d['date'][r]
        per_day[dd][1] += 1
        if ok:
            C += 1
            per_day[dd][0] += 1
            if j not in first:
                first[j] = r
    leads = {j: (evi[j] - r) * step for j, r in first.items()}
    fl = [leads[j] for j in leads if fresh[j]]
    return {'events': len(ev), 'events_predicted': len(first), 'predictions': P, 'correct': C,
            'precision': round(C / P, 4) if P else None,
            'median_lead_min': float(np.median(list(leads.values()))) if leads else None,
            'unresolved': U, 'per_day': per_day,
            'fresh': {'events': int(sum(fresh)), 'predicted': len(fl),
                      'median_lead_min': float(np.median(fl)) if fl else None},
            'over77': {'ev': evk.count('over77'), 'pred': sum(1 for j in first if evk[j] == 'over77')},
            'under23': {'ev': evk.count('under23'), 'pred': sum(1 for j in first if evk[j] == 'under23')}}


def held(res, base):
    n = 0
    for dd in DAYS:
        c, p = res['per_day'][dd]
        bc, bp = base['per_day'][dd]
        if p == 0 or bp == 0:
            continue
        pr, bpr = c / p, bc / bp
        if pr > bpr or (bpr == 1.0 and pr == 1.0):
            n += 1
    return n


def judge(res, base, Y):
    """Y: dict of thresholds set before the run. Every key that is not None must pass on this table."""
    ok = True
    if res['precision'] is None:
        return False
    if Y.get('min_prec') is not None and res['precision'] < Y['min_prec']:
        ok = False
    if Y.get('min_lift') is not None and (base['precision'] is None or res['precision'] < base['precision'] + Y['min_lift']):
        ok = False
    if Y.get('min_days') is not None and held(res, base) < Y['min_days']:
        ok = False
    if Y.get('min_cov') is not None and res['events_predicted'] < Y['min_cov'] * res['events']:
        ok = False
    if Y.get('min_fresh') is not None and res['fresh']['predicted'] < Y['min_fresh']:
        ok = False
    if Y.get('min_lead') is not None and (res['median_lead_min'] is None or res['median_lead_min'] < Y['min_lead']):
        ok = False
    if Y.get('min_fresh_lead') is not None and (res['fresh']['median_lead_min'] is None or res['fresh']['median_lead_min'] < Y['min_fresh_lead']):
        ok = False
    if Y.get('min_lead_vs_base') is not None and (res['median_lead_min'] is None or base['median_lead_min'] is None
                                                  or res['median_lead_min'] < base['median_lead_min'] * Y['min_lead_vs_base']):
        ok = False
    return ok


def line(tag, r, b):
    def f(x):
        return '-' if x is None else ('%.3f' % x if isinstance(x, float) and x < 1.5 else str(x))
    return ('%s evPred %d/%d C/P %d/%d=%s | base %d/%d=%s | lead med %s (base %s) | fresh %d/%d lead %s | held %d/7 | '
            'o77 %d/%d u23 %d/%d | days %s' % (
                tag, r['events_predicted'], r['events'], r['correct'], r['predictions'],
                f(r['precision']), b['correct'], b['predictions'], f(b['precision']), f(r['median_lead_min']),
                f(b['median_lead_min']), r['fresh']['predicted'], r['fresh']['events'], f(r['fresh']['median_lead_min']),
                held(r, b), r['over77']['pred'], r['over77']['ev'], r['under23']['pred'], r['under23']['ev'],
                ' '.join('%d/%d' % tuple(r['per_day'][dd]) for dd in DAYS)))


def run(n, idea, lines, extremum_rule, condition, yes_if_text, Y, make, learned_fn=None, write=True):
    """make(d, k) -> (preds, base_preds). Runs both tables, judges with Y, appends the ledger entry."""
    entry = {'n': n, 'idea': idea, 'lines': lines, 'extremum_rule': extremum_rule, 'condition': condition,
             'yes_if': yes_if_text, 'base': {}, 'script': 'agent04/ideas.py %d' % n}
    verdict = True
    for k in ('1min', '3min'):
        d, ev = load(k)
        preds, bpreds = make(d, k)
        r, b = score(d, ev, preds, k), score(d, ev, bpreds, k)
        r['days_held'] = held(r, b)
        entry[k] = r
        entry['base'][k] = b
        v = judge(r, b, Y.get(k, Y) if isinstance(Y.get(k), dict) else Y)
        verdict = verdict and v
        print(line(k, r, b), '->', 'pass' if v else 'fail')
    entry['result'] = 'yes' if verdict else 'no'
    entry['learned'] = ''
    print('RESULT', entry['result'])
    if write:
        p = os.path.join(HERE, 'ledger.jsonl')
        rows = [json.loads(s) for s in open(p)] if os.path.exists(p) else []
        rows = [x for x in rows if x['n'] != n]
        rows.append(entry)
        rows.sort(key=lambda x: x['n'])
        with open(p, 'w') as fh:
            for x in rows:
                fh.write(json.dumps(x) + '\n')
    return entry


def set_learned(n, text):
    p = os.path.join(HERE, 'ledger.jsonl')
    rows = [json.loads(s) for s in open(p)]
    for x in rows:
        if x['n'] == n:
            x['learned'] = text
    with open(p, 'w') as fh:
        for x in rows:
            fh.write(json.dumps(x) + '\n')


# ================================================================ SITTING 2 (from ledger entry 26 on)
# data.py moved its default between sitting 1 and sitting 2 (HIS 1129 "yes thanks, apply the changes"): a cross is a
# ws60r-to-oob only when ws60r has crossed 50 since the last cross of the same kind -> 17 events on each table (9 over77,
# 8 under23). Entries 1-25 were scored on the earlier every-cross list (72 / 56) and carry event_rule 'every-cross'.
# Entries 26+ use the data.py default ('50-crossed'). HIS 1129: the base rate is taken at the same ws60r level
# (data.base_at_level): that level-matched base is printed beside the plain base and is the base every S2 yes_if uses.
#
# S2 SCORING (entries 26+):
#   - a prediction = (row k where it is KNOWN, kind[, horizon row h]). Trough -> 'over77', peak -> 'under23'.
#   - without h: correct if the next ws60r-to-oob after row k is the predicted kind (as sitting 1). No event after it on
#     the tape -> unresolved, left out.
#   - with h (an idea that states its own horizon): correct if the next event is the predicted kind AND its row <= h.
#     h None = the horizon is not reached on the tape: unresolved if no event follows, else read as without h.
#   - events_predicted / median_lead_min: as sitting 1 (lead from the EARLIEST correct prediction of that event).
#   - 'called' (new in S2): for each event, the predictions whose next event it is, in row order; the run of correct
#     predictions at the END of that list (after the last wrong one). If the run is not empty the event is called, and
#     its called lead = event ts_utc minus the first row of that run. This is the time from which every prediction up
#     to the event pointed at it ("the earliest time it becomes predictable").
#   - per day by the prediction's known date; a day holds if its precision > that day's level-matched base.
def load2(k):
    import data as D
    d, _ = load(k)
    return d, D.events(d)


def _resolve(d, evi, evk, p):
    r, kind = p[0], p[1]
    h = p[2] if len(p) > 2 else None
    j = int(np.searchsorted(evi, r, side='right'))
    if j >= len(evi):
        return None, j
    if h is not None and evi[j] > h:
        return False, j
    return evk[j] == kind, j


def score2(d, ev, preds, k):
    step = STEP[k]
    evi = np.array([e['i'] for e in ev], int)
    evk = [e['kind'] for e in ev]
    fresh = [j == 0 or evk[j] != evk[j - 1] for j in range(len(ev))]
    iw = d['in_window']
    rows, oks, js = [], [], []
    for p in sorted(preds, key=lambda q: q[0]):
        if not iw[p[0]]:
            continue
        ok, j = _resolve(d, evi, evk, p)
        if ok is None:
            continue
        rows.append(p[0]); oks.append(bool(ok)); js.append(j)
    per_day = {dd: [0, 0] for dd in DAYS}
    first, byev = {}, {}
    for r, ok, j in zip(rows, oks, js):
        dd = d['date'][r]
        per_day[dd][1] += 1
        byev.setdefault(j, []).append((r, ok))
        if ok:
            per_day[dd][0] += 1
            if j not in first:
                first[j] = r
    called = {}
    for j, lst in byev.items():
        run = None
        for r, ok in lst:
            if ok and run is None:
                run = r
            elif not ok:
                run = None
        if run is not None:
            called[j] = (evi[j] - run) * step
    leads = {j: (evi[j] - r) * step for j, r in first.items()}
    C, P = sum(oks), len(oks)
    return {'events': len(ev), 'events_predicted': len(first), 'predictions': P, 'correct': C,
            'precision': round(C / P, 4) if P else None,
            'median_lead_min': float(np.median(list(leads.values()))) if leads else None,
            'called': {'events': len(called), 'median_lead_min': float(np.median(list(called.values()))) if called else None,
                       'min_lead_min': float(min(called.values())) if called else None},
            'per_day': per_day,
            'fresh': {'events': int(sum(fresh)), 'predicted': sum(1 for j in first if fresh[j])},
            'over77': {'ev': evk.count('over77'), 'pred': sum(1 for j in first if evk[j] == 'over77'),
                       'called': sum(1 for j in called if evk[j] == 'over77')},
            'under23': {'ev': evk.count('under23'), 'pred': sum(1 for j in first if evk[j] == 'under23'),
                        'called': sum(1 for j in called if evk[j] == 'under23')},
            'per_event': {evk[j][0] + d['ts_utc'][evi[j]][5:16]: [leads.get(j), called.get(j)] for j in range(len(ev))},
            '_rows': rows, '_oks': oks}


def level_base(d, b, r, day=None):
    """HIS 1129 base at the same ws60r level: base precision weighted by the idea's rows above / not above 50."""
    import data as D
    br, bo, ir = b['_rows'], b['_oks'], r['_rows']
    if day is not None:
        m = [d['date'][x] == day for x in br]; br = [x for x, f in zip(br, m) if f]; bo = [x for x, f in zip(bo, m) if f]
        ir = [x for x in ir if d['date'][x] == day]
    if not ir or not br:
        return None, {}
    rate, per = D.base_at_level(d, br, bo, ir)
    return (None if rate != rate else round(float(rate), 4)), {int(a): list(v) for a, v in per.items()}


def held2(d, r, b):
    n = 0
    for dd in DAYS:
        c, p = r['per_day'][dd]
        if p == 0:
            continue
        lb, _ = level_base(d, b, r, dd)
        if lb is None:
            continue
        if c / p > lb or (lb == 1.0 and c == p):
            n += 1
    return n


def judge2(r, Y):
    """Y keys (None = not used): min_prec, min_lift (over the level-matched base), min_days, min_called (events called),
    min_called_lead (median called lead, min), min_cov (events predicted / events), min_pred (predictions)."""
    if r['precision'] is None:
        return False
    ok = True
    if Y.get('min_prec') is not None and r['precision'] < Y['min_prec']: ok = False
    if Y.get('min_lift') is not None and (r['level_base'] is None or r['precision'] < r['level_base'] + Y['min_lift']): ok = False
    if Y.get('min_days') is not None and r['days_held'] < Y['min_days']: ok = False
    if Y.get('min_called') is not None and r['called']['events'] < Y['min_called']: ok = False
    if Y.get('min_called_lead') is not None and (r['called']['median_lead_min'] is None or
                                                 r['called']['median_lead_min'] < Y['min_called_lead']): ok = False
    if Y.get('min_cov') is not None and r['events_predicted'] < Y['min_cov'] * r['events']: ok = False
    if Y.get('min_pred') is not None and r['predictions'] < Y['min_pred']: ok = False
    return ok


def line2(tag, r, b):
    f = lambda x: '-' if x is None else ('%.3f' % x if isinstance(x, float) and x <= 1.0 else str(x))
    return ('%s C/P %d/%d=%s | base %d/%d=%s lvl %s | evPred %d/%d lead %s | called %d/%d lead %s | held %d/7 | '
            'days %s' % (tag, r['correct'], r['predictions'], f(r['precision']), b['correct'], b['predictions'],
                         f(b['precision']), f(r['level_base']), r['events_predicted'], r['events'],
                         f(r['median_lead_min']), r['called']['events'], r['events'], f(r['called']['median_lead_min']),
                         r['days_held'], ' '.join('%d/%d' % tuple(r['per_day'][dd]) for dd in DAYS)))


def evaluate2(make, quiet=False):
    out = {}
    for k in ('1min', '3min'):
        d, ev = load2(k)
        preds, bpreds = make(d, k)
        r, b = score2(d, ev, preds, k), score2(d, ev, bpreds, k)
        r['level_base'], r['level_base_per'] = level_base(d, b, r)
        r['days_held'] = held2(d, r, b)
        out[k] = (r, b)
        if not quiet:
            print(line2(k, r, b))
    return out


def run2(n, spec, write=True):
    entry = {'n': n, 'idea': spec['idea'], 'lines': spec['lines'], 'extremum_rule': spec['extremum_rule'],
             'condition': spec['condition'], 'yes_if': spec['yes_if'], 'event_rule': '50-crossed (data.py default)',
             'scoring': 'S2 (a04lib.py)', 'base': {}, 'script': 'agent04/ideas.py %d' % n}
    res = evaluate2(spec['make'], quiet=True)
    verdict = True
    for k in ('1min', '3min'):
        r, b = res[k]
        Y = spec['Y'].get(k, spec['Y']) if isinstance(spec['Y'].get(k), dict) else spec['Y']
        v = judge2(r, Y)
        verdict = verdict and v
        print(line2(k, r, b), '->', 'pass' if v else 'fail')
        for x in (r, b):
            x.pop('_rows', None); x.pop('_oks', None)
        b.pop('per_event', None)
        entry[k] = r
        entry['base'][k] = b
    entry['result'] = 'yes' if verdict else 'no'
    entry['learned'] = spec.get('learned', '')
    print('RESULT', n, entry['result'])
    if write:
        p = os.path.join(HERE, 'ledger.jsonl')
        rows = [json.loads(s) for s in open(p)]
        rows = [x for x in rows if x['n'] != n]
        rows.append(entry)
        rows.sort(key=lambda x: x['n'])
        txt = ''.join(json.dumps(x, default=_jd) + '\n' for x in rows)   # serialise first, then write
        with open(p + '.tmp', 'w') as fh:
            fh.write(txt)
        os.replace(p + '.tmp', p)
    return entry


def _jd(o):
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.floating):
        return float(o)
    if isinstance(o, np.bool_):
        return bool(o)
    raise TypeError(type(o))


def set_learned2(n, text):
    p = os.path.join(HERE, 'ledger.jsonl')
    rows = [json.loads(s) for s in open(p)]
    for x in rows:
        if x['n'] == n:
            x['learned'] = text
    txt = ''.join(json.dumps(x, default=_jd) + '\n' for x in rows)
    with open(p + '.tmp', 'w') as fh:
        fh.write(txt)
    os.replace(p + '.tmp', p)


def ev_table(k):
    d, ev = load2(k)
    return d, ev


# ================================================================ SITTING 3 (from ledger entry 51 on)
# S3 = S2 scoring with ONE horizon, the ws60r swing, stated in every entry that uses it:
#   a trough known at row k predicts over77 BEFORE ws60r's next cross under 50 after row k (prev >= 50 > this row);
#   a peak known at row k predicts under23 BEFORE ws60r's next cross over 50 after row k (prev <= 50 < this row).
#   Correct = the next ws60r-to-oob after row k is the predicted kind AND its row is before that cross.
#   No cross after row k on the tape: read as S2 (next event decides; unresolved if none).
#   If ws60r is on the far side of 50 at row k, the event has to come in the NEXT swing to the event's side.
# Base = every extremum of the same line(s) by the same extremum rule, with the same horizon, at the same ws60r level.
def next_cross(x):
    """arrays nu[k] / no[k]: the first row i > k where x crosses under 50 (x[i-1] >= 50 > x[i]) / over 50
    (x[i-1] <= 50 < x[i]); -1 if none on the tape."""
    n = len(x)
    nu = np.full(n, -1, int); no = np.full(n, -1, int)
    cu = -1; co = -1
    for i in range(n - 1, -1, -1):
        nu[i] = cu; no[i] = co
        if i >= 1 and x[i - 1] >= 50 > x[i]:
            cu = i
        if i >= 1 and x[i - 1] <= 50 < x[i]:
            co = i
    return nu, no


def with_h(d, preds, x=None):
    """add the S3 horizon to (row, kind) predictions."""
    x = d['ws60r'] if x is None else x
    nu, no = next_cross(x)
    out = []
    for p in preds:
        r, kind = p[0], p[1]
        h = nu[r] if kind == 'over77' else no[r]
        out.append((r, kind, None if h < 0 else int(h - 1)))   # event row must be <= h-1 (before the cross row)
    return out


def run3(n, spec, write=True, script='ideas3.py'):
    """as run2; writes the brief's keys: events_rule, base[k]['at_level'] (above50 / below50), script ideas3.py."""
    entry = {'n': n, 'idea': spec['idea'], 'lines': spec['lines'], 'extremum_rule': spec['extremum_rule'],
             'condition': spec['condition'], 'yes_if': spec['yes_if'], 'events_rule': '50-crossed',
             'scoring': spec.get('scoring', 'S3 (a04lib.py)'), 'base': {}, 'script': 'agent04/%s %d' % (script, n)}
    res = evaluate2(spec['make'], quiet=True)
    verdict = True
    for k in ('1min', '3min'):
        r, b = res[k]
        Y = spec['Y'].get(k, spec['Y']) if isinstance(spec['Y'].get(k), dict) else spec['Y']
        v = judge2(r, Y)
        verdict = verdict and v
        print(line2(k, r, b), '->', 'pass' if v else 'fail')
        if spec.get('show_events'):
            print('   ', ' '.join('%s:%s' % (e, '-' if v_[1] is None else int(v_[1])) for e, v_ in r['per_event'].items()))
        for x in (r, b):
            x.pop('_rows', None); x.pop('_oks', None)
        b.pop('per_event', None)
        per = r.pop('level_base_per', {})
        b['at_level'] = {'above50': per.get(1), 'below50': per.get(0)}
        b['level_base'] = r['level_base']
        entry[k] = r
        entry['base'][k] = b
    entry['result'] = 'yes' if verdict else 'no'
    entry['learned'] = spec.get('learned', '')
    print('RESULT', n, entry['result'])
    if write:
        p = os.path.join(HERE, 'ledger.jsonl')
        rows = [json.loads(s) for s in open(p)]
        rows = [x for x in rows if x['n'] != n]
        rows.append(entry)
        rows.sort(key=lambda x: x['n'])
        txt = ''.join(json.dumps(x, default=_jd) + '\n' for x in rows)
        with open(p + '.tmp', 'w') as fh:
            fh.write(txt)
        os.replace(p + '.tmp', p)
    return entry


def why_wrong(d, ev, preds):
    """S3 diagnostic: counts of correct / wrong kind / right kind but after the horizon / unresolved (in window)."""
    evi = np.array([e['i'] for e in ev], int); evk = [e['kind'] for e in ev]
    c = {'correct': 0, 'wrong_kind': 0, 'after_h': 0, 'unres': 0}
    for p in preds:
        if not d['in_window'][p[0]]:
            continue
        j = int(np.searchsorted(evi, p[0], side='right'))
        if j >= len(evi):
            c['unres'] += 1
        elif evk[j] != p[1]:
            c['wrong_kind'] += 1
        elif len(p) > 2 and p[2] is not None and evi[j] > p[2]:
            c['after_h'] += 1
        else:
            c['correct'] += 1
    return c


def next_cross_seam(d):
    """as next_cross, but a cross of 50 counts only on a row holding a ws60 seam (data.seam_in_row(d, 60))."""
    import data as D
    x = d['ws60r']; sm = D.seam_in_row(d, 60); n = len(x)
    nu = np.full(n, -1, int); no = np.full(n, -1, int); cu = co = -1
    for i in range(n - 1, -1, -1):
        nu[i] = cu; no[i] = co
        if i >= 1 and sm[i] and x[i - 1] >= 50 > x[i]:
            cu = i
        if i >= 1 and sm[i] and x[i - 1] <= 50 < x[i]:
            co = i
    return nu, no


def with_h_seam(d, preds):
    """S3s horizon: before ws60r's next cross of 50 against the predicted kind ON a ws60 seam row."""
    nu, no = next_cross_seam(d)
    out = []
    for p in preds:
        h = nu[p[0]] if p[1] == 'over77' else no[p[0]]
        out.append((p[0], p[1], None if h < 0 else int(h - 1)))
    return out


TFMIN = {'ws3r': 3, 'ws5r': 5, 'ws10r': 10, 'ws15r': 15, 'ws30r': 30, 'ws60r': 60}


def ext_S(d, ln, L, lo=5.0, hi=10.0):
    """Rule S (the seam jump, HIS 1129). After a cross under 50 of line ln (prev >= 50 > this row) the line looks for a
    trough. It is known at the first row read lo..hi minutes after a seam of ln's own TF (data.minutes_since_seam) where
    ln is above its value at that seam's first row (data.seam_in_row): the post-seam direction is up. The trough = the
    lowest row over the 2 hour lookback (rows T-2h .. T) and after the last extremum's row. If ln crosses back over 50
    first, the trough is known at that cross (Rule A). One trough per cross under 50. Mirror for peaks (post-seam
    direction down, after a cross over 50)."""
    import data as D
    x = d[ln]; tf = TFMIN[ln]
    sm = D.seam_in_row(d, tf); ms = D.minutes_since_seam(d, tf)
    out, mode, lastpos, sv = [], None, -1, None
    for i in range(1, len(x)):
        if sm[i]:
            sv = x[i]
        lo_ = max(0, i - L, lastpos + 1)
        if x[i - 1] <= 50 < x[i]:
            if mode == 'T':
                p = lo_ + int(np.argmin(x[lo_:i + 1])); out.append({'t': 'T', 'pos': p, 'v': float(x[p]), 'k': i}); lastpos = p
            mode = 'P'; continue
        if x[i - 1] >= 50 > x[i]:
            if mode == 'P':
                p = lo_ + int(np.argmax(x[lo_:i + 1])); out.append({'t': 'P', 'pos': p, 'v': float(x[p]), 'k': i}); lastpos = p
            mode = 'T'; continue
        if sv is None or not (lo <= ms[i] <= hi):
            continue
        if mode == 'T' and x[i] > sv:
            p = lo_ + int(np.argmin(x[lo_:i + 1])); out.append({'t': 'T', 'pos': p, 'v': float(x[p]), 'k': i}); lastpos = p
            mode = 'Tdone'
        elif mode == 'P' and x[i] < sv:
            p = lo_ + int(np.argmax(x[lo_:i + 1])); out.append({'t': 'P', 'pos': p, 'v': float(x[p]), 'k': i}); lastpos = p
            mode = 'Pdone'
    return out


def post_seam_dir(d, ln, lo=5.0, hi=10.0):
    """per row k: the post-seam direction of line ln (HIS 1129 seam jump): +1 / -1 / 0 = sign of (ln at the latest row
    read lo..hi min after a seam of ln's own TF, at or before k) minus (ln at that seam's first row). 0 before the first
    such read. Rows in the first lo minutes after a seam keep the previous seam's direction."""
    import data as D
    x = d[ln]; tf = TFMIN[ln]
    sm = D.seam_in_row(d, tf); ms = D.minutes_since_seam(d, tf)
    out = np.zeros(len(x), int); cur = 0; sv = None
    for i in range(len(x)):
        if sm[i]:
            sv = x[i]
        if sv is not None and lo <= ms[i] <= hi:
            cur = int(np.sign(x[i] - sv))
        out[i] = cur
    return out


def with_h_nextseam(d, preds, tf=60):
    """S4 horizon: the event must come at or before the next row holding a seam of tf minutes after the known row."""
    import data as D
    sm = D.seam_in_row(d, tf); n = len(sm)
    nxt = np.full(n, -1, int); c = -1
    for i in range(n - 1, -1, -1):
        nxt[i] = c
        if sm[i]:
            c = i
    return [(p[0], p[1], None if nxt[p[0]] < 0 else int(nxt[p[0]])) for p in preds]
