"""agent08 helper: load the six lines, find peaks / troughs causally, score predictions of ws60r-to-oob.

Scoring (the same for every idea, stated once here):
  - a prediction is a row T (in the window) plus a side: a trough predicts 'over77', a peak predicts 'under23'.
  - it is CORRECT when the next ws60r-to-oob strictly after row T is of that side. A prediction with no event after it
    is unresolved and is left out of the counts (the count is printed).
  - for each event k: the predictions in [previous event row, event row) all share it as their next event.
    The event is PREDICTED when the last prediction before it is correct. Its lead = event ts - ts of the first
    prediction of the unbroken run of correct predictions that ends at that last prediction (minutes).
    lead_first = event ts - ts of the first correct prediction in that interval (secondary).
  - 'alt' events = events whose previous event is the other kind (or the first event); reported beside all events.
  - base = the same extremum kind (same lines, same extremum rule) without the idea's condition.
  - a day HOLDS when that day's precision is above that day's base precision (and the day has >= 1 prediction).
"""
import json
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
import data as D  # noqa: E402

FOLDER = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08'
DAYS = ['09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04']
SRC = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')
_G = {}


def get(table):
    if table in _G:
        return _G[table]
    d = D.load(table)
    ev = D.events(d)
    step = {'1min': 1, '3min': 3}[table]
    g = {'d': d, 'ev': ev, 'E': np.array([e['i'] for e in ev]), 'K': np.array([e['kind'] for e in ev]),
         'step': step, 'L': 120 // step, 'w0': int(np.flatnonzero(d['in_window'])[0]),
         'tmin': (d['ts_ms'] - d['ts_ms'][0]) / 60000.0, 'table': table}
    _G[table] = g
    return g


def rows(table, minutes):
    """minutes -> rows on this table"""
    return max(1, int(round(minutes / get(table)['step'])))


# ---------------------------------------------------------------- extremum rules
def ext_x50(x, L):
    """Rule X50. A trough is KNOWN at the row the line crosses over 50 (x[t-1] <= 50 < x[t]); its value is the min of the
    line over the 2 h lookback [t-L, t], starting no earlier than the previous extremum's row (so each trough / peak is
    a new one). A peak mirrors it at a cross under 50. Returns dicts t (known row), kind, val, loc (row it sits on)."""
    out, last_loc = [], 0
    for t in range(1, len(x)):
        up = x[t - 1] <= 50 < x[t]
        dn = x[t - 1] >= 50 > x[t]
        if not (up or dn):
            continue
        a = max(t - L, last_loc)
        seg = x[a:t + 1]
        if up:
            j = int(np.argmin(seg)); out.append({'t': t, 'kind': 'trough', 'val': float(seg[j]), 'loc': a + j})
        else:
            j = int(np.argmax(seg)); out.append({'t': t, 'kind': 'peak', 'val': float(seg[j]), 'loc': a + j})
        last_loc = a + j
    return out


def ext_retrace(x, L, R):
    """Rule RET(R). After the line crosses under 50 it looks for a trough: the trough is KNOWN at the first row t where
    x[t] >= m + R, m = the min of the line over the 2 h lookback [t-L, t] starting no earlier than the 50 cross row's
    previous extremum; val = m, loc = its row. One trough per cross under 50 (then it waits for a cross over 50, which
    starts a peak search, mirrored)."""
    out = []
    state, start, found = None, 0, False
    last_loc = 0
    for t in range(1, len(x)):
        if x[t - 1] >= 50 > x[t]:
            state, found = 'trough', False
        elif x[t - 1] <= 50 < x[t]:
            state, found = 'peak', False
        if state is None or found:
            continue
        a = max(t - L, last_loc)
        seg = x[a:t + 1]
        if state == 'trough':
            j = int(np.argmin(seg)); m = seg[j]
            if x[t] >= m + R:
                out.append({'t': t, 'kind': 'trough', 'val': float(m), 'loc': a + j}); found = True; last_loc = a + j
        else:
            j = int(np.argmax(seg)); m = seg[j]
            if x[t] <= m - R:
                out.append({'t': t, 'kind': 'peak', 'val': float(m), 'loc': a + j}); found = True; last_loc = a + j
    return out


