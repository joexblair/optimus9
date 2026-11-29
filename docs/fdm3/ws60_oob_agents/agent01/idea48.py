"""idea 48: in-band, ws10r as the trigger: ws10r trough while ws15r and ws30r last are troughs, ws60r's 2 h low earlier than the ws10r trough row."""
import h, h2
f = lambda d, e, T: h2.w60_ext_row(d, T, e['kind']) < e['at']
pred = lambda d: h2.band(d, h2.conf(d, 'ws10r', ['ws30r', 'ws15r'], filt=f))
base = lambda d: h.allext(d, 'ws10r')
base_in = lambda d: h2.band(d, h.allext(d, 'ws10r'))
h2.run(48, 'In-band ws10r trough while ws15r and ws30r last are troughs and ws60r\'s 2 h low is earlier than the ws10r trough (peak mirrored).',
       ['ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws10r, ws15r, ws30r; ws60r 2 h low = min of ws60r over [T-2h, T], last row on ties',
       'ws10r trough AND ws15r, ws30r last troughs AND 23 <= ws60r[T] < 50 AND row(ws60r 2 h low) < row(ws10r trough) -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'yes_b2 (vs in-band ws10r extrema) AND precision >= 0.90 AND events predicted >= 14, on both tables',
       'idea48.py', pred, base, yes_fn=lambda r: h2.yes_b2(r) and all(r[k][0]['precision'] >= 0.90 and r[k][0]['events_predicted'] >= 14 for k in r),
       base2_fn=base_in, base2_name='base_inband')
