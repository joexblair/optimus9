"""agent09 helper: load the six lines (cached from data.py), find peaks / troughs, score predictions.

Every function is causal: an extremum carries the row where it is KNOWN (k), and a prediction is made at k using rows <= k.

Scoring (the same for every idea):
  - a prediction at row k is (k, kind): a trough -> 'over77', a peak -> 'under23' (his rule, fixed).
  - it is CORRECT when the first ws60r-to-oob event at a row > k is that kind. No horizon: the prediction lasts until the
    next ws60r-to-oob. A prediction with no later event on the tape is unresolved and not counted.
  - only predictions with k inside the window (from 2026-09-28 00:00:00) count.
  - lead of an event = event ts - the earliest prediction row of the unbroken run of same-kind predictions that ends at
    the event (no opposite-kind prediction of the same idea between that row and the event). An event is PREDICTED when
    the last prediction before it (after the previous event) is its kind.
  - days_held = days on which the day's precision > the day's base precision (the base computed on the same day).
  - runfirst = events whose kind differs from the previous event (the first event of each same-kind run).
"""
import sys
import json

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
FOLDER = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09/'
LINES5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')
DAYS = ('09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04')
STEP_MIN = {'1min': 1, '3min': 3}
_C = {}


def load(k):
    if k in _C:
        return _C[k]
    z = np.load(FOLDER + 'cache_%s.npz' % k)
    d = {n: z[n] for n in z.files}
    import data as D
    d['ev'] = D.events(d)
    d['k'] = k
    d['L2h'] = 120 // STEP_MIN[k]          # 2 hours in rows
    _C[k] = d
    return d


def side_runs(x):
    """List of (start, end_exclusive, side) stretches by side of 50. side -1 = below 50 (entered by a cross under 50:
    x[i-1] >= 50 > x[i]), +1 = above 50 (x[i-1] <= 50 < x[i]). A value of exactly 50 keeps the previous side."""
    n = len(x)
    s = np.zeros(n, int)
    cur = 1 if x[0] >= 50 else -1
    for i in range(n):
        if cur == 1 and x[i] < 50:
            cur = -1
        elif cur == -1 and x[i] > 50:
            cur = 1
        s[i] = cur
    out, a = [], 0
    for i in range(1, n + 1):
        if i == n or s[i] != s[a]:
            out.append((a, i, int(s[a])))
            a = i
    return out, s


def ext_stretch(x, kind):
    """kind 'trough': each below-50 stretch [a, b) has one trough = min of x[a:b]; KNOWN at b (the row that crosses back
    over 50). 'peak' mirrors it. The first stretch (no entry cross seen) is skipped. Returns list of dicts."""
    runs, _ = side_runs(x)
    want = -1 if kind == 'trough' else 1
    out = []
    for j, (a, b, sd) in enumerate(runs):
        if sd != want or j == 0 or b >= len(x):
            continue
        seg = x[a:b]
        e = a + int(np.argmin(seg) if kind == 'trough' else np.argmax(seg))
        out.append({'e': e, 'k': b, 'v': float(x[e]), 'a': a})
    return out


def ext_lookback(x, kind, L):
    """kind 'trough': at each cross back over 50 (row b), the trough = min of x over the 2 hour lookback x[b-L : b+1];
    KNOWN at b. 'peak' mirrors it (max over the lookback at each cross back under 50)."""
    runs, _ = side_runs(x)
    want = -1 if kind == 'trough' else 1
    out = []
    for j, (a, b, sd) in enumerate(runs):
        if sd != want or j == 0 or b >= len(x):
            continue
        lo = max(0, b - L)
        seg = x[lo:b + 1]
        e = lo + int(np.argmin(seg) if kind == 'trough' else np.argmax(seg))
        out.append({'e': e, 'k': b, 'v': float(x[e]), 'a': a})
    return out


def ext_rebound(x, kind, D):
    """kind 'trough': inside each below-50 stretch [a, b), track the running min m; the trough is KNOWN at the first row
    r (a < r <= b) where x[r] >= m + D (m = min of x[a:r]). One trough per stretch. If no row rebounds by D before the
    cross back over 50, it is known at b. 'peak' mirrors it (x[r] <= M - D)."""
    runs, _ = side_runs(x)
    want = -1 if kind == 'trough' else 1
    out = []
    for j, (a, b, sd) in enumerate(runs):
        if sd != want or j == 0 or b >= len(x):
            continue
        if kind == 'trough':
            m = np.minimum.accumulate(x[a:b + 1])
            hit = np.flatnonzero(x[a + 1:b + 1] >= m[:-1] + D)
        else:
            m = np.maximum.accumulate(x[a:b + 1])
            hit = np.flatnonzero(x[a + 1:b + 1] <= m[:-1] - D)
        r = a + 1 + int(hit[0]) if len(hit) else b
        seg = x[a:r]
        e = a + int(np.argmin(seg) if kind == 'trough' else np.argmax(seg))
        out.append({'e': e, 'k': r, 'v': float(x[e]), 'a': a})
    return out


