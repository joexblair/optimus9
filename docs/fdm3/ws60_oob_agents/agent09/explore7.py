"""steering only: idea 32 fails on both tables, with ws30r value / side age / start depth, ws15r, ws10r value, last and next event."""
import numpy as np, h9, common as C
for k in ('1min', '3min'):
    d = h9.load(k); m = h9.STEP_MIN[k]
    fn = lambda x, kind: h9.ext_lookback(x, kind, d['L2h'])
    g = C.gate30(d, 10 ** 9, 240, 35, ext_fn=fn); X = h9.both(fn, d['ws30r']); age, s = h9.side_age(d['ws30r'])
    ev = d['ev']; ei = np.array([e['i'] for e in ev])
    print(k)
    for z in C.ext2(d):
        kk = z['k']
        if not d['in_window'][kk] or not g(z): continue
        j = np.searchsorted(ei, kk, side='right')
        if j >= len(ei) or ev[j]['kind'] == z['kind']: continue
        q = h9.last_ext_before(X, kk)
        print('  %s %s %s v%.0f | ws30r %.0f age %d start %.0f | ws15r %.0f | last %s next %s' % (d['ts_utc'][kk][5:16], z['line'], z['ext'][0], z['v'], d['ws30r'][kk], age[kk] * m, q['v'], d['ws15r'][kk], ev[j - 1]['ts_utc'][5:16] if j else '-', ev[j]['ts_utc'][5:16]))
