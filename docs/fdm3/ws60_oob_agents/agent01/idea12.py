"""idea 12: the idea 6 pair (ws15r trigger, ws30r last extremum, both beyond ws60r) with the lb2h extremum rule."""
import h
pred = lambda d: h.confluence(d, 'ws15r', ['ws30r'], rule='lb2h')
base = lambda d: h.allext(d, 'ws15r', 'lb2h')
h.run(12, 'The idea 6 pair with the extremum read from the whole 2 h lookback (lb2h): ws15r and ws30r last extremum of the same kind, both beyond ws60r.', ['ws15r', 'ws30r', 'ws60r'],
      'lb2h: after a cross under 50, at the row T the line crosses back over 50 the trough is the min of the whole 2 h lookback [T-2h, T]; it is new only on a new row (a jagged re-cross with the same 2 h min makes none); KNOWN at T; peak mirrored',
      'ws15r trough below ws60r[its row] AND ws30r last known extremum a trough below ws60r[its row] -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea12.py', pred, base, h.std_yes, show_days=True)
