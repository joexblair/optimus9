"""idea 59: positioning at T, no fence and no event history: idea 29 (ws3r trough, ws10r/15r/30r last troughs) AND ws30r
above ws60r at the known row (peak mirrored: ws30r below ws60r)."""
import h, h2, h3
f = lambda d, e, T: (d['ws30r'][T] > d['ws60r'][T]) if e['kind'] == 'trough' else (d['ws30r'][T] < d['ws60r'][T])
pred = lambda d: h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f)
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(59, 'Idea 29 (ws3r extremum, ws10r, ws15r, ws30r last the same kind) with ws30r above ws60r at the known row for a trough (below for a peak); no fence and no last event.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; last = last KNOWN at or before T',
       'ws3r trough AND ws10r, ws15r, ws30r last troughs AND ws30r[T] > ws60r[T] -> over77; peaks mirrored (ws30r[T] < ws60r[T]) -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= idea 29 + 0.10 (0.755 / 0.722) AND events predicted >= 15, on both tables',
       'idea59.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= {'1min': .755, '3min': .722}[k] and r[k][0]['events_predicted'] >= 15 for k in r), show_days=True)
h3.by_kind(r)
