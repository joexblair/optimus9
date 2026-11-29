"""steering only: precision of ws30r stretch extrema by bins of a few features (1min)."""
import numpy as np, h9
for k in ('1min','3min'):
    d = h9.load(k); ev = d['ev']; ei = np.array([e['i'] for e in ev]); ek = [e['kind'] for e in ev]
    ex = h9.both(h9.ext_stretch, d['ws30r'])
    rows = []
    for z in ex:
        kk = z['k']
        if not d['in_window'][kk]: continue
        j = np.searchsorted(ei, kk, side='right')
        if j >= len(ei): continue
        ok = ek[j] == z['kind']
        last = ek[j-1] if j > 0 else None
        rows.append((z, ok, last, d['ws60r'][kk]))
    # by agreement with last event kind
    for agree in (True, False):
        s = [r[1] for r in rows if (r[2] == r[0]['kind']) == agree]
        print(k, 'pred kind == last event kind' if agree else 'pred kind != last event kind', '%d/%d' % (sum(s), len(s)))
    # by ws60r level bins (understanding only)
    for lo, hi in ((0,23),(23,40),(40,60),(60,77),(77,101)):
        for ext in ('trough','peak'):
            s = [r[1] for r in rows if r[0]['ext']==ext and lo <= r[3] < hi]
            print(k, ext, 'ws60r in [%d,%d)'%(lo,hi), '%d/%d'%(sum(s),len(s)), end=' | ')
        print()
