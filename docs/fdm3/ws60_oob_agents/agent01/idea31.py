"""idea 31: idea 27 with only ws30r's extremum known earlier (turn k = 10); ws3r, ws10r, ws15r on xback."""
import h, h2
pred = lambda d: h2.far_half(d, h2.conf_mix(d, 'ws3r', [('ws30r', 'turn'), ('ws15r', 'xback'), ('ws10r', 'xback')]))
base = lambda d: h.allext(d, 'ws3r')
h2.run(31, 'Idea 27 with only the ws30r trough / peak known once ws30r is 10 points back off it (turn rule); ws3r, ws10r, ws15r on xback.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'ws30r: turn k=10; ws3r, ws10r, ws15r: xback; last = last KNOWN at or before T',
       'ws3r trough AND ws10r, ws15r (xback) and ws30r (turn) last troughs AND ws60r[T] < 50 -> over77; peaks mirrored (ws60r[T] > 50) -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.90 AND median lead > idea 27 (295 / 297) AND events predicted >= 14, on both tables',
       'idea31.py', pred, base, yes_fn=lambda r: h2.yes_lead(r, 0.90, {'1min': 295, '3min': 297}, 14), show_days=True)
