import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import numpy as np, helper as H
w = '1min'; d, ev = H.get(w); x = d['ws30r']; ts = d['ts_utc']
a, b = sys.argv[1], sys.argv[2]
i0 = int(np.flatnonzero(ts >= a)[0]) if hasattr(ts, 'shape') else [i for i, s in enumerate(ts) if s >= a][0]
i1 = [i for i, s in enumerate(ts) if s >= b][0]
for t in range(i0 + 1, i1 + 1):
    if (x[t-1] <= 50 < x[t]) or (x[t-1] >= 50 > x[t]): print(ts[t], 'ws30r cross', 'over' if x[t] > 50 else 'under', '50')
    for c in (23, 77):
        if (x[t-1] <= c < x[t]) or (x[t-1] >= c > x[t]): print(ts[t], 'ws30r cross', 'over' if x[t] > c else 'under', c)
for e in H.ex_of(w, 'ws30r', 'rise', 10):
    if i0 <= e['known'] <= i1: print(ts[e['at']], 'ws30r', e['kind'], '%.1f' % e['val'], 'known', ts[e['known']])
for e in ev:
    if i0 <= e['i'] <= i1: print(e['ts_utc'], 'EVENT', e['kind'])
