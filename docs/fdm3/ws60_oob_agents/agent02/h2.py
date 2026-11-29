"""agent02 helper - extremum finders, prediction scoring, ledger writing. READ ONLY on the data (npz cache of data.py).

Scoring (the same for every idea, so ideas compare):
  - a prediction is (row T, kind) with kind 'over77' (from a trough) or 'under23' (from a peak); T is the row where the
    extremum (and the idea's condition) is KNOWN. Only T inside the window counts.
  - the prediction lasts until the next ws60r-to-oob (the first event at a row > T). Correct iff that event is the
    predicted kind. No next event before the tape ends -> unresolved, not counted (printed as 'unres').
  - events_predicted: events that are the next event of >= 1 correct prediction. Lead of an event = event ts_utc minus
    the EARLIEST correct prediction that targets it. median_lead_min = median over predicted events.
  - runs: an event is run-first when its kind differs from the previous event's kind (the first event in the window
    counts as run-first). run_pred = run-first events predicted.
  - per_day: {mm-dd: [correct, predictions]} by the prediction row's date.
  - days_held: days where the day's precision > the day's base precision, or the day's precision is 1.0 (preds > 0).
"""
import json
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
import data as D  # noqa: E402

DIR = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent02/'
LB = {'1min': 120, '3min': 40}          # the 2 hour lookback, in rows
STEP_MIN = {'1min': 1, '3min': 3}
DAYS = ['09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04']
TRIG = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')
_C = {}


def load(k):
    if k not in _C:
        z = np.load(DIR + 'cache_%s.npz' % k)
        d = {n: z[n] for n in z.files}
        d['k'] = k
        d['ev'] = D.events(d)
        _C[k] = d
    return _C[k]


def sides(x):
    """+1 above 50, -1 below 50; a row == 50 keeps the previous side."""
    s = np.zeros(len(x), int)
    cur = 1 if x[0] >= 50 else -1
    for i, v in enumerate(x):
        if v > 50:
            cur = 1
        elif v < 50:
            cur = -1
        s[i] = cur
    return s


def segments(x):
    """list of (start, end_excl, side): start = the cross row (first row on the new side); end = the next cross row."""
    s = sides(x)
    cut = [0] + list(np.flatnonzero(s[1:] != s[:-1]) + 1) + [len(x)]
    out = []
    for a, b in zip(cut[:-1], cut[1:]):
        out.append((a, b, int(s[a])))
    return out[1:]       # the first one has no known cross start


def extremums(d, line, rule='seg', k=None):
    """every trough (side -1 segment) and peak (side +1 segment) of `line`.
    rule 'seg'   : extremum = min/max inside the 50-segment, KNOWN at the row the line crosses back over/under 50.
    rule 'lbx'   : at that same known row, extremum = min/max over the 2 hour lookback (rows known-LB..known);
                   a repeat of the previous same-kind extremum's row is not new and is dropped.
    rule 'rev'   : KNOWN at the first row in the segment where the line is >= k points off its running min/max
                   since the cross (else at the cross back); extremum = that running min/max.
    returns list of dict kind ('trough'|'peak'), xi (extremum row), val, ki (known row), seg (start, end)."""
    x = d[line]
    n = len(x)
    out, last = [], {'trough': -1, 'peak': -1}
    for a, b, sd in segments(x):
        kind = 'trough' if sd < 0 else 'peak'
        if rule == 'seg' or rule == 'lbx':
            if b >= n:
                continue          # not closed by the end of the tape
            ki = b
            if rule == 'seg':
                seg = x[a:b]
                j = a + (int(np.argmin(seg)) if sd < 0 else int(np.argmax(seg)))
            else:
                lo = max(0, ki - LB[d['k']])
                w = x[lo:ki + 1]
                j = lo + (int(np.argmin(w)) if sd < 0 else int(np.argmax(w)))
                if j == last[kind]:
                    continue
                last[kind] = j
            out.append({'kind': kind, 'xi': j, 'val': float(x[j]), 'ki': ki, 'seg': (a, b)})
        elif rule == 'rev':
            m, mi, ki = x[a], a, None
            for i in range(a, min(b, n)):
                if (x[i] < m) if sd < 0 else (x[i] > m):
                    m, mi = x[i], i
                if (x[i] >= m + k) if sd < 0 else (x[i] <= m - k):
                    ki = i
                    break
            if ki is None:
                if b >= n:
                    continue
                ki = b
            out.append({'kind': kind, 'xi': mi, 'val': float(m), 'ki': ki, 'seg': (a, b)})
    return out


