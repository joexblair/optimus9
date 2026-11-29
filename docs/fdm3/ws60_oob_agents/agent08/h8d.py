"""agent08 helper, sitting 4: diagnostics and more causal states, built on h8 / h8b / h8c.

Every state array here is causal: its value at row t uses rows <= t only. evtab() uses the event truth and is a
diagnostic only (it never feeds a rule).
"""
import numpy as np

import h8
import h8b
import h8c

DAYS = h8.DAYS
SRC = h8.SRC


def evtab(table, preds, show=True):
    """diagnostic: per event k: ts, kind, predicted?, lead, number of predictions in its gap and how many wrong."""
    g = h8.get(table); d = g['d']; E = g['E']; K = g['K']
    r = h8.score(table, preds)
    pe = r['_pred_ev']; it = iter(r['_leads'])
    rows, ok = r['_rows'], r['_ok']
    out = []
    for k in range(len(E)):
        a = E[k - 1] if k else -1
        m = (rows >= a) & (rows < E[k]) if k else (rows < E[k])
        ld = next(it) if pe[k] else None
        out.append((k, d['ts_utc'][E[k]], K[k], bool(pe[k]), ld, int(m.sum()), int((m & ~ok).sum())))
    if show:
        print(' '.join('%d%s%s:%s/%s' % (k, 'o' if kd == 'over77' else 'u', 'Y' if p else '-', n - w, n)
                       for k, ts, kd, p, ld, n, w in out))
    return out


def quick(preds_fn, tag=''):
    """one line per table: correct/pred, events, lead"""
    for tb in ('1min', '3min'):
        r = h8.score(tb, preds_fn(tb))
        print(tag, tb, '%d/%d=%s ev %d/%d lead %s' % (r['correct'], r['predictions'], r['precision'],
                                                     r['events_predicted'], r['events'], r['median_lead_min']))


def dir_preds(table, state, srcs=('ws10r',), ref='ws30r', rule='x50b'):
    """the idea-57 form: a trough of a source line predicts over77 when state[t] == -1 and ref[t] > ref[loc];
    a peak predicts under23 when state[t] == +1 and ref[t] < ref[loc]."""
    w = h8.get(table)['d'][ref]
    return h8b.src_preds(table, lambda t, k, e, ln: (k == 'trough' and state[t] == -1 and w[t] > w[e['loc']]) or
                         (k == 'peak' and state[t] == 1 and w[t] < w[e['loc']]), list(srcs), rule)


def st55(table, ref='ws30r'):
    a = h8b.lag_oob(table, ref); c = h8c.rel_depth(table, ref)
    return np.where(a == c, a, 0)


def maj3(table, ref='ws30r'):
    s = h8b.lag_oob(table, ref) + h8c.rel_depth(table, ref) + h8c.stretch_dur(table, ref)
    return np.where(s <= -1, -1, np.where(s >= 1, 1, 0))


def prev_same(table, line, rule='x50b'):
    """for each extremum of the line (rule, known at e['t']): the value of the previous extremum of the same kind
    (nan for the first). Returns a list of (e, prev_val)."""
    out = []; last = {'trough': float('nan'), 'peak': float('nan')}
    for e in h8.X(table, line, rule):
        out.append((e, last[e['kind']])); last[e['kind']] = e['val']
    return out


def hl_preds(table, line, rule='x50b', extra=None):
    """a trough higher than the previous trough predicts over77; a peak lower than the previous peak predicts
    under23. extra(t, kind, e) -> bool adds a condition."""
    out = []
    for e, pv in prev_same(table, line, rule):
        if pv != pv:
            continue
        ok = (e['kind'] == 'trough' and e['val'] > pv) or (e['kind'] == 'peak' and e['val'] < pv)
        if ok and (extra is None or extra(e['t'], e['kind'], e)):
            out.append((e['t'], h8.side_of(e['kind'])))
    return out


