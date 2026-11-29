"""idea 57: idea 54 with ws5r as the trigger line."""
import h, h2, h3, h4
pred = lambda d: h4.two_part(d, 'ws5r', ['ws30r', 'ws15r', 'ws10r'])
base = lambda d: h.allext(d, 'ws5r')
r = h2.run(57, 'Idea 54 with ws5r as the trigger: beyond the fence any ws5r extremum; otherwise a ws5r extremum opposite to the last ws60r-to-oob with ws10r, ws15r, ws30r last the same kind.',
       ['ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws5r, ws10r, ws15r, ws30r; last = last KNOWN at or before T',
       '(ws5r trough AND ws60r[T] < 23) OR (ws5r trough AND last event under23 AND ws10r, ws15r, ws30r last troughs) -> over77; peaks mirrored -> under23',
       'default AND precision >= 0.99 AND events predicted >= 15 AND median lead >= 500, on both tables',
       'idea57.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.99 and r[k][0]['events_predicted'] >= 15 and r[k][0]['median_lead_min'] >= 500 for k in r))
h3.by_kind(r)