def score(d, preds):
    """preds: iterable of (T, kind). returns the scoring dict."""
    ev = d['ev']
    evi = np.array([e['i'] for e in ev])
    runfirst = [j == 0 or ev[j]['kind'] != ev[j - 1]['kind'] for j in range(len(ev))]
    iw = d['in_window']
    P = C = U = 0
    rows_ok = []
    pday = {dd: [0, 0] for dd in DAYS}
    best = {}
    for T, kind in preds:
        if not iw[T]:
            continue
        j = int(np.searchsorted(evi, T, side='right'))
        if j >= len(ev):
            U += 1
            continue
        P += 1
        ok = ev[j]['kind'] == kind
        rows_ok.append((int(T), bool(ok), kind))
        dd = str(d['date'][T])
        pday[dd][1] += 1
        if ok:
            C += 1
            pday[dd][0] += 1
            lead = (evi[j] - T) * STEP_MIN[d['k']]
            if j not in best or lead > best[j]:
                best[j] = lead
    leads = list(best.values())
    # first prediction in each interval (the interval = rows after the previous event up to the target event)
    first = {}
    for T, kind in sorted(preds):
        if not iw[T]:
            continue
        j = int(np.searchsorted(evi, T, side='right'))
        if j < len(ev) and j not in first:
            first[j] = (ev[j]['kind'] == kind, (evi[j] - T) * STEP_MIN[d['k']])
    fc = sum(1 for v in first.values() if v[0])
    # stable lead: for each event, the earliest prediction after which every prediction of the idea up to the event is
    # the event's kind (the idea has said the right kind without a contradiction since then)
    byj = {}
    for T, kind in sorted(preds):
        if not iw[T]:
            continue
        j = int(np.searchsorted(evi, T, side='right'))
        if j < len(ev):
            byj.setdefault(j, []).append((T, kind))
    stable = {}
    for j, lst in byj.items():
        t0 = None
        for T, kind in lst:
            if kind == ev[j]['kind']:
                if t0 is None:
                    t0 = T
            else:
                t0 = None
        if t0 is not None:
            stable[j] = (evi[j] - t0) * STEP_MIN[d['k']]
    return {'events': len(ev), 'events_predicted': len(best), 'predictions': P, 'correct': C,
            'precision': round(C / P, 3) if P else None, 'unres': U,
            'median_lead_min': float(np.median(leads)) if leads else None,
            'runs': int(sum(runfirst)), 'run_pred': int(sum(1 for j in best if runfirst[j])),
            'run_median_lead_min': float(np.median([best[j] for j in best if runfirst[j]])) if any(runfirst[j] for j in best) else None,
            'first_correct': fc, 'first_total': len(first),
            'stable_median_lead_min': float(np.median(list(stable.values()))) if stable else None,
            'run_stable_median_lead_min': float(np.median([v for j, v in stable.items() if runfirst[j]])) if any(runfirst[j] for j in stable) else None,
            'first_ok_median_lead_min': float(np.median([v[1] for v in first.values() if v[0]])) if fc else None,
            'per_day': pday, 'rows_ok': rows_ok}


def level_base(d, res, base, day=None):
    """HIS 1129: the base rate = the same kind of extremum without the idea's condition, split by ws60r above / below 50
    at the known row (D.base_at_level), weighted by the idea's own predictions. Done per kind (over77 from troughs,
    under23 from peaks), then weighted by the idea's count of each kind. On all rows, or on one day's rows.
    returns (rate or None, {kind: {1: (ok, n), 0: (ok, n)}})."""
    tot, n_all, per = 0.0, 0, {}
    for kind in ('over77', 'under23'):
        br = [(T, ok) for T, ok, kk in base['rows_ok'] if kk == kind and (day is None or str(d['date'][T]) == day)]
        ir = [T for T, ok, kk in res['rows_ok'] if kk == kind and (day is None or str(d['date'][T]) == day)]
        if not ir:
            continue
        if not br:
            return None, per
        rate, p = D.base_at_level(d, [t for t, _ in br], [o for _, o in br], ir)
        per[kind] = p
        if rate != rate:
            return None, per
        tot += rate * len(ir)
        n_all += len(ir)
    return (tot / n_all if n_all else None), per


def level_base_module(d, res, base):
    """D.base_at_level exactly as the module gives it: all base rows (both kinds), weighted by level only."""
    br, ir = base['rows_ok'], [T for T, _, _ in res['rows_ok']]
    if not br or not ir:
        return None, {}
    rate, p = D.base_at_level(d, [t for t, _, _ in br], [o for _, o, _ in br], ir)
    return (None if rate != rate else float(rate)), p