def ext_x50b(x, L):
    """Rule X50b. A trough is KNOWN at the row the line crosses over 50; its value is the min over the FULL 2 h lookback
    [t-L, t]. If that min sits on the same row as the previous trough's, it is not a new trough and nothing is made.
    A peak mirrors it at a cross under 50 (max over [t-L, t], skipped if it is the previous peak's row)."""
    out, lt, lp = [], -1, -1
    for t in range(1, len(x)):
        up = x[t - 1] <= 50 < x[t]
        dn = x[t - 1] >= 50 > x[t]
        if not (up or dn):
            continue
        a = max(0, t - L)
        seg = x[a:t + 1]
        if up:
            j = a + int(np.argmin(seg))
            if j != lt:
                out.append({'t': t, 'kind': 'trough', 'val': float(x[j]), 'loc': j}); lt = j
        else:
            j = a + int(np.argmax(seg))
            if j != lp:
                out.append({'t': t, 'kind': 'peak', 'val': float(x[j]), 'loc': j}); lp = j
    return out


def extrema(table, line, rule='x50', R=None):
    g = get(table)
    key = (line, rule, R)
    cache = g.setdefault('xc', {})
    if key not in cache:
        x = g['d'][line]
        if rule == 'x50':
            cache[key] = ext_x50(x, g['L'])
        elif rule == 'x50b':
            cache[key] = ext_x50b(x, g['L'])
        else:
            cache[key] = ext_retrace(x, g['L'], R)
    return cache[key]


# ---------------------------------------------------------------- scoring
def side_of(kind):
    return 'over77' if kind == 'trough' else 'under23'


def score(table, preds):
    """preds: iterable of (t, side). Duplicates (same t, side) are merged."""
    g = get(table)
    d, E, K, w0 = g['d'], g['E'], g['K'], g['w0']
    P = sorted(set((int(t), s) for t, s in preds if t >= w0))
    tm = g['tmin']
    n_pred = n_corr = unres = 0
    pd = {k: [0, 0] for k in DAYS}
    rec = []
    for t, s in P:
        k = np.searchsorted(E, t, side='right')
        if k >= len(E):
            unres += 1
            continue
        c = K[k] == s
        n_pred += 1; n_corr += int(c)
        day = d['date'][t]
        pd[day][1] += 1; pd[day][0] += int(c)
        rec.append((t, s, k, c))
    rows_ = np.array([x[0] for x in rec], int); ok_ = np.array([x[3] for x in rec], bool)
    # per event
    leads, leads_f, pred_ev = [], [], np.zeros(len(E), bool)
    by_k = {}
    for t, s, k, c in rec:
        by_k.setdefault(k, []).append((t, c))
    for k in range(len(E)):
        L = by_k.get(k, [])
        if not L or not L[-1][1]:
            continue
        pred_ev[k] = True
        j = len(L) - 1
        while j > 0 and L[j - 1][1]:
            j -= 1
        leads.append(tm[E[k]] - tm[L[j][0]])
        firstc = next(tt for tt, cc in L if cc)
        leads_f.append(tm[E[k]] - tm[firstc])
    alt = np.array([k == 0 or K[k] != K[k - 1] for k in range(len(E))])
    ev_day = {k: [0, 0] for k in DAYS}
    for k in range(len(E)):
        day = d['date'][E[k]]
        ev_day[day][1] += 1; ev_day[day][0] += int(pred_ev[k])
    L_alt = [ld for ld, k in zip(leads, [k for k in range(len(E)) if pred_ev[k]]) if alt[k]]
    return {'events': int(len(E)), 'events_predicted': int(pred_ev.sum()), 'predictions': n_pred, 'correct': n_corr,
            'precision': round(n_corr / n_pred, 3) if n_pred else None,
            'median_lead_min': float(np.median(leads)) if leads else None,
            'median_lead_first_min': float(np.median(leads_f)) if leads_f else None,
            'alt_events': int(alt.sum()), 'alt_predicted': int((pred_ev & alt).sum()),
            'alt_median_lead_min': float(np.median(L_alt)) if L_alt else None,
            'unresolved': unres, 'per_day': pd, 'events_per_day': ev_day,
            '_pred_ev': pred_ev, '_leads': leads, '_rows': rows_, '_ok': ok_}


