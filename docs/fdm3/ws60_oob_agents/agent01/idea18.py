"""idea 18: a ws10r extremum predicts when ws30r's last known extremum is the same kind (ws30r on that side of 50)."""
import h
pred = lambda d: h.confluence(d, 'ws10r', ['ws30r'], need_beyond=False)
base = lambda d: h.allext(d, 'ws10r')
h.run(18, 'A ws10r extremum predicts the ws60r-to-oob when ws30r\'s last known extremum is the same kind.', ['ws10r', 'ws30r'],
      'xback on ws10r and ws30r; ws30r last extremum = the last one KNOWN at or before the ws10r known row',
      'ws10r trough AND ws30r last known extremum a trough -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea18.py', pred, base, h.std_yes, show_days=True)