def held(res, base, d=None):
    """days where the day's precision > the day's base precision (at ws60r level when d is given), or the day's
    precision is 1.0."""
    n = 0
    for dd in DAYS:
        c, p = res['per_day'][dd]
        if p == 0:
            continue
        if d is not None:
            b, _ = level_base(d, res, base, dd)
        else:
            bc, bp = base['per_day'][dd]
            b = bc / bp if bp else None
        if c / p == 1.0 or (b is not None and c / p > b):
            n += 1
    return n


def ext_preds(ex, cond=lambda e: True):
    return [(e['ki'], 'over77' if e['kind'] == 'trough' else 'under23') for e in ex if cond(e)]


def line(tag, r, base=None):
    s = '%-5s %-14s P %4d C %4d prec %5s | ev %2d/%2d runs %2d/%2d | lead med %6s run-lead med %6s | unres %d' % (
        tag, '', r['predictions'], r['correct'], r['precision'], r['events_predicted'], r['events'], r['run_pred'],
        r['runs'], r['median_lead_min'], r['run_median_lead_min'], r['unres'])
    s += ' | first %d/%d lead %s | stable %s run-stable %s' % (r['first_correct'], r['first_total'], r['first_ok_median_lead_min'],
                                                          r['stable_median_lead_min'], r['run_stable_median_lead_min'])
    if base is not None:
        s += ' | held %d/7' % held(r, base, r.get('_d'))
    return s


def perday(r):
    return ' '.join('%s:%d/%d' % (dd, *r['per_day'][dd]) for dd in DAYS)


def ledger_append(entry):
    with open(DIR + 'ledger.jsonl', 'a') as f:
        f.write(json.dumps(entry) + '\n')


def ledger_n():
    try:
        return sum(1 for _ in open(DIR + 'ledger.jsonl'))
    except FileNotFoundError:
        return 0


def pack(r, base):
    out = {k: r[k] for k in ('events', 'events_predicted', 'predictions', 'correct', 'precision', 'median_lead_min',
                             'runs', 'run_pred', 'run_median_lead_min', 'unres', 'first_correct', 'first_total',
                             'first_ok_median_lead_min', 'stable_median_lead_min', 'run_stable_median_lead_min', 'per_day')}
    out['days_held'] = held(r, base, r.get('_d'))
    out['events_rule'] = '50-crossed'
    return out


def packb(b, lv=None, lvm=None):
    out = {k: b[k] for k in ('predictions', 'correct', 'precision', 'events_predicted', 'median_lead_min',
                             'first_correct', 'first_total', 'per_day')}
    if lv is not None:
        out['precision_at_level'] = None if lv[0] is None else round(lv[0], 3)
        out['at_level_by_kind'] = {kk: {'above50': list(v.get(1, (0, 0))), 'below50': list(v.get(0, (0, 0)))}
                                   for kk, v in lv[1].items()}
    if lvm is not None:
        out['precision_at_level_module'] = None if lvm[0] is None else round(lvm[0], 3)
        out['at_level'] = {'above50': list(lvm[1].get(1, (0, 0))), 'below50': list(lvm[1].get(0, (0, 0)))}
    return out


def run_idea(n, idea, lines, extremum_rule, condition, yes_if, make, yes_fn, script, learned_fn=None, show=True):
    """make(d) -> (preds, base_preds). yes_fn(res, bases) -> bool, res/bases dicts keyed '1min'/'3min'."""
    res, bases = {}, {}
    for k in ('1min', '3min'):
        d = load(k)
        p, bp = make(d)
        res[k] = score(d, p)
        bases[k] = score(d, bp)
        res[k]['_d'] = d
        lv = level_base(d, res[k], bases[k])
        lvm = level_base_module(d, res[k], bases[k])
        bases[k]['lv'] = lv
        bases[k]['lvm'] = lvm
        bases[k]['level_precision'] = lv[0]
        if show:
            print(line('B' + k, bases[k]), '| AT LEVEL (kind) %s module %s' % (
                None if lv[0] is None else round(lv[0], 3), None if lvm[0] is None else round(lvm[0], 3)))
            print(line('I' + k, res[k], bases[k]))
            print('      days I', perday(res[k]))
            print('      days B', perday(bases[k]))
    ok = bool(yes_fn(res, bases))
    entry = {'n': n, 'idea': idea, 'lines': lines, 'extremum_rule': extremum_rule, 'condition': condition,
             'yes_if': yes_if, 'events_rule': '50-crossed', 'base': {k: packb(bases[k], bases[k]['lv'], bases[k]['lvm']) for k in bases},
             '1min': pack(res['1min'], bases['1min']), '3min': pack(res['3min'], bases['3min']),
             'result': 'yes' if ok else 'no', 'script': 'agent02/' + script,
             'learned': learned_fn(res, bases) if learned_fn else ''}
    return entry, res, bases


