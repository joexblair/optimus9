"""idea 41: idea 40 (in-band idea 27) with the idea 36 depth: the ws3r trough under 23 (peak over 77)."""
import h, h2
def band(d, P):
    w = d['ws60r']
    return [(t, k) for t, k in P if (k == 'over77' and 23 <= w[t] < 50) or (k == 'under23' and 50 < w[t] <= 77)]
f = lambda d, e, T: e['val'] < 23 if e['kind'] == 'trough' else e['val'] > 77
pred = lambda d: band(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f))
base = lambda d: h.allext(d, 'ws3r')
base_in = lambda d: band(d, h.allext(d, 'ws3r'))
h2.run(41, 'Idea 40 (idea 27 inside the band) with the ws3r trough under 23 (peak over 77).',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; depth = the ws3r extremum value',
       'ws3r trough < 23 AND ws10r, ws15r, ws30r last troughs AND 23 <= ws60r[T] < 50 -> over77; peaks mirrored (ws3r peak > 77, 50 < ws60r[T] <= 77) -> under23; lasts until the next ws60r-to-oob',
       'yes_b2 (precision >= base_inband + 0.10, held vs it >= 5 of 7, >= 10 predictions) AND precision > idea 40 (0.921 / 0.900) AND events predicted >= 13, on both tables',
       'idea41.py', pred, base, yes_fn=lambda r: h2.yes_b2(r) and all(r[k][0]['precision'] > {'1min': 0.921, '3min': 0.900}[k] and r[k][0]['events_predicted'] >= 13 for k in r),
       base2_fn=base_in, base2_name='base_inband')
