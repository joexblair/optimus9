"""agent09 sitting 3 helpers: per-event and per-fail steering reads (short prints), and reusable gate builders."""
import sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09')
import numpy as np
import h9
import common as C


def L2(d):
    return lambda x, kind: h9.ext_lookback(x, kind, d['L2h'])


def g47(d, deep=35, maxage=240, deep_pk=None):
    """the idea-47 ws30r gate (ws30r side, age <= maxage min, 2h-lookback start extremum <= deep / >= 100-deep).
    deep_pk: a separate depth for peaks (>= 100 - deep_pk) when given."""
    if deep_pk is None:
        return C.gate30(d, 10 ** 9, maxage, deep, ext_fn=L2(d))
    gt = C.gate30(d, 10 ** 9, maxage, deep, ext_fn=L2(d))
    gp = C.gate30(d, 10 ** 9, maxage, deep_pk, ext_fn=L2(d))
    return lambda z, dd=None: (gt(z) if z['ext'] == 'trough' else gp(z))


def ev_table(d, preds):
    """one short line per event: kind, ts, predicted y/n, lead, preds before it (correct / all)."""
    ev = d['ev']; ei = np.array([e['i'] for e in ev]); win = d['in_window']
    P = sorted({(int(k), kd) for k, kd in preds if win[int(k)]})
    by = {}
    for k, kd in P:
        j = int(np.searchsorted(ei, k, side='right'))
        if j < len(ei):
            by.setdefault(j, []).append((k, kd))
    out = []
    for j, e in enumerate(ev):
        Lp = by.get(j, [])
        ok = sum(kd == e['kind'] for k, kd in Lp)
        hit = bool(Lp) and Lp[-1][1] == e['kind']
        lead = None
        if hit:
            t0 = Lp[-1][0]
            for k, kd in reversed(Lp):
                if kd != e['kind']:
                    break
                t0 = k
            lead = (d['ts_ms'][e['i']] - d['ts_ms'][t0]) / 60000.0
        out.append((e['ts_utc'], e['kind'], 'Y' if hit else '-', lead, ok, len(Lp)))
    return out


def show_ev(name, f):
    for k in ('1min', '3min'):
        d = h9.load(k)
        T = ev_table(d, f(d))
        print(name, k, ' '.join('%s%s%s:%s(%d/%d)' % (t[0][5:16].replace(' ', '_'), t[1][0], t[2], '' if t[3] is None else int(t[3]), t[4], t[5]) for t in T))


def fails(d, preds):
    ev = d['ev']; ei = np.array([e['i'] for e in ev]); win = d['in_window']
    out = []
    for k, kd in sorted({(int(k), kd) for k, kd in preds if win[int(k)]}):
        j = int(np.searchsorted(ei, k, side='right'))
        if j < len(ei) and ev[j]['kind'] != kd:
            out.append((d['ts_utc'][k], kd, ev[j]['ts_utc']))
    return out


def last_kinds(d, lines, fn=None):
    """per line: the sorted list of its extrema (2h lookback by default) for last_ext_before lookups."""
    fn = fn or L2(d)
    return {ln: h9.both(fn, d[ln]) for ln in lines}


def count_deep(X, z, deep):
    """how many lines in X have a last extremum (known <= z['k']) of z's kind at depth <= deep (trough) / >= 100-deep."""
    n = 0
    for ln, E in X.items():
        q = h9.last_ext_before(E, z['k'])
        if q is None or q['ext'] != z['ext']:
            continue
        if (z['ext'] == 'trough' and q['v'] <= deep) or (z['ext'] == 'peak' and q['v'] >= 100 - deep):
            n += 1
    return n


def g_jp(d, deep=35, lo=60, hi=240, gate_line='ws30r'):
    """jag-proof ws30r gate: the side age is counted from the FIRST 50 cross that found the same 2h-lookback start
    extremum (same row e), so a jag re-cross that finds the same extremum does not restart the age. keep(z): gate_line on
    z's side at k, its last 2h-lookback extremum (known <= k) is z's kind and deep (<= deep / >= 100-deep), and the
    jag-proof age at k is in (lo, hi] min (lo None = no minimum)."""
    x = d[gate_line]; _, s = h9.side_runs(x); m = h9.STEP_MIN[d['k']]
    X = h9.both(L2(d), x); first = {}
    for q in X:
        first.setdefault((q['ext'], q['e']), q['k'])
    def keep(z, dd=None):
        k = z['k']; up = z['ext'] == 'trough'
        if s[k] != (1 if up else -1):
            return False
        q = h9.last_ext_before(X, k)
        if q is None or q['ext'] != z['ext']:
            return False
        if not ((up and q['v'] <= deep) or (not up and q['v'] >= 100 - deep)):
            return False
        a = (k - first[(q['ext'], q['e'])]) * m
        return (lo is None or a > lo) and a <= hi
    return keep


def agree_mk(d, lines, gate, helper_of='ws10r'):
    """predictions: extrema of `lines` under `gate`; a line other than helper_of counts only when the last stretch
    extremum of helper_of (known <= k) is the same kind."""
    X = h9.both(h9.ext_stretch, d[helper_of])
    def agree(z, dd=None):
        if z['line'] == helper_of:
            return True
        q = h9.last_ext_before(X, z['k'])
        return q is not None and q['ext'] == z['ext']
    return C.preds(C.ext2(d, None, lines), C.both_and(gate, agree), d)


def ext_new(x, kind, L):
    """stretch extremum kept only when it is the ACTUAL extremum over the 2h lookback (his words: "the lines are jagged,
    so a 2 hour lookback is needed to find the actual extremum"): a trough known at b (cross back over 50) counts when
    its stretch min <= min of x over [b-L, b]; peaks mirror it. A jag stretch whose min is not the 2h min is dropped."""
    out = []
    for z in h9.ext_stretch(x, kind):
        b = z['k']; lo = max(0, b - L); seg = x[lo:b + 1]
        if (kind == 'trough' and z['v'] <= seg.min()) or (kind == 'peak' and z['v'] >= seg.max()):
            out.append(z)
    return out
