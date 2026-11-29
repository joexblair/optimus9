"""agent06 helper, sitting 2 - the HIS 1129 rules: events from D.events(d) (50-crossed, 17 per table) and the base
rate at ws60r's own level.

Scoring (every entry from 26 on, unless the entry says otherwise):
  - a prediction is (row T where it is KNOWN, side): side +1 = a trough -> predicts over77, side -1 = a peak -> under23.
  - only predictions at rows inside the window count.
  - the prediction lasts until the next ws60r-to-oob (D.events, 50-crossed): CORRECT when the first ws60r-to-oob
    strictly after row T is the predicted kind. No event after T (end of tape): unresolved, not counted.
  - an event is PREDICTED when >= 1 correct prediction points to it; lead = event ts_utc - EARLIEST correct
    prediction's ts_utc (min).
  - lead_nowrong: event ts_utc - the earliest correct prediction that has NO wrong prediction pointing to the same
    event after it (None when the last prediction before the event is wrong).
  - base rate: the predictor line's extrema of the same rule, no condition, split by side (trough / peak) and by ws60r
    above / below 50 at the known row, weighted by the idea's own predictions in each (side, level) cell
    (D.base_at_level, applied per side). Per day the same, from that day's base rows (falls back to the whole-window
    cell rate when the day has no base row in that cell).
  - a day HOLDS when that day's precision > that day's base at level.
"""
import sys
import numpy as np

AG = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
sys.path.insert(0, AG)
sys.path.insert(0, AG + '/agent06')
import h6  # noqa: E402

DAYS = h6.DAYS
_C = {}


def load(k):
    if k in _C:
        return _C[k]
    import io
    o = sys.stdout; sys.stdout = io.StringIO()
    try:
        import data as D
    finally:
        sys.stdout = o
    d = dict(h6.load(k))
    o = sys.stdout; sys.stdout = io.StringIO()
    try:
        ev = D.events(d)
    finally:
        sys.stdout = o
    d['ev_i'] = np.array([e['i'] for e in ev], int)
    d['ev_s'] = np.array([1 if e['kind'] == 'over77' else -1 for e in ev], int)
    n = len(d['ws60r']); nxt = np.full(n, -1, int); j = 0
    for t in range(n):
        while j < len(d['ev_i']) and d['ev_i'][j] <= t:
            j += 1
        nxt[t] = j if j < len(d['ev_i']) else -1
    d['nxt'] = nxt
    d['lvl'] = (d['ws60r'] > 50.0).astype(int)
    last = np.zeros(n, int); j = 0; cur = 0
    for t in range(n):
        while j < len(d['ev_i']) and d['ev_i'][j] <= t:
            cur = d['ev_s'][j]; j += 1
        last[t] = cur
    d['lastev'] = last                            # kind of the latest ws60r-to-oob at or before row t (0 = none yet)
    _C[k] = d
    return d


def _resolve(d, preds):
    """dedupe, keep in-window, resolve -> list of (T, side, j, ok).
    a pred is (T, side) - lasts until the next ws60r-to-oob - or (T, side, end): it lasts until row `end` (exclusive;
    None = until the next ws60r-to-oob). With an end: correct when the first ws60r-to-oob after T is the predicted
    kind AND sits before `end`; wrong when the other kind comes first or no ws60r-to-oob comes before `end`."""
    out, seen = [], set()
    n = len(d['ws60r'])
    for p in preds:
        T, s = int(p[0]), p[1]
        end = p[2] if len(p) > 2 else None
        if (T, s) in seen or not d['in_window'][T]:
            continue
        seen.add((T, s))
        j = d['nxt'][T]
        if j < 0:
            if end is not None and end < n:
                out.append((T, s, -1, False))
            continue
        ok = bool(d['ev_s'][j] == s) and (end is None or d['ev_i'][j] < end)
        out.append((T, s, int(j), ok))
    return sorted(out)


def _cells(d, R, by='lvl'):
    c = {}
    for T, s, j, ok in R:
        key = (s, int(d[by][T]))
        a = c.setdefault(key, [0, 0]); a[0] += ok; a[1] += 1
    return c


