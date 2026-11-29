"""idea 35: idea 27 with ws5r as the trigger: ws5r extremum, ws10r + ws15r + ws30r last the same kind, ws60r far half."""
import h, h2
pred = lambda d: h2.far_half(d, h2.conf(d, 'ws5r', ['ws30r', 'ws15r', 'ws10r']))
base = lambda d: h.allext(d, 'ws5r')
h2.run(35, 'A ws5r extremum while ws10r, ws15r and ws30r last are all the same kind, ws60r on the far half of 50.',
       ['ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws5r, ws10r, ws15r, ws30r; last = last KNOWN at or before T',
       'ws5r trough AND ws10r, ws15r, ws30r last troughs AND ws60r[T] < 50 -> over77; peaks mirrored (ws60r[T] > 50) -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.90 AND events predicted >= 14, on both tables',
       'idea35.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.90 and r[k][0]['events_predicted'] >= 14 for k in r), show_days=True)
