"""idea 39: the oob read: a ws3r trough while ws60r is under 23 (a ws3r peak while ws60r is over 77)."""
import h, h2
w = lambda d: d['ws60r']
pred = lambda d: [(t, k) for t, k in h.allext(d, 'ws3r') if (k == 'over77' and d['ws60r'][t] < 23) or (k == 'under23' and d['ws60r'][t] > 77)]
base = lambda d: h.allext(d, 'ws3r')
h2.run(39, 'A ws3r trough while ws60r is under 23 at the known row (a ws3r peak while ws60r is over 77).',
       ['ws3r', 'ws60r'],
       'xback on ws3r (trough = min of the 2 h lookback after the last peak, KNOWN at the cross back over 50; peak mirrored)',
       'ws3r trough AND ws60r[T] < 23 -> over77; ws3r peak AND ws60r[T] > 77 -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.95 AND events predicted >= 14, on both tables',
       'idea39.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.95 and r[k][0]['events_predicted'] >= 14 for k in r), show_days=True)
