"""idea 30: idea 27 with the agreeing lines' extrema known earlier (turn rule k = 10 on ws10r, ws15r, ws30r); ws3r on xback."""
import h, h2
pred = lambda d: h2.far_half(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], rule='xback', orule='turn', k=10.0))
base = lambda d: h.allext(d, 'ws3r')
h2.run(30, 'Idea 27 with the ws10r, ws15r and ws30r troughs / peaks known once the line is 10 points back off them (turn rule), the ws3r trigger on xback.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'ws3r: xback. ws10r, ws15r, ws30r: turn k=10 (after a cross under 50 the trough is the 2 h lookback min after the last peak, KNOWN at the first row the line is >= min + 10, or at the cross back over 50 if sooner; peak mirrored)',
       'ws3r trough AND ws10r, ws15r, ws30r last (turn) troughs AND ws60r[T] < 50 -> over77; peaks mirrored (ws60r[T] > 50) -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.90 AND median lead > idea 27 (295 1min / 297 3min) AND events predicted >= 14, on both tables',
       'idea30.py', pred, base, yes_fn=lambda r: h2.yes_lead(r, 0.90, {'1min': 295, '3min': 297}, 14), show_days=True)
