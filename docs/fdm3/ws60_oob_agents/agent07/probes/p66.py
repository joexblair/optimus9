import sys, os; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
os.environ['AG7_PROBE'] = '1'
import numpy as np, helper as H, cond2 as C2, cond3 as C3
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('i66.py').read().replace('C3.show()', ''))
    A = {w: H.LAST[w] for w in H.TABLES}
    exec(open('i59.py').read().replace('C3.show()', ''))
    B = {w: H.LAST[w] for w in H.TABLES}
for w in H.TABLES:
    d, ev = H.get(w); evi = np.array([e['i'] for e in ev])
    ra = H.score(w, A[w])['_resolved']; rb = set((i, k) for i, k, ok in H.score(w, B[w])['_resolved'])
    for i, k, ok in ra:
        if (i, k) in rb: continue
        if ok and '-a' not in sys.argv: continue
        j = int(np.searchsorted(evi, i, side='right'))
        print(w, d['ts_utc'][i], k[:2], 'OK ' if ok else 'BAD', ' '.join('%s %.1f' % (L[:-1], d[L][i]) for L in H.LINES5), 'ext30 %.1f' % C2.run_ext(w)[i], '| ->', ev[j]['ts_utc'][5:16], ev[j]['kind'][:2], '| prev', ev[j-1]['ts_utc'][5:16] if j else '-')
