"""idea 33: idea 27 with ws15r dropped: ws3r extremum, ws30r,ws10r last the same kind, ws60r far half."""
import h, h2
AG = 'ws30r,ws10r'.split(',')
pred = lambda d: h2.far_half(d, h2.conf(d, 'ws3r', AG))
base = lambda d: h.allext(d, 'ws3r')
h2.run(33, 'A ws3r extremum while ' + ' and '.join(AG) + ' last are the same kind, ws60r on the far half of 50 (idea 27 with ws15r dropped).',
       ['ws3r'] + AG + ['ws60r'],
       'xback on ws3r and ' + ', '.join(AG) + '; last = last KNOWN at or before T',
       'ws3r trough AND ' + ', '.join(AG) + ' last troughs AND ws60r[T] < 50 -> over77; peaks mirrored (ws60r[T] > 50) -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.90 AND events predicted >= 14, on both tables',
       'idea33.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.90 and r[k][0]['events_predicted'] >= 14 for k in r), show_days=False)
