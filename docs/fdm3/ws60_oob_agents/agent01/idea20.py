"""idea 20: a ws10r extremum predicts when BOTH ws15r's and ws30r's last known extrema are the same kind."""
import h
pred = lambda d: h.confluence(d, 'ws10r', ['ws30r', 'ws15r'], need_beyond=False)
base = lambda d: h.allext(d, 'ws10r')
h.run(20, 'A ws10r extremum predicts the ws60r-to-oob when ws15r\'s and ws30r\'s last known extrema are both the same kind.', ['ws10r', 'ws15r', 'ws30r'],
      'xback on ws10r, ws15r, ws30r; last extremum = the last one KNOWN at or before the ws10r known row',
      'ws10r trough AND ws15r last a trough AND ws30r last a trough -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea20.py', pred, base, h.std_yes, show_days=True)