def score(d, preds, base_preds):
    R = _resolve(d, preds); B = _resolve(d, base_preds)
    ev_i, ev_s, st, dt = d['ev_i'], d['ev_s'], d['step'], d['date']
    n = len(R); c = sum(r[3] for r in R)
    pd = {x: [0, 0] for x in DAYS}
    for T, s, j, ok in R:
        pd[dt[T]][0] += ok; pd[dt[T]][1] += 1
    earliest, byj = {}, {}
    for T, s, j, ok in R:
        if j >= 0:
            byj.setdefault(j, []).append((T, ok))
        if ok and j not in earliest:
            earliest[j] = T
    leads = [(ev_i[j] - T) * st for j, T in earliest.items()]
    lnw = []
    for j, L in byj.items():
        t0 = None
        for T, ok in L:
            if not ok:
                t0 = None
            elif t0 is None:
                t0 = T
        if t0 is not None:
            lnw.append((ev_i[j] - t0) * st)
    # base at level
    bc = _cells(d, B)
    def rate(cells, key, fallback):
        if key in cells and cells[key][1]:
            return cells[key][0] / cells[key][1]
        if fallback is not None:
            return rate(fallback, key, None)
        s = key[0]
        tot = [sum(v[0] for k2, v in cells.items() if k2[0] == s), sum(v[1] for k2, v in cells.items() if k2[0] == s)]
        return tot[0] / tot[1] if tot[1] else np.nan
    ic = _cells(d, R)
    base_p = (sum(v[1] * rate(bc, k, None) for k, v in ic.items()) / n) if n else None
    bday = {}
    for x in DAYS:
        Bx = [r for r in B if dt[r[0]] == x]; Rx = [r for r in R if dt[r[0]] == x]
        cx = _cells(d, Bx); ix = _cells(d, Rx)
        bday[x] = (sum(v[1] * rate(cx, k, bc) for k, v in ix.items()) / len(Rx)) if Rx else None
    bl = _cells(d, B, 'lastev'); il = _cells(d, R, 'lastev')
    base_le = (sum(v[1] * rate(bl, k, None) for k, v in il.items()) / n) if n else None
    held = sum(1 for x in DAYS if pd[x][1] and bday[x] is not None and pd[x][0] / pd[x][1] > bday[x])
    raw_b = sum(r[3] for r in B)
    at_level = {'above50': [sum(v[0] for k, v in bc.items() if k[1] == 1), sum(v[1] for k, v in bc.items() if k[1] == 1)],
                'below50': [sum(v[0] for k, v in bc.items() if k[1] == 0), sum(v[1] for k, v in bc.items() if k[1] == 0)]}
    for k, v in sorted(bc.items()):
        at_level['%s_%s' % ('trough' if k[0] == 1 else 'peak', 'above50' if k[1] else 'below50')] = list(v)
    idea_cells = {'%s_%s' % ('trough' if k[0] == 1 else 'peak', 'above50' if k[1] else 'below50'): list(v)
                  for k, v in sorted(ic.items())}
    res = {'events': int(len(ev_i)), 'events_predicted': len(earliest), 'predictions': n, 'correct': int(c),
           'precision': round(c / n, 4) if n else None,
           'median_lead_min': float(np.median(leads)) if leads else None,
           'median_lead_nowrong_min': float(np.median(lnw)) if lnw else None,
           'events_predicted_nowrong': len(lnw),
           'per_day': pd, 'days_held': held,
           'base_precision': round(float(base_p), 4) if base_p is not None else -1,
           'base_lastev_precision': round(float(base_le), 4) if base_le is not None else -1,
           'base_per_day': {x: (round(float(v), 4) if v is not None else None) for x, v in bday.items()},
           'ev_pred_over77': sum(1 for j in earliest if ev_s[j] == 1),
           'ev_pred_under23': sum(1 for j in earliest if ev_s[j] == -1),
           'idea_cells': idea_cells}
    base = {'predictions': len(B), 'correct': int(raw_b), 'precision_raw': round(raw_b / len(B), 4) if B else None,
            'at_level': at_level}
    return res, base


def line_s(k, r, b):
    p = '%d/%d=%.3f' % (r['correct'], r['predictions'], r['precision']) if r['predictions'] else '0/0'
    pdx = ' '.join('%d/%d' % tuple(r['per_day'][x]) for x in DAYS)
    return '%s %s base@lvl %.3f @lastev %.3f (raw %s/%s) ev %d/17 lead %s nowrong %d lead %s held %d | %s' % (
        k, p, r['base_precision'], r['base_lastev_precision'], b['correct'], b['predictions'], r['events_predicted'],
        r['median_lead_min'],
        r['events_predicted_nowrong'], r['median_lead_nowrong_min'], r['days_held'], pdx)


STD_YES = ('yes if on BOTH tables: precision >= base precision at level + 0.10, predictions >= 20, and the idea holds '
           '(day precision > day base at level) on >= 5 of 7 days')


def std_yes(r1, r3):
    for r in (r1, r3):
        if r['predictions'] < 20 or r['precision'] is None or r['precision'] < r['base_precision'] + 0.10 \
                or r['days_held'] < 5:
            return False
    return True


def run(n, meta, f, yes, extra_yes_text=None, dry=False, learned=''):
    import json
    out = {}
    for k in ('1min', '3min'):
        d = load(k)
        p, b = f(d)
        r, bb = score(d, p, b)
        out[k] = (r, bb)
        print(line_s(k, r, bb))
    res = 'yes' if yes(out['1min'][0], out['3min'][0]) else 'no'
    print('RESULT', res)
    rec = {'n': n}
    rec.update(meta)
    rec['events_rule'] = '50-crossed'
    rec['base'] = {k: out[k][1] for k in out}
    rec['1min'] = out['1min'][0]; rec['3min'] = out['3min'][0]
    rec['result'] = res
    rec['script'] = 'agent06/ideas2.py (idea %d: python3 ideas2.py %d)' % (n, n)
    rec['learned'] = learned
    if not dry:
        have = [json.loads(l)['n'] for l in open(AG + '/agent06/ledger.jsonl')]
        assert n not in have, 'idea %d already in the ledger' % n
        with open(AG + '/agent06/ledger.jsonl', 'a') as fh:
            fh.write(json.dumps(rec, default=lambda o: o.item() if hasattr(o, 'item') else str(o)) + '\n')
    return rec
