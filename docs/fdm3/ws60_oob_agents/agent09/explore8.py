"""steering only: idea 32 split by predicted kind; and the 2h-lookback ws30r start extremum of the side each event sits on."""
import numpy as np, h9, common as C
for k in ('1min', '3min'):
    d = h9.load(k); m = h9.STEP_MIN[k]
    fn = lambda x, kind: h9.ext_lookback(x, kind, d['L2h'])
    g = C.gate30(d, 10 ** 9, 240, 35, ext_fn=fn); X = h9.both(fn, d['ws30r']); age, s = h9.side_age(d['ws30r'])
    ev = d['ev']; ei = np.array([e['i'] for e in ev])
    for kind in ('over77', 'under23'):
        P = [z['k'] for z in C.ext2(d) if g(z) and d['in_window'][z['k']] and z['kind'] == kind]
        ok = [ev[np.searchsorted(ei, p, side='right')]['kind'] == kind for p in P if np.searchsorted(ei, p, side='right') < len(ei)]
        print(k, kind, '%d/%d' % (sum(ok), len(ok)))
    print(' ', ' '.join('%s%s:%s%.0f/a%d' % (e['ts_utc'][5:10], e['kind'][0], 'T' if h9.last_ext_before(X, e['i'])['ext'] == 'trough' else 'P', h9.last_ext_before(X, e['i'])['v'], age[e['i']] * m) for e in ev))
