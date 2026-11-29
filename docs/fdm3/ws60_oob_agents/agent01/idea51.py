"""idea 51: the opposite-of-the-last-event read: any ws3r extremum whose kind is the opposite of the last 50-crossed
ws60r-to-oob (a ws3r trough after an under23 -> over77, a ws3r peak after an over77 -> under23)."""
import h, h2, h3
pred = lambda d: h3.opp_last(d, h.allext(d, 'ws3r'))
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(51, 'Any ws3r extremum whose kind is the opposite of the last 50-crossed ws60r-to-oob (trough after an under23, peak after an over77).',
       ['ws3r', 'ws60r'],
       'xback on ws3r (trough = min of the 2 h lookback after the last peak, KNOWN at the cross back over 50; peak mirrored)',
       'ws3r trough AND the last ws60r-to-oob at or before T is an under23 -> over77; ws3r peak AND the last is an over77 -> under23; no last event -> no prediction; lasts until the next ws60r-to-oob',
       'default (precision >= base + 0.10, held >= 5 of 7, >= 10 predictions) AND events predicted >= 15, on both tables',
       'idea51.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['events_predicted'] >= 15 for k in r), show_days=True)
h3.by_kind(r)