def ext_xref(table, line, ref, rule_tag=None):
    """Rule XREF (the line read against a slower line). After the line crosses under 50 it searches a trough: the
    trough is KNOWN at the first row t where the line crosses over `ref` (x[t-1] <= r[t-1] and x[t] > r[t]) or crosses
    back over 50, whichever comes first; its value = the min over the 2 h lookback [t-L, t], loc = that row. One trough
    per cross under 50. A peak mirrors it after a cross over 50 (first cross under ref or back under 50)."""
    g = h8.get(table)
    cache = g.setdefault('xc', {})
    key = (line, 'xref', ref)
    if key in cache:
        return cache[key]
    x = g['d'][line]; r = g['d'][ref]; L = g['L']; n = len(x)
    out = []; mode = None; done = True
    for t in range(1, n):
        up50 = x[t - 1] <= 50 < x[t]; dn50 = x[t - 1] >= 50 > x[t]
        upr = x[t - 1] <= r[t - 1] and x[t] > r[t]; dnr = x[t - 1] >= r[t - 1] and x[t] < r[t]
        a = max(0, t - L)
        if mode == 'trough' and not done and (upr or up50):
            j = a + int(np.argmin(x[a:t + 1])); out.append({'t': t, 'kind': 'trough', 'val': float(x[j]), 'loc': j}); done = True
        elif mode == 'peak' and not done and (dnr or dn50):
            j = a + int(np.argmax(x[a:t + 1])); out.append({'t': t, 'kind': 'peak', 'val': float(x[j]), 'loc': j}); done = True
        if dn50:
            mode, done = 'trough', False
        elif up50:
            mode, done = 'peak', False
    cache[key] = out
    return out


def lag_rule(table, line, rule, hi=77.0, lo=23.0):
    """per row t: lag_oob read at the known rows of the line's extrema under `rule` (a key in the h8 extremum cache):
    at a trough's known row the state becomes -1 when the trough value < lo; at a peak's known row +1 when > hi.
    Otherwise it keeps its value."""
    g = h8.get(table)
    key = ('lagrule', line, rule, hi, lo)
    if key in g:
        return g[key]
    n = len(g['d'][line]); out = np.zeros(n, int); ev = {}
    for e in h8.X(table, line, rule):
        if e['kind'] == 'trough' and e['val'] < lo:
            ev[e['t']] = -1
        elif e['kind'] == 'peak' and e['val'] > hi:
            ev[e['t']] = 1
    cur = 0
    for t in range(n):
        cur = ev.get(t, cur); out[t] = cur
    g[key] = out
    return out


def reld_rule(table, line, rule):
    """rel_depth on the line's extrema under `rule`: -1 = last known trough deeper below 50 than the last known peak is
    above 50, +1 the other way, 0 unknown / equal."""
    vt = h8b.lastext_of(table, line, 'trough', rule)[0]
    vp = h8b.lastext_of(table, line, 'peak', rule)[0]
    dt = 50 - vt; dp = vp - 50
    return np.where(np.isnan(dt) | np.isnan(dp), 0, np.sign(dp - dt)).astype(int)


def st_rule(table, line, rule):
    a = lag_rule(table, line, rule); c = reld_rule(table, line, rule)
    return np.where(a == c, a, 0)


def reg_xref(table, line, ref):
    """register the XREF extrema of line vs ref in the h8 cache under rule name 'xr_<ref>' and return the name"""
    name = 'xr_' + ref
    h8.get(table).setdefault('xc', {})[(line, name, None)] = ext_xref(table, line, ref)
    return name


def ext_xref_new(table, line, ref):
    """Rule XREF-N: XREF with the X50 reading of 'a new extremum for each peak and trough': the min / max is taken over
    [max(t - 2 h, previous extremum's row), t], so it can never be an older extremum's row."""
    g = h8.get(table)
    cache = g.setdefault('xc', {})
    key = (line, 'xrn_' + ref, None)
    if key in cache:
        return 'xrn_' + ref
    x = g['d'][line]; r = g['d'][ref]; L = g['L']; n = len(x)
    out = []; mode = None; done = True; last_loc = 0
    for t in range(1, n):
        up50 = x[t - 1] <= 50 < x[t]; dn50 = x[t - 1] >= 50 > x[t]
        upr = x[t - 1] <= r[t - 1] and x[t] > r[t]; dnr = x[t - 1] >= r[t - 1] and x[t] < r[t]
        a = max(t - L, last_loc)
        if mode == 'trough' and not done and (upr or up50):
            j = a + int(np.argmin(x[a:t + 1])); out.append({'t': t, 'kind': 'trough', 'val': float(x[j]), 'loc': j}); done = True; last_loc = j
        elif mode == 'peak' and not done and (dnr or dn50):
            j = a + int(np.argmax(x[a:t + 1])); out.append({'t': t, 'kind': 'peak', 'val': float(x[j]), 'loc': j}); done = True; last_loc = j
        if dn50:
            mode, done = 'trough', False
        elif up50:
            mode, done = 'peak', False
    cache[key] = out
    return 'xrn_' + ref
