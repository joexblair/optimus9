"""idea 46: idea 27's confluence with the idea 42 positioning in place of any ws60r level condition."""
import h, h2
f = lambda d, e, T: h2.w60_ext_row(d, T, e['kind']) < e['at']
pred = lambda d: h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f)
base = lambda d: h.allext(d, 'ws3r')
h2.run(46, 'A ws3r trough while ws10r, ws15r, ws30r last are troughs and ws60r\'s own 2 h low is earlier on the x axis than the ws3r trough, at any ws60r level (peak mirrored).',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; ws60r 2 h low = min of ws60r over [T-2h, T], last row on ties',
       'ws3r trough AND ws10r, ws15r, ws30r last troughs AND row(ws60r 2 h low) < row(ws3r trough) -> over77; peaks mirrored (2 h high) -> under23; no ws60r level condition; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.90 AND events predicted >= 15, on both tables',
       'idea46.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.90 and r[k][0]['events_predicted'] >= 15 for k in r), show_days=True)
