"""idea 47: idea 43 with the ws3r trough known earlier (turn rule k = 10); ws10r, ws15r, ws30r on xback."""
import h, h2
f = lambda d, e, T: h2.w60_ext_row(d, T, e['kind']) < e['at']
pred = lambda d: h2.band(d, h2.conf_mix(d, 'ws3r', [('ws30r', 'xback'), ('ws15r', 'xback'), ('ws10r', 'xback')], trig_rule='turn', filt=f))
base = lambda d: h.allext(d, 'ws3r', 'turn', 10.0)
base_in = lambda d: h2.band(d, h.allext(d, 'ws3r', 'turn', 10.0))
h2.run(47, 'Idea 43 with the ws3r trough known once ws3r is 10 points back off it (turn rule); ws10r, ws15r, ws30r on xback.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'ws3r: turn k=10 (trough KNOWN at the first row ws3r >= its min + 10 while below 50, or the cross back over 50 if sooner); ws10r, ws15r, ws30r: xback; ws60r 2 h low over [T-2h, T]',
       'ws3r (turn) trough AND ws10r, ws15r, ws30r last troughs AND 23 <= ws60r[T] < 50 AND row(ws60r 2 h low) < row(ws3r trough) -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'yes_b2 AND precision >= 0.90 AND median lead > idea 43 (237 / 237) AND events predicted >= 14, on both tables',
       'idea47.py', pred, base, yes_fn=lambda r: h2.yes_b2(r) and all(r[k][0]['precision'] >= 0.90 and r[k][0]['median_lead_min'] > 237 and r[k][0]['events_predicted'] >= 14 for k in r),
       base2_fn=base_in, base2_name='base_inband')
