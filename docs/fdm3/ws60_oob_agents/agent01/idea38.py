"""idea 38: ws3r trough under 23 (peak over 77) while ws15r and ws30r last are the same kind, ws60r far half (rerun 25 + the idea 36 depth)."""
import h, h2
f = lambda d, e, T: e['val'] < 23 if e['kind'] == 'trough' else e['val'] > 77
pred = lambda d: h2.far_half(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r'], filt=f))
base = lambda d: h.allext(d, 'ws3r')
h2.run(38, 'A ws3r trough under 23 (peak over 77) while ws15r and ws30r last are the same kind, ws60r on the far half of 50.',
       ['ws3r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws15r, ws30r; last = last KNOWN at or before T; depth = the ws3r extremum value',
       'ws3r trough < 23 AND ws15r, ws30r last troughs AND ws60r[T] < 50 -> over77; peaks mirrored (ws3r peak > 77, ws60r[T] > 50) -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.90 AND median lead > idea 27 (295 / 297) AND events predicted >= 14, on both tables',
       'idea38.py', pred, base, yes_fn=lambda r: h2.yes_lead(r, 0.90, {'1min': 295, '3min': 297}, 14), show_days=True)