def both(fn, x, *args):
    """troughs and peaks of one line, each tagged with the predicted kind."""
    t = [dict(z, kind='over77', ext='trough') for z in fn(x, 'trough', *args)]
    p = [dict(z, kind='under23', ext='peak') for z in fn(x, 'peak', *args)]
    return sorted(t + p, key=lambda z: z['k'])


def last_ext_before(exts, k):
    """the last extremum (dict) of a list whose known row is <= k, else None."""
    best = None
    for z in exts:
        if z['k'] <= k:
            best = z
        else:
            break
    return best


def score(d, preds):
    """preds: iterable of (row k, kind). Returns the ledger block."""
    ev = d['ev']
    ei = np.array([e['i'] for e in ev])
    ek = [e['kind'] for e in ev]
    win = d['in_window']
    P = sorted({(int(k), kind) for k, kind in preds if win[int(k)]})
    rows = []
    for k, kind in P:
        j = int(np.searchsorted(ei, k, side='right'))
        if j >= len(ei):
            continue
        rows.append((k, kind, j, ek[j] == kind))
    per_day = {dd: [0, 0] for dd in DAYS}
    for k, kind, j, ok in rows:
        dd = str(d['date'][k])
        per_day[dd][1] += 1
        per_day[dd][0] += int(ok)
    # per event: the predictions after the previous event and before this one
    leads, pred_ev, rf_tot, rf_pred, rf_leads = [], 0, 0, 0, []
    by_ev = {}
    for k, kind, j, ok in rows:
        by_ev.setdefault(j, []).append((k, kind))
    for j in range(len(ev)):
        runfirst = (j == 0) or (ek[j] != ek[j - 1])
        rf_tot += runfirst
        L = by_ev.get(j, [])
        if not L or L[-1][1] != ek[j]:
            continue
        t0 = L[-1][0]
        for k, kind in reversed(L):
            if kind != ek[j]:
                break
            t0 = k
        lead = (d['ts_ms'][ei[j]] - d['ts_ms'][t0]) / 60000.0
        pred_ev += 1
        leads.append(lead)
        if runfirst:
            rf_pred += 1
            rf_leads.append(lead)
    c = sum(r[3] for r in rows)
    # sitting 2: split by the last ws60r-to-oob at or before k (known at k): 'switch' = the prediction is the OTHER kind,
    # 'repeat' = the same kind. Predictions with no event yet in the window are left out of both.
    sw, rp = [0, 0], [0, 0]
    for k, kind, j, ok in rows:
        if j == 0:
            continue
        t = sw if ek[j - 1] != kind else rp
        t[1] += 1
        t[0] += int(ok)
    return {'events': len(ev), 'events_predicted': pred_ev, 'predictions': len(rows), 'correct': int(c),
            'switch': sw, 'repeat': rp,
            'precision': round(c / len(rows), 3) if rows else None,
            'median_lead_min': float(np.median(leads)) if leads else None,
            'runfirst_events': rf_tot, 'runfirst_predicted': rf_pred,
            'runfirst_median_lead_min': float(np.median(rf_leads)) if rf_leads else None,
            'per_day': per_day, '_rows': [(k, ok) for k, kind, j, ok in rows]}


def held(res, base):
    """days where the day's precision > the day's base precision at ws60r's level (sitting 2)."""
    n = 0
    for dd in DAYS:
        c, p = res['per_day'][dd]
        bl = base['per_day_at_level'].get(dd)
        if p and bl is not None and c / p > bl:
            n += 1
    return n


