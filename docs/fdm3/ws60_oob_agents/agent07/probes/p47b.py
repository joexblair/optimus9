"""probe: idea 47 predictions OK vs BAD by ws30r timing features (steering print only)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import numpy as np, helper as H, cond2 as C2, cond21 as C
w = sys.argv[1]
d, ev = H.get(w); st = H.STEP[w]
evi = np.array([e['i'] for e in ev]); evk = [e['kind'] for e in ev]
x = d['ws30r']; up, dn = C.lc(w)
# first oob row since the last cross
n = len(x); first_oob = np.full(n, -1); cur = -1
for t in range(1, n):
    if (x[t-1] <= 50 < x[t]) or (x[t-1] >= 50 > x[t]): cur = -1
    if cur < 0 and (x[t] > 77 or x[t] < 23): cur = t
    first_oob[t] = cur
res = {True: [], False: []}
seen = set()
for L in C2.LS4:
    for e in H.ex_of(w, L, 'rise', 10):
        t = e['known']
        if not d['in_window'][t]: continue
        if e['kind'] == 'trough' and (C2.ctx41_tr(w, t) or C2.far_tr(w, t)): k = 'over77'
        elif e['kind'] == 'peak' and (C2.ctx41_pk(w, t) or C2.far_pk(w, t)): k = 'under23'
        else: continue
        if (t, k) in seen: continue
        seen.add((t, k))
        j = int(np.searchsorted(evi, t, side='right'))
        if j >= len(evi): continue
        ok = evk[j] == k
        c = max(up[t], dn[t])
        res[ok].append(((t - c) * st, ((t - first_oob[t]) * st if first_oob[t] >= 0 else -1), abs(x[t] - 50), (evi[j]-t)*st))
for ok in (True, False):
    a = np.array(res[ok])
    print(w, 'OK ' if ok else 'BAD', len(a), 'min since ws30r 50-cross q10/50/90', np.percentile(a[:,0], [10,50,90]).round(),
          '| min since first oob', np.percentile(a[:,1], [10,50,90]).round(), '| |ws30r-50|', np.percentile(a[:,2], [10,50,90]).round(1))