def level_base(table, r, b):
    """HIS 1129 change 2: the base rate at ws60r's own level (D.base_at_level), overall and per day. Stored in b."""
    d = get(table)['d']
    rate, per = D.base_at_level(d, b['_rows'], b['_ok'], r['_rows'])
    b['level_rate'] = None if rate != rate else round(float(rate), 3)
    b['at_level'] = {'above50': list(per[1]), 'below50': list(per[0])}
    b['level_rate_day'] = {}
    for k in DAYS:
        mb = d['date'][b['_rows']] == k if len(b['_rows']) else np.zeros(0, bool)
        mi = d['date'][r['_rows']] == k if len(r['_rows']) else np.zeros(0, bool)
        if mi.any() and mb.any():
            rt, _ = D.base_at_level(d, b['_rows'][mb], b['_ok'][mb], r['_rows'][mi])
            b['level_rate_day'][k] = None if rt != rt else round(float(rt), 3)
        else:
            b['level_rate_day'][k] = None
    return b


def held(res, base):
    """days whose precision is above that day's base (the level-weighted base when it was computed)"""
    n = 0
    for k in DAYS:
        c, p = res['per_day'][k]
        if 'level_rate_day' in base:
            br = base['level_rate_day'][k]
            if p and br is not None and c / p > br:
                n += 1
            continue
        bc, bp = base['per_day'][k]
        if p and bp and c / p > bc / bp:
            n += 1
    return n


def brate(b):
    return b['level_rate'] if 'level_rate' in b else b['precision']


def clean(res):
    return {k: v for k, v in res.items() if not k.startswith('_')}


def line(tag, r, b=None):
    s = '%-5s %-4s pred %4d corr %4d prec %s | ev %d/%d lead %s (first %s) | alt %d/%d lead %s | unres %d' % (
        tag, '', r['predictions'], r['correct'], r['precision'], r['events_predicted'], r['events'],
        r['median_lead_min'], r['median_lead_first_min'], r['alt_predicted'], r['alt_events'],
        r['alt_median_lead_min'], r['unresolved'])
    if b is not None:
        s += ' | base %d/%d %s at-level %s %s | held %d/7' % (b['correct'], b['predictions'], b['precision'],
                                                            b.get('level_rate'), b.get('at_level'), held(r, b))
    return s


def days(r):
    return ' '.join('%s:%d/%d' % (k[3:] if False else k, *r['per_day'][k]) for k in DAYS)


def run(name, fn_pred, fn_base):
    """fn_pred(table) -> preds, fn_base(table) -> preds. Prints a compact summary, returns dict for the ledger."""
    out = {}
    for tb in ('1min', '3min'):
        r = score(tb, fn_pred(tb)); b = score(tb, fn_base(tb)); level_base(tb, r, b)
        print(line(tb, r, b))
        print('      days', days(r), '| base', days(b))
        out[tb] = (r, b)
    return out


def ledger_entry(n, idea, lines_, extremum_rule, condition, yes_if, res, result, script, learned, extra=None):
    e = {'n': n, 'idea': idea, 'lines': lines_, 'extremum_rule': extremum_rule, 'condition': condition,
         'yes_if': yes_if, 'events_rule': '50-crossed', 'base': {}, 'result': result, 'script': script,
         'learned': learned}
    for tb in ('1min', '3min'):
        r, b = res[tb]
        e['base'][tb] = {k: b.get(k) for k in ('predictions', 'correct', 'precision', 'events_predicted',
                                               'median_lead_min', 'per_day', 'level_rate', 'at_level',
                                               'level_rate_day')}
        rr = clean(r)
        rr['days_held'] = held(r, b)
        e[tb] = rr
    if extra:
        e.update(extra)
    with open(FOLDER + '/ledger.jsonl', 'a') as f:
        f.write(json.dumps(e) + '\n')
    return e


