"""idea 9: three lines: ws15r trigger beyond ws60r, and ws30r's and ws10r's last known extrema the same kind and beyond ws60r."""
import h
pred = lambda d: h.confluence(d, 'ws15r', ['ws30r', 'ws10r'])
base = lambda d: h.allext(d, 'ws15r')
h.run(9, 'ws15r, ws30r and ws10r all have their last extremum of the same kind beyond ws60r (trigger: the ws15r extremum).', ['ws15r', 'ws30r', 'ws10r', 'ws60r'],
      'xback on all three; ws30r / ws10r last extremum = the last one KNOWN at or before the ws15r known row',
      'ws15r trough below ws60r[its row] AND ws30r and ws10r last known extremum a trough below ws60r[its row] -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea09.py', pred, base, h.std_yes, show_days=True)
