"""idea 52: idea 51 (opposite of the last event) AND the idea 29 confluence: ws10r, ws15r, ws30r last extrema the same kind."""
import h, h2, h3
pred = lambda d: h3.opp_last(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r']))
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(52, 'A ws3r extremum opposite to the last ws60r-to-oob while ws10r, ws15r and ws30r last extrema are the same kind.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; last = last KNOWN at or before T',
       'idea 51 AND ws10r, ws15r, ws30r last extrema the same kind as the ws3r extremum; lasts until the next ws60r-to-oob',
       'default AND precision > idea 51 (0.903 / 0.908) + 0.03 AND events predicted >= 15, on both tables',
       'idea52.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] > {'1min': .933, '3min': .938}[k] and r[k][0]['events_predicted'] >= 15 for k in r), show_days=True)
h3.by_kind(r)
