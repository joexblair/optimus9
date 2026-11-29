"""idea 28: all five lines: ws3r extremum, ws5r + ws10r + ws15r + ws30r last the same kind, ws60r far half."""
import h, h2
pred = lambda d: h2.far_half(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r', 'ws5r']))
base = lambda d: h.allext(d, 'ws3r')
h2.run(28, 'A ws3r extremum while ws5r, ws10r, ws15r and ws30r last are all the same kind, ws60r on the far half of 50.',
       ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on all five lines; last = last KNOWN at or before T',
       'ws3r trough AND ws5r, ws10r, ws15r, ws30r last troughs AND ws60r[T] < 50 -> over77; peaks mirrored (ws60r[T] > 50) -> under23; lasts until the next ws60r-to-oob',
       'on both tables: precision >= base + 0.10, held >= 5 of 7, >= 10 predictions, AND precision > idea 27 (0.944 / 0.930) AND events predicted >= 14 of 17',
       'idea28.py', pred, base, yes_fn=lambda r: h2.yes_beat(r, {'1min': 0.944, '3min': 0.930}, 14), show_days=True)
