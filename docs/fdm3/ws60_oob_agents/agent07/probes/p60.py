import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import os; os.environ['AG7_PROBE'] = '1'
import numpy as np, helper as H
sys.argv = ['x']; exec(open('i60.py').read().split('bs = lambda')[0])
for w in H.TABLES:
    d, ev = H.get(w); evi = np.array([e['i'] for e in ev])
    r = H.score(w, pr(w))
    for i, k, ok in r['_resolved']:
        j = int(np.searchsorted(evi, i, side='right'))
        print(w, d['ts_utc'][i], k[:2], 'OK ' if ok else 'BAD', ' '.join('%s %.1f' % (L[:-1], d[L][i]) for L in H.LINES5), '| ->', ev[j]['ts_utc'][5:16], ev[j]['kind'][:2], '| prev', ev[j-1]['ts_utc'][5:16] if j else '-', ev[j-1]['kind'][:2] if j else '')