def at_level(d, r, b):
    """HIS 1129: the base rate at ws60r's own level (D.base_at_level), overall and per day. Writes into b."""
    import data as D
    br = [k for k, ok in b['_rows']]; bo = [ok for k, ok in b['_rows']]; ir = [k for k, ok in r['_rows']]
    if ir and br:
        rate, per = D.base_at_level(d, br, bo, ir)
    else:
        rate, per = None, {1: (0, 0), 0: (0, 0)}
    b['precision_at_level'] = None if rate is None or rate != rate else round(float(rate), 3)
    b['at_level'] = {'above50': list(per[1]), 'below50': list(per[0])}
    pdl = {}
    for dd in DAYS:
        bri = [i for i, k in enumerate(br) if str(d['date'][k]) == dd]
        iri = [k for k in ir if str(d['date'][k]) == dd]
        if bri and iri:
            rt, _ = D.base_at_level(d, [br[i] for i in bri], [bo[i] for i in bri], iri)
            pdl[dd] = None if rt != rt else round(float(rt), 3)
        else:
            pdl[dd] = None
    b['per_day_at_level'] = pdl


def run(name, fn_preds, fn_base, quiet=False):
    """fn_preds(d) -> preds, fn_base(d) -> preds. Returns {'1min': (res, base), '3min': ...}; prints a summary.
    Sitting 2: events are D.events(d) ('50-crossed', 17 per table); the base is taken at ws60r's level."""
    out = {}
    for k in ('1min', '3min'):
        d = load(k)
        r = score(d, fn_preds(d))
        b = score(d, fn_base(d))
        at_level(d, r, b)
        r['days_held'] = held(r, b)
        r.pop('_rows'); b.pop('_rows')
        r['events_rule'] = '50-crossed'
        out[k] = (r, b)
        if not quiet:
            print('%s %s: idea %d/%d=%s ev %d/%d lead %s | rf %d/%d lead %s | held %d/7 || base@lvl %s (raw %d/%d=%s, '
                  'above50 %d/%d below50 %d/%d) ev %d/%d lead %s' % (
                      name, k, r['correct'], r['predictions'], r['precision'], r['events_predicted'], r['events'],
                      r['median_lead_min'], r['runfirst_predicted'], r['runfirst_events'], r['runfirst_median_lead_min'],
                      r['days_held'], b['precision_at_level'], b['correct'], b['predictions'], b['precision'],
                      *b['at_level']['above50'], *b['at_level']['below50'], b['events_predicted'], b['events'],
                      b['median_lead_min']))
            print('   switch %d/%d repeat %d/%d | base switch %d/%d repeat %d/%d' % (*r['switch'], *r['repeat'], *b['switch'], *b['repeat']))
            print('   per_day idea', ' '.join('%s:%d/%d' % (dd[3:], *r['per_day'][dd]) for dd in DAYS),
                  '| base@lvl', ' '.join('%s' % b['per_day_at_level'][dd] for dd in DAYS))
    return out


def ledger_n():
    try:
        return sum(1 for _ in open(FOLDER + 'ledger.jsonl'))
    except FileNotFoundError:
        return 0


def append(entry, out, yes):
    """entry: dict with n, idea, lines, extremum_rule, condition, yes_if, script, learned. out from run()."""
    e = dict(entry)
    e['base'] = {k: out[k][1] for k in out}
    for k in out:
        e[k] = out[k][0]
    e['events_rule'] = '50-crossed'
    e['result'] = 'yes' if yes else 'no'
    assert e['n'] == ledger_n() + 1, 'ledger n out of order'
    with open(FOLDER + 'ledger.jsonl', 'a') as f:
        f.write(json.dumps(e) + '\n')
    print('ledger', e['n'], e['result'])


def pending(entry, out, yes_fn):
    """yes_fn(out) -> bool, the yes_if set before the run. Saves agent09/pending_NN.json for fin.py."""
    yes = bool(yes_fn(out))
    o = {k: list(v) for k, v in out.items()}
    json.dump({'entry': entry, 'out': o, 'yes': yes}, open(FOLDER + 'pending_%02d.json' % entry['n'], 'w'))
    print('n', entry['n'], 'yes_if:', entry['yes_if'], '->', 'yes' if yes else 'no')
    return yes


def roll(x, L, fn='mean'):
    """trailing stat over rows [i-L+1, i] (causal)."""
    out = np.empty(len(x))
    c = np.cumsum(np.r_[0.0, x])
    for i in range(len(x)):
        lo = max(0, i - L + 1)
        if fn == 'mean':
            out[i] = (c[i + 1] - c[lo]) / (i + 1 - lo)
        elif fn == 'min':
            out[i] = x[lo:i + 1].min()
        else:
            out[i] = x[lo:i + 1].max()
    return out


def side_age(x):
    """rows since x last changed side of 50 (0 at the crossing row), and the side (+1 / -1), per row. Causal."""
    _, s = side_runs(x)
    age = np.zeros(len(x), int)
    for i in range(1, len(x)):
        age[i] = age[i - 1] + 1 if s[i] == s[i - 1] else 0
    return age, s
