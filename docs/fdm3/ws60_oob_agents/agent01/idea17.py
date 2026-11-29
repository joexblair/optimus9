"""idea 17: a ws30r extremum predicts when ws15r's last known extremum is the same kind (agreement, no ws60r condition) - idea 13 triggered by ws30r."""
import h
pred = lambda d: h.confluence(d, 'ws30r', ['ws15r'], need_beyond=False)
base = lambda d: h.allext(d, 'ws30r')
h.run(17, 'A ws30r extremum predicts the ws60r-to-oob when ws15r\'s last known extremum is the same kind (no ws60r condition).', ['ws30r', 'ws15r'],
      'xback on ws30r and ws15r; ws15r last extremum = the last one KNOWN at or before the ws30r known row',
      'ws30r trough AND ws15r last known extremum a trough -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea17.py', pred, base, h.std_yes, show_days=True)
