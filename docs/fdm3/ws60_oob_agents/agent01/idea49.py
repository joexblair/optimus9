"""idea 49: idea 43 with relative depth: the ws3r trough is under ws60r's own 2 h low (the ws3r peak over ws60r's 2 h high)."""
import h, h2
import numpy as np
def f(d, e, T):
    j = h2.w60_ext_row(d, T, e['kind'])
    v = d['ws60r'][j]
    return j < e['at'] and (e['val'] < v if e['kind'] == 'trough' else e['val'] > v)
pred = lambda d: h2.band(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f))
base = lambda d: h.allext(d, 'ws3r')
base_in = lambda d: h2.band(d, h.allext(d, 'ws3r'))
h2.run(49, 'Idea 43 with relative depth: the ws3r trough value is under ws60r\'s own 2 h low (the ws3r peak over ws60r\'s 2 h high).',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; ws60r 2 h low = min of ws60r over [T-2h, T], last row on ties',
       'idea 43 AND ws3r trough value < ws60r 2 h low value -> over77; peaks mirrored (ws3r peak > ws60r 2 h high) -> under23; lasts until the next ws60r-to-oob',
       'yes_b2 AND precision > idea 43 (0.946 / 0.931) AND events predicted >= 14, on both tables',
       'idea49.py', pred, base, yes_fn=lambda r: h2.yes_b2(r) and all(r[k][0]['precision'] > {'1min': 0.946, '3min': 0.931}[k] and r[k][0]['events_predicted'] >= 14 for k in r),
       base2_fn=base_in, base2_name='base_inband')
