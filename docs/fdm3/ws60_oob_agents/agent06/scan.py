"""orientation scan (not ledger entries): for a set of resolved predictions, the correct rate split by a feature at
its median. Features are read at the prediction's known row T (causal), mirrored so that 'high' means 'toward the
predicted oob' (trough: value; peak: 100 - value)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06')
import numpy as np, h6, h6b, ideas2 as I2
import ideas as I1


def feats(d, R, pred_line):
    st = d['step']; lb = d['lb']
    ex = {l: h6.ext_close(d, l) for l in h6.FAST}
    exk = {e['known']: e for e in ex[pred_line]}
    lastrow = np.zeros(len(d['ws60r']), int); j = 0; cur = 0
    for t in range(len(lastrow)):
        while j < len(d['ev_i']) and d['ev_i'][j] <= t:
            cur = d['ev_i'][j]; j += 1
        lastrow[t] = cur
    dn60, up60 = h6.cross50(d['ws60r'])
    F = {}
    for T, s, jj, ok in R:
        m = (lambda v: v if s == 1 else 100 - v)
        f = {}
        for l in h6.LINES:
            f['%s@T' % l] = m(d[l][T])
        for l in h6.FAST:
            le = I1.last_ext_before(ex[l], T, s)
            f['%s last same-kind ext (mirr, low=deep)' % l] = m(le['val']) if le else np.nan
            lo = I1.last_ext_before(ex[l], T, -s)
            f['%s last opp-kind ext (mirr)' % l] = m(lo['val']) if lo else np.nan
        f['min since last event'] = (T - lastrow[T]) * st
        seg = d['ws60r'][lastrow[T]:T + 1]
        f['ws60r 50-crosses since last event'] = int(((seg[:-1] - 50) * (seg[1:] - 50) < 0).sum())
        f['ws60r change over 60 min (signed)'] = (d['ws60r'][T] - d['ws60r'][max(0, T - 60 // st)]) * s
        f['ws60r min since event (mirr)'] = (seg.min() if s == 1 else 100 - seg.max())
        f['pred ext val (mirr)'] = m(exk[T]['val']) if T in exk else np.nan
        f['pred ext age min'] = (T - exk[T]['at']) * st if T in exk else np.nan
        F[(T, s)] = (ok, f)
    return F


def split(F):
    keys = list(next(iter(F.values()))[1].keys())
    out = []
    for k in keys:
        v = np.array([F[x][1][k] for x in F], float); ok = np.array([F[x][0] for x in F], float)
        g = ~np.isnan(v)
        if g.sum() < 6:
            continue
        med = np.median(v[g])
        hi = g & (v > med); lo = g & (v <= med)
        out.append((k, med, ok[lo].sum(), lo.sum(), ok[hi].sum(), hi.sum()))
    return out
