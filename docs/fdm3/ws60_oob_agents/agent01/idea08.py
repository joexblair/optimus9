"""idea 8: the idea 6 pair with ws30r as the trigger: a ws30r extremum beyond ws60r predicts when ws15r's last known extremum is the same kind and beyond ws60r."""
import h
def pred(d):
    A, B = h.extrema(d, 'ws30r', 'xback'), h.extrema(d, 'ws15r', 'xback')
    out = []
    for e in A:
        if not h.beyond60(d, e):
            continue
        f = h.last_ext(B, e['known'])
        if f and f['kind'] == e['kind'] and h.beyond60(d, f):
            out.append((e['known'], h.pk(e)))
    return out
def base(d): return [(e['known'], h.pk(e)) for e in h.extrema(d, 'ws30r', 'xback')]
h.run(8, 'A ws30r extremum beyond ws60r predicts the ws60r-to-oob when ws15r\'s last known extremum is the same kind and also beyond ws60r (the pair of idea 6, triggered by ws30r).', ['ws30r', 'ws15r', 'ws60r'],
      'xback on ws30r and ws15r; ws15r last extremum = the last one KNOWN at or before the ws30r known row',
      'ws30r trough below ws60r[its row] AND ws15r last known extremum is a trough below ws60r[its row] -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea08.py', pred, base, h.std_yes, show_days=True)
