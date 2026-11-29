"""idea 21: idea 20, fired only while ws60r at the known row is still on the far half of 50 from the event (< 50 for a trough -> over77, > 50 for a peak -> under23)."""
import h
def pred(d):
    w = d['ws60r']
    return [(t, k) for t, k in h.confluence(d, 'ws10r', ['ws30r', 'ws15r'], need_beyond=False) if (k == 'over77' and w[t] < 50) or (k == 'under23' and w[t] > 50)]
base = lambda d: h.allext(d, 'ws10r')
h.run(21, 'Idea 20 (ws10r extremum, ws15r and ws30r last the same kind), fired only while ws60r is still on the far half of 50 from the event.', ['ws10r', 'ws15r', 'ws30r', 'ws60r'],
      'xback on ws10r, ws15r, ws30r (idea 20)',
      'idea 20 AND ws60r[T] < 50 for a trough -> over77; idea 20 AND ws60r[T] > 50 for a peak -> under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea21.py', pred, base, h.std_yes, show_days=True)
