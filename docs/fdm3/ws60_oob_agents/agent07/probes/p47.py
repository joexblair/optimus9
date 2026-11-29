"""probe: idea 47 predictions with their line and the line states at T (steering print, not a ledger entry)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import numpy as np, helper as H, cond2 as C2
w = sys.argv[1] if len(sys.argv) > 1 else '1min'
d, ev = H.get(w)
evi = np.array([e['i'] for e in ev]); evk = [e['kind'] for e in ev]
rows = []
for L in C2.LS4:
    for e in H.ex_of(w, L, 'rise', 10):
        t = e['known']
        if not d['in_window'][t]: continue
        if e['kind'] == 'trough' and (C2.ctx41_tr(w, t) or C2.far_tr(w, t)): k = 'over77'
        elif e['kind'] == 'peak' and (C2.ctx41_pk(w, t) or C2.far_pk(w, t)): k = 'under23'
        else: continue
        j = int(np.searchsorted(evi, t, side='right'))
        if j >= len(evi): continue
        ok = evk[j] == k
        far = C2.far_tr(w, t) if k == 'over77' else C2.far_pk(w, t)
        rows.append((t, L, k, ok, far, e['val'], j))
rows.sort()
for t, L, k, ok, far, v, j in rows:
    if ok and '-a' not in sys.argv: continue
    print(d['ts_utc'][t], L, k[:2], 'OK ' if ok else 'BAD', 'far' if far else 'near', 'xv %.1f' % v,
          '30r %.1f ext %.1f' % (d['ws30r'][t], C2.run_ext(w)[t]), '15r %.1f 10r %.1f 5r %.1f 3r %.1f' % tuple(d[x][t] for x in ('ws15r','ws10r','ws5r','ws3r')),
          '-> ev', ev[j]['ts_utc'][5:16], ev[j]['kind'][:2], 'prev', ev[j-1]['ts_utc'][5:16] if j else '-')
