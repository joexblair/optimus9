"""idea 19: a ws5r extremum predicts when ws30r's last known extremum is the same kind (ws30r on that side of 50)."""
import h
pred = lambda d: h.confluence(d, 'ws5r', ['ws30r'], need_beyond=False)
base = lambda d: h.allext(d, 'ws5r')
h.run(19, 'A ws5r extremum predicts the ws60r-to-oob when ws30r\'s last known extremum is the same kind.', ['ws5r', 'ws30r'],
      'xback on ws5r and ws30r; ws30r last extremum = the last one KNOWN at or before the ws5r known row',
      'ws5r trough AND ws30r last known extremum a trough -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea19.py', pred, base, h.std_yes, show_days=True)