def std_yes(res, bases, lift=0.10, minc=8, minheld=5):
    """on both tables: precision >= base at ws60r level + lift, correct >= minc, days_held >= minheld (day base at level)."""
    for k in ('1min', '3min'):
        r, b = res[k], bases[k]
        bl = b.get('level_precision')
        if not r['predictions'] or r['precision'] is None or bl is None:
            return False
        if r['precision'] < bl + lift or r['correct'] < minc or held(r, b, r.get('_d')) < minheld:
            return False
    return True


def last_event50(d):
    """per row: kind (+1 over77, -1 under23, 0 none) and row of the last ws60r-to-oob at or before the row, by the
    HIS 1129 50-crossed rule (a cross counts only when ws60r crossed 50 since the last cross of the same kind; the
    first cross of each kind on the loaded rows counts). causal: row i uses rows <= i. lookback rows included."""
    w = d['ws60r']
    n = len(w)
    kind = np.zeros(n, int); row = np.full(n, -1)
    cur, cr = 0, -1
    last = {1: None, -1: None}
    for i in range(1, n):
        k = 1 if w[i - 1] <= 77 < w[i] else (-1 if w[i - 1] >= 23 > w[i] else 0)
        if k:
            j = last[k]
            last[k] = i
            if j is None or (k == 1 and (w[j:i + 1] < 50).any()) or (k == -1 and (w[j:i + 1] > 50).any()):
                cur, cr = k, i
        kind[i] = cur; row[i] = cr
    return kind, row


def state(d, line, rule='seg', k=None):
    """per row: the line's LAST KNOWN extremum (known row <= this row). arrays kind (+1 peak, -1 trough, 0 none),
    val, xi (extremum row), ki (known row), new (True on the row an extremum becomes known), plus 'prev_val' = the
    val of the previous extremum of the same kind."""
    ex = extremums(d, line, rule, k)
    n = len(d[line])
    kind = np.zeros(n, int); val = np.full(n, np.nan); xi = np.full(n, -1); ki = np.full(n, -1)
    new = np.zeros(n, bool); pv = np.full(n, np.nan); pv_opp = np.full(n, np.nan)
    lastv = {'trough': np.nan, 'peak': np.nan}
    for j, e in enumerate(ex):
        a = e['ki']
        b = ex[j + 1]['ki'] if j + 1 < len(ex) else n
        kind[a:b] = -1 if e['kind'] == 'trough' else 1
        val[a:b] = e['val']; xi[a:b] = e['xi']; ki[a:b] = a
        pv[a:b] = lastv[e['kind']]
        pv_opp[a:b] = lastv['peak' if e['kind'] == 'trough' else 'trough']
        lastv[e['kind']] = e['val']
        new[a] = True
    return {'kind': kind, 'val': val, 'xi': xi, 'ki': ki, 'new': new, 'prev_val': pv, 'opp_val': pv_opp, 'ex': ex}


def fire(d, mask_trough, mask_peak, new_any):
    """predictions at rows where new_any is True and a mask holds."""
    out = []
    for T in np.flatnonzero(new_any & (mask_trough | mask_peak)):
        if mask_trough[T]:
            out.append((int(T), 'over77'))
        elif mask_peak[T]:
            out.append((int(T), 'under23'))
    return out


def trace(d, preds, kinds_only=False):
    """per-kind tally and the wrong predictions (row, kind, next event) of a prediction list."""
    ev = d['ev']
    evi = np.array([e['i'] for e in ev])
    tal = {}
    wrong = []
    for T, kind in preds:
        if not d['in_window'][T]:
            continue
        j = int(np.searchsorted(evi, T, side='right'))
        if j >= len(ev):
            continue
        ok = ev[j]['kind'] == kind
        t = tal.setdefault(kind, [0, 0]); t[0] += ok; t[1] += 1
        if not ok:
            wrong.append((str(d['ts_utc'][T]), kind, str(ev[j]['ts_utc']), ev[j]['kind'], round(float(d['ws60r'][T]), 1)))
    return tal, wrong
