"""idea 50: in-band ws3r trough with ws15r + ws30r last troughs (no ws10r) and the idea 42 positioning."""
import h, h2
f = lambda d, e, T: h2.w60_ext_row(d, T, e['kind']) < e['at']
pred = lambda d: h2.band(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r'], filt=f))
base = lambda d: h.allext(d, 'ws3r')
base_in = lambda d: h2.band(d, h.allext(d, 'ws3r'))
h2.run(50, 'Idea 43 without ws10r: in-band ws3r trough, ws15r and ws30r last troughs, ws60r 2 h low earlier than the ws3r trough (peak mirrored).',
       ['ws3r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws15r, ws30r; ws60r 2 h low = min of ws60r over [T-2h, T], last row on ties',
       'ws3r trough AND ws15r, ws30r last troughs AND 23 <= ws60r[T] < 50 AND row(ws60r 2 h low) < row(ws3r trough) -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'yes_b2 AND precision >= 0.90 AND events predicted >= 15, on both tables',
       'idea50.py', pred, base, yes_fn=lambda r: h2.yes_b2(r) and all(r[k][0]['precision'] >= 0.90 and r[k][0]['events_predicted'] >= 15 for k in r),
       base2_fn=base_in, base2_name='base_inband')
