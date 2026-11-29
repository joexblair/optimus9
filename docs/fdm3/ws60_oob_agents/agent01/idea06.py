"""idea 6: a ws15r extremum beyond ws60r (idea 5) predicts only when ws30r's last known extremum is of the same kind and also beyond ws60r on its own row."""
import h
def pred(d):
    A, B = h.extrema(d, 'ws15r', 'xback'), h.extrema(d, 'ws30r', 'xback')
    out = []
    for e in A:
        if not h.beyond60(d, e):
            continue
        f = h.last_ext(B, e['known'])
        if f and f['kind'] == e['kind'] and h.beyond60(d, f):
            out.append((e['known'], h.pk(e)))
    return out
def base(d): return [(e['known'], h.pk(e)) for e in h.extrema(d, 'ws15r', 'xback')]
h.run(6, 'A ws15r extremum beyond ws60r predicts the ws60r-to-oob only when ws30r\'s last known extremum is the same kind and also beyond ws60r.', ['ws15r', 'ws30r', 'ws60r'],
      'xback on ws15r and ws30r; ws30r last extremum = the last one KNOWN at or before the ws15r known row',
      'ws15r trough below ws60r[its row] AND ws30r last known extremum is a trough below ws60r[its row] -> over77; peaks mirrored (above) -> under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea06.py', pred, base, h.std_yes, show_days=True)
