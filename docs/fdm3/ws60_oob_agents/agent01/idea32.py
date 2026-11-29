"""idea 32: the ws30r extremum as the trigger: ws30r trough (known at its cross back over 50) while ws10r and ws15r last are the same kind, ws60r far half."""
import h, h2
pred = lambda d: h2.far_half(d, h2.conf(d, 'ws30r', ['ws15r', 'ws10r']))
base = lambda d: h.allext(d, 'ws30r')
h2.run(32, 'A ws30r extremum while ws10r and ws15r last are the same kind, ws60r on the far half of 50.',
       ['ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws10r, ws15r, ws30r; last = last KNOWN at or before T',
       'ws30r trough AND ws10r, ws15r last troughs AND ws60r[T] < 50 -> over77; peaks mirrored (ws60r[T] > 50) -> under23; lasts until the next ws60r-to-oob',
       'default (precision >= base + 0.10, held >= 5 of 7, >= 10 predictions, both tables) AND precision >= 0.90 AND events predicted >= 12 on both tables',
       'idea32.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.90 and r[k][0]['events_predicted'] >= 12 for k in r), show_days=True)
