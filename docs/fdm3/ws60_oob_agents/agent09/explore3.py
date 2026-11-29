"""steering only: at each run-first event (1min), each line's last stretch trough/peak known before the event: value and age (min)."""
import numpy as np, h9
d = h9.load('1min'); ev = d['ev']
EX = {n: h9.both(h9.ext_stretch, d[n]) for n in h9.LINES5}
prev = None
for e in ev:
    if e['kind'] == prev: continue
    prev = e['kind']; i = e['i']
    want = 'trough' if e['kind'] == 'over77' else 'peak'
    s = []
    for n in h9.LINES5:
        L = [z for z in EX[n] if z['k'] <= i]
        t = [z for z in L if z['ext'] == want]
        o = [z for z in L if z['ext'] != want]
        z = t[-1]; q = o[-1]
        s.append('%s %s%.0f@%d/%s%.0f@%d' % (n[2:-1], want[0], z['v'], i - z['e'], 'pt'[want == 'peak'], q['v'], i - q['e']))
    print(e['ts_utc'], e['kind'], 'ws60r2hmin %.0f max %.0f' % (d['ws60r'][i-120:i].min(), d['ws60r'][i-120:i].max()), ' | '.join(s))
