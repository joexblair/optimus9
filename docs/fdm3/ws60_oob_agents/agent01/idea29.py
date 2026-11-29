"""idea 29: idea 27 with no ws60r condition: ws3r extremum, ws10r + ws15r + ws30r last the same kind, at any ws60r level."""
import h, h2
pred = lambda d: h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'])
base = lambda d: h.allext(d, 'ws3r')
h2.run(29, 'A ws3r extremum while ws10r, ws15r and ws30r last are all the same kind, at any ws60r level.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r'],
       'xback on ws3r, ws10r, ws15r, ws30r; last = last KNOWN at or before T',
       'ws3r trough AND ws10r, ws15r, ws30r last troughs -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'on both tables: precision >= base + 0.10, held >= 5 of 7 days, >= 10 predictions (default)',
       'idea29.py', pred, base, show_days=True)
