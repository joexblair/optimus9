"""idea 62: positioning alone: a ws3r trough while ws10r, ws15r and ws30r are all above ws60r at the known row (peak:
all below), no last-extremum agreement, no fence, no last event."""
import h, h2, h3
def pred(d):
    w = d['ws60r']
    out = []
    for t, k in h.allext(d, 'ws3r'):
        v = [d[L][t] for L in ('ws10r', 'ws15r', 'ws30r')]
        if (k == 'over77' and all(x > w[t] for x in v)) or (k == 'under23' and all(x < w[t] for x in v)):
            out.append((t, k))
    return out
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(62, 'A ws3r trough while ws10r, ws15r and ws30r are all above ws60r at the known row (peak: all below); no extremum agreement, no fence, no last event.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r; ws10r, ws15r, ws30r, ws60r values at the known row T',
       'ws3r trough AND min(ws10r, ws15r, ws30r)[T] > ws60r[T] -> over77; ws3r peak AND max(ws10r, ws15r, ws30r)[T] < ws60r[T] -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.90 AND median lead > idea 60 (322 / 310.5) AND events predicted >= 15, on both tables',
       'idea62.py', pred, base, yes_fn=lambda r: h2.yes_lead(r, 0.90, {'1min': 322, '3min': 310.5}, 15), show_days=True)
h3.by_kind(r)
