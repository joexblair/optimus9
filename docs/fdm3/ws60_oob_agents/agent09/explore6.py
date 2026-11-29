"""steering only: for idea 32, which events are predicted (lead, first prediction row, its line) and which are not."""
import numpy as np, h9, common as C
for k in ('1min', '3min'):
    d = h9.load(k)
    g = C.gate30(d, 10 ** 9, 240, 35, ext_fn=lambda x, kind: h9.ext_lookback(x, kind, d['L2h']))
    P = [(z['k'], z['kind'], z['line']) for z in C.ext2(d) if g(z) and d['in_window'][z['k']]]
    ev = d['ev']; prev = -1; out = []
    for e in ev:
        L = [p for p in P if prev < p[0] < e['i']]
        if L and L[-1][1] == e['kind']:
            t0 = L[-1]
            for p in reversed(L):
                if p[1] != e['kind']: break
                t0 = p
            out.append('%s %s lead %d (%s)' % (e['ts_utc'][5:16], e['kind'][:2], (e['i'] - t0[0]) * h9.STEP_MIN[k], t0[2]))
        else:
            out.append('%s %s MISS (%d preds, last %s)' % (e['ts_utc'][5:16], e['kind'][:2], len(L), L[-1][1][:2] if L else '-'))
        prev = e['i']
    print(k); print('  ' + '\n  '.join(out))
