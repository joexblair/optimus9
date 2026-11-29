"""steering only (sitting 2, new events): at each ws60r-to-oob, ws30r side, side age, ws30r max/min since its 50 cross,
ws15r side age; and for idea 25 the failed predictions (repeat kind) with the same reads."""
import numpy as np, h9, common as C
for k in ('1min', '3min'):
    d = h9.load(k); m = h9.STEP_MIN[k]; w30 = d['ws30r']
    age, s = h9.side_age(w30); a15, s15 = h9.side_age(d['ws15r'])
    def st(i):
        a0 = i - age[i]; seg = w30[a0:i + 1]
        return 'ws30r %3.0f side %+d age %4d max %3.0f min %3.0f | ws15r side %+d age %4d' % (w30[i], s[i], age[i] * m, seg.max(), seg.min(), s15[i], a15[i] * m)
    print(k, 'EVENTS')
    for e in d['ev']:
        print('  ', e['ts_utc'][5:16], e['kind'][:2], st(e['i']))
    ex = C.ext2(d); keep = C.gate30(d, 120, 240, 25)
    ei = np.array([e['i'] for e in d['ev']])
    print(k, 'idea25 FAILS')
    for z in ex:
        kk = z['k']
        if not d['in_window'][kk] or not keep(z): continue
        j = np.searchsorted(ei, kk, side='right')
        if j >= len(ei) or d['ev'][j]['kind'] == z['kind']: continue
        print('  ', d['ts_utc'][kk][5:16], z['line'], z['ext'][0], 'v%.0f' % z['v'], st(kk), '| last ev', d['ev'][j-1]['ts_utc'][5:16] if j else '-', 'next', d['ev'][j]['ts_utc'][5:16])
