"""idea 7: idea 6 with the 'turn' extremum rule (k = 10): the extremum is known once the line has come back 10 points off it."""
import h
R, K = 'turn', 10.0
def pred(d):
    A, B = h.extrema(d, 'ws15r', R, K), h.extrema(d, 'ws30r', R, K)
    out = []
    for e in A:
        if not h.beyond60(d, e):
            continue
        f = h.last_ext(B, e['known'])
        if f and f['kind'] == e['kind'] and h.beyond60(d, f):
            out.append((e['known'], h.pk(e)))
    return out
def base(d): return [(e['known'], h.pk(e)) for e in h.extrema(d, 'ws15r', R, K)]
h.run(7, 'Idea 6 with the extremum known earlier: once the line is 10 points back off it (turn rule), ws15r and ws30r both beyond ws60r.', ['ws15r', 'ws30r', 'ws60r'],
      'turn k=10: after a cross under 50 the trough is the min of the 2 h lookback (rows after the last peak), KNOWN at the first row the line is >= that min + 10, or at the cross back over 50 if sooner; one per stretch; peak mirrored',
      'ws15r trough below ws60r[its row] AND ws30r last known extremum is a trough below ws60r[its row] -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea07.py', pred, base, h.std_yes, show_days=True)
