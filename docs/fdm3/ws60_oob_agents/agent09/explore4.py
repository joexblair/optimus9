"""steering only: idea 16 predictions on 1min with outcome, ws30r value / side age, ws15r, and the next event."""
import numpy as np, h9
d = h9.load('1min'); ev = d['ev']; ei = np.array([e['i'] for e in ev])
age, s = h9.side_age(d['ws30r'])
for z in h9.both(h9.ext_stretch, d['ws10r']):
    k = z['k']
    if not d['in_window'][k]: continue
    if not (s[k] == (1 if z['ext'] == 'trough' else -1) and age[k] > 120): continue
    j = np.searchsorted(ei, k, side='right')
    if j >= len(ei): continue
    e = ev[j]; ok = e['kind'] == z['kind']
    print(d['ts_utc'][k], z['ext'][0], 'v%.0f' % z['v'], 'ok' if ok else 'XX', 'ws30r %.0f age %d ws15r %.0f ws5r %.0f ws3r %.0f' % (d['ws30r'][k], age[k], d['ws15r'][k], d['ws5r'][k], d['ws3r'][k]), '| next', e['kind'], e['ts_utc'][5:16], '%.0f min' % ((e['i'] - k)))