def learn(n, text):
    """set the 'learned' field of ledger entry n (written after the run, from its printed numbers)."""
    L = [json.loads(s) for s in open(FOLDER + '/ledger.jsonl')]
    for e in L:
        if e['n'] == n:
            e['learned'] = text
    with open(FOLDER + '/ledger.jsonl', 'w') as f:
        for e in L:
            f.write(json.dumps(e) + '\n')


def do(N, idea, lines_, rule, cond, yes_if, fn_pred, fn_base, judge, script):
    """judge(res) -> bool, res = {'1min': (r, b), '3min': (r, b)}. Fixed in the script before the run."""
    print('IDEA', N, ':', idea)
    print('YES_IF', yes_if)
    res = run(N, fn_pred, fn_base)
    ok = bool(judge(res))
    ledger_entry(N, idea, lines_, rule, cond, yes_if, res, 'yes' if ok else 'no', script, '')
    print('RESULT', 'yes' if ok else 'no')
    return res


def lift(res, pts, held_min):
    """standard judge: precision >= base + pts on both tables, held >= held_min days on both"""
    return all(r['precision'] is not None and brate(b) is not None and r['precision'] >= brate(b) + pts
               and held(r, b) >= held_min for r, b in res.values())


def X(tb, line, rule='x50', R=None):
    return extrema(tb, line, rule, R)


def P(exs):
    return [(e['t'], side_of(e['kind'])) for e in exs]


def seg_ext(table, line='ws60r'):
    """for each row t: the running min of `line` since its last cross under 50 (lo, nan while >= 50 side) and the
    running max since its last cross over 50 (hi, nan while on the < 50 side). Side = which 50 cross came last."""
    g = get(table)
    key = ('seg', line)
    if key in g:
        return g[key]
    x = g['d'][line]
    lo = np.full(len(x), np.nan); hi = np.full(len(x), np.nan)
    side = 'lo' if x[0] < 50 else 'hi'; run = x[0]
    for t in range(len(x)):
        if t and x[t - 1] >= 50 > x[t]:
            side, run = 'lo', x[t]
        elif t and x[t - 1] <= 50 < x[t]:
            side, run = 'hi', x[t]
        if side == 'lo':
            run = min(run, x[t]); lo[t] = run
        else:
            run = max(run, x[t]); hi[t] = run
    g[key] = (lo, hi)
    return lo, hi


def alt_table(table, preds):
    """per alternation event: ts, kind, lead (min) of the final correct run, or None"""
    g = get(table); d = g['d']; E = g['E']; K = g['K']
    r = score(table, preds); pe = r['_pred_ev']; it = iter(r['_leads']); out = []
    for k in range(len(E)):
        ld = next(it) if pe[k] else None
        if k == 0 or K[k] != K[k - 1]:
            out.append((d['ts_utc'][E[k]], K[k], ld))
    return out


def armed(table):
    """HIS 1129 change 1 read causally from ws60r: over77 is ARMED at row t when ws60r is under 50, or ws60r has not
    been over 77 since its last cross over 50 (hi <= 77); under23 is armed when ws60r is over 50, or it has not been
    under 23 since its last cross under 50 (lo >= 23)."""
    g = get(table); w = g['d']['ws60r']; lo, hi = seg_ext(table)
    a77 = (w < 50) | (np.nan_to_num(hi, nan=0) <= 77)
    a23 = (w > 50) | (np.nan_to_num(lo, nan=100) >= 23)
    return a77, a23


def gate12(table, t, rise=20, deep=8, band=(65, 77), arm=False):
    """the idea-12 ws60r gate at row t -> (trough_ok, peak_ok); arm=True adds the armed condition (idea 21)."""
    g = get(table); w = g['d']['ws60r']; lo, hi = seg_ext(table); L = g['L']
    dl = lo[t] <= deep; dh = hi[t] >= 100 - deep; ch = w[t] - w[max(0, t - L)]
    tr = dl or (not dh and (band[0] <= w[t] < band[1] or (ch >= rise and w[t] < 77)))
    pk = dh or (not dl and (100 - band[1] < w[t] <= 100 - band[0] or (-ch >= rise and w[t] > 23)))
    if arm:
        a77, a23 = armed(table)
        tr = tr and bool(a77[t]); pk = pk and bool(a23[t])
    return tr, pk
