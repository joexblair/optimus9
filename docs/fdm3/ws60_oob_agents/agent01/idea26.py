"""idea 26: rerun-25 (ws3r extremum, ws15r + ws30r last the same kind, ws60r far half) and ws60r moving toward the event
side between the extremum row and the known row."""
import h, h2
def f(d, e, T):
    w = d['ws60r']
    return w[T] > w[e['at']] if e['kind'] == 'trough' else w[T] < w[e['at']]
pred = lambda d: h2.far_half(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r'], filt=f))
base = lambda d: h.allext(d, 'ws3r')
h2.run(26, 'A ws3r extremum while ws15r and ws30r last are the same kind, ws60r on the far half of 50, and ws60r has moved toward the event side since the extremum row.',
       ['ws3r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws15r, ws30r (trough = min of the 2 h lookback after the last peak, KNOWN at the cross back over 50; peak mirrored); last = last KNOWN at or before T',
       'ws3r trough AND ws15r, ws30r last troughs AND ws60r[T] < 50 AND ws60r[T] > ws60r[trough row] -> over77; peaks mirrored (ws60r[T] > 50, ws60r[T] < ws60r[peak row]) -> under23; lasts until the next ws60r-to-oob',
       'on both tables: precision >= base + 0.10, held >= 5 of 7 days, >= 10 predictions, AND precision > rerun 25 (0.859 1min / 0.862 3min) AND events predicted >= 14 of 17',
       'idea26.py', pred, base, yes_fn=lambda r: h2.yes_beat(r, {'1min': 0.859, '3min': 0.862}, 14), show_days=True)
