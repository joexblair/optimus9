"""idea 43: idea 40 (in-band idea 27) AND the idea 42 positioning (ws60r's 2 h low earlier than the ws3r trough row)."""
import h, h2
f = lambda d, e, T: h2.w60_ext_row(d, T, e['kind']) < e['at']
pred = lambda d: h2.band(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f))
base = lambda d: h.allext(d, 'ws3r')
base_in = lambda d: h2.band(d, h.allext(d, 'ws3r'))
h2.run(43, 'Idea 40 (idea 27 inside the band) with ws60r\'s own 2 h low earlier on the x axis than the ws3r trough (peak mirrored).',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; ws60r 2 h low = min of ws60r over [T-2h, T], last row on ties',
       'idea 40 AND row(ws60r 2 h low) < row(ws3r trough) -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'yes_b2 AND precision > idea 40 (0.921 / 0.900) AND events predicted >= 14, on both tables',
       'idea43.py', pred, base, yes_fn=lambda r: h2.yes_b2(r) and all(r[k][0]['precision'] > {'1min': 0.921, '3min': 0.900}[k] and r[k][0]['events_predicted'] >= 14 for k in r),
       base2_fn=base_in, base2_name='base_inband')
