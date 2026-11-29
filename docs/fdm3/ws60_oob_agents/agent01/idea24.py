"""idea 24: idea 21 with the ws10r trigger known earlier (turn rule, k = 10); ws15r and ws30r keep xback."""
import h
def pred(d):
    w = d['ws60r']
    A = h.extrema(d, 'ws10r', 'turn', 10.0)
    O = [h.extrema(d, L, 'xback') for L in ('ws30r', 'ws15r')]
    out = []
    for e in A:
        T = e['known']
        if all((f := h.last_ext(B, T)) and f['kind'] == e['kind'] for B in O):
            k = h.pk(e)
            if (k == 'over77' and w[T] < 50) or (k == 'under23' and w[T] > 50):
                out.append((T, k))
    return out
base = lambda d: h.allext(d, 'ws10r', 'turn', 10.0)
h.run(24, 'Idea 21 with the ws10r extremum known earlier: once ws10r is 10 points back off it (turn rule); ws15r and ws30r last the same kind (xback); ws60r on the far half of 50.', ['ws10r', 'ws15r', 'ws30r', 'ws60r'],
      'ws10r: turn k=10 (idea 7); ws15r, ws30r: xback; last extremum = the last one KNOWN at or before the ws10r known row',
      'ws10r trough AND ws15r, ws30r last troughs AND ws60r[T] < 50 -> over77; peaks mirrored with ws60r[T] > 50 -> under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea24.py', pred, base, h.std_yes, show_days=True)
