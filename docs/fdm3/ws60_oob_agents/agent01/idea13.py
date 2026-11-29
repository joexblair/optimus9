"""idea 13: the agreement alone - a ws15r extremum predicts when ws30r's last known extremum is the same kind, with no beyond-ws60r condition."""
import h
pred = lambda d: h.confluence(d, 'ws15r', ['ws30r'], need_beyond=False)
base = lambda d: h.allext(d, 'ws15r')
h.run(13, 'A ws15r extremum predicts the ws60r-to-oob when ws30r\'s last known extremum is the same kind (no ws60r condition).', ['ws15r', 'ws30r'],
      'xback on ws15r and ws30r; ws30r last extremum = the last one KNOWN at or before the ws15r known row',
      'ws15r trough AND ws30r last known extremum a trough -> over77; ws15r peak AND ws30r last a peak -> under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea13.py', pred, base, h.std_yes, show_days=True)
