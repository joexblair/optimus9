"""idea 58: idea 52 (opposite of the last event + ws10r, ws15r, ws30r confluence) with the agreeing lines on lb2h."""
import h, h2, h3
pred = lambda d: h3.opp_last(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], orule='lb2h'))
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(58, 'Idea 52 with ws10r, ws15r and ws30r extrema read on lb2h (min / max of the whole 2 h lookback; a re-cross on the same row makes no new extremum).',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'ws3r xback; ws10r, ws15r, ws30r lb2h; last = last KNOWN at or before T',
       'ws3r trough AND last event under23 AND ws10r, ws15r, ws30r last (lb2h) troughs -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.97 AND median lead > idea 52 (295 / 297) AND events predicted >= 15, on both tables',
       'idea58.py', pred, base, yes_fn=lambda r: h2.yes_lead(r, 0.97, {'1min': 295, '3min': 297}, 15))
h3.by_kind(r)
