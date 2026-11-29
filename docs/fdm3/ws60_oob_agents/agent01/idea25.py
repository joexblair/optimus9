"""idea 25: idea 21 with ws3r as the trigger: a ws3r extremum while ws15r and ws30r last are the same kind, ws60r on the far half of 50."""
import h
def pred(d):
    w = d['ws60r']
    return [(t, k) for t, k in h.confluence(d, 'ws3r', ['ws30r', 'ws15r'], need_beyond=False) if (k == 'over77' and w[t] < 50) or (k == 'under23' and w[t] > 50)]
base = lambda d: h.allext(d, 'ws3r')
h.run(25, 'Idea 21 with ws3r as the trigger: a ws3r extremum while ws15r and ws30r last are the same kind, ws60r on the far half of 50.', ['ws3r', 'ws15r', 'ws30r', 'ws60r'],
      'xback on ws3r, ws15r, ws30r; last extremum = the last one KNOWN at or before the ws3r known row',
      'ws3r trough AND ws15r, ws30r last troughs AND ws60r[T] < 50 -> over77; peaks mirrored with ws60r[T] > 50 -> under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea25.py', pred, base, h.std_yes, show_days=True)
