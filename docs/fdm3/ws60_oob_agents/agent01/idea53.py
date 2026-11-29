"""idea 53: idea 51 AND only ws30r's last extremum the same kind."""
import h, h2, h3
pred = lambda d: h3.opp_last(d, h2.conf(d, 'ws3r', ['ws30r']))
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(53, 'A ws3r extremum opposite to the last ws60r-to-oob while ws30r last extremum is the same kind.',
       ['ws3r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws30r; last = last KNOWN at or before T',
       'idea 51 AND ws30r last extremum the same kind as the ws3r extremum; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.97 AND median lead > idea 52 (295 / 297) AND events predicted >= 15, on both tables',
       'idea53.py', pred, base, yes_fn=lambda r: h2.yes_lead(r, 0.97, {'1min': 295, '3min': 297}, 15), show_days=True)
h3.by_kind(r)
