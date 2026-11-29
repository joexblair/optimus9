"""agent08 chat round 1: C48 (agent10 idea 95) with its seam-step threshold read causally.
C48 compares ws60r's latest 60-min seam step with the median |seam step| over the WHOLE table (6.824 / 6.710), which
reads rows after T. Here the threshold at row T is the median |seam step| over the 60-min seam rows at or before T
(from the table's first row, 2026-09-27 22:00:00). Everything else is agent10's own code. Writes capt/C48c.json.
python3 -B c48_causal.py"""
import contextlib, io, json
import numpy as np
import cap
cap.into('agent10')
import h10 as H, h10x as X, h10y as Y, i95
import data as D
out = {}
for k in cap.T:
    d = H.load(k)
    s = np.flatnonzero(np.asarray(D.seam_in_row(d, 60), bool)); s = s[s > 0]
    steps = np.abs(d['ws60r'][s] - d['ws60r'][s - 1])
    run = np.full(len(d['ws60r']), np.nan)
    for q, row in enumerate(s):
        run[row:] = np.median(steps[:q + 1])
    i, kk = i95.trig(d)
    st = Y.seam_step(d, 'ws60r', 60)[i]
    a = X.beyond(d, i, kk)
    b = X.infence(d, i) & (X.sg(kk) * st >= run[i])
    b[b] = Y.recross(d, i[b], kk[b])
    m = a | b
    r = H.score(d, i[m], kk[m])
    out[k] = {'preds': cap.pack(zip(list(i[m]), list(kk[m]))), 'author': cap.num(r),
              'thr_at_window_open': float(run[np.flatnonzero(d['in_window'])[0]]), 'thr_end': float(run[-1])}
    print(k, out[k]['author'], 'threshold at window open %.3f, at the end %.3f' % (out[k]['thr_at_window_open'], out[k]['thr_end']))
with cap._open(cap.ME + 'capt/C48c.json', 'w') as fh:
    json.dump(out, fh, default=lambda o: o.item() if hasattr(o, 'item') else str(o))

# days held and the base at level with agent10's own evaluate (base = every ws3r cross-rule extremum, as C48)
def gen_c(d):
    s = np.flatnonzero(np.asarray(D.seam_in_row(d, 60), bool)); s = s[s > 0]
    steps = np.abs(d['ws60r'][s] - d['ws60r'][s - 1])
    run = np.full(len(d['ws60r']), np.nan)
    for q, row in enumerate(s):
        run[row:] = np.median(steps[:q + 1])
    i, kk = i95.trig(d)
    st = Y.seam_step(d, 'ws60r', 60)[i]
    a = X.beyond(d, i, kk)
    b = X.infence(d, i) & (X.sg(kk) * st >= run[i])
    b[b] = Y.recross(d, i[b], kk[b])
    m = a | b
    return i[m], kk[m]


with contextlib.redirect_stdout(io.StringIO()):
    R = H.evaluate(gen_c, i95.trig)
for k in cap.T:
    print(k, 'days held', R[k]['days_held'], 'base at level', R['base'][k].get('precision_at_level'), 'per day', R[k]['per_day'])
