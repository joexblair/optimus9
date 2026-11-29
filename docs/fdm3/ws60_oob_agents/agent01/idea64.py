"""idea 64: idea 62 (positioning) with depth on the trigger: the ws3r trough under 23 (the ws3r peak over 77)."""
import h, h2, h3
def pred(d):
    w = d['ws60r']
    out = []
    for e in h.extrema(d, 'ws3r'):
        t = e['known']
        v = [d[L][t] for L in ('ws10r', 'ws15r', 'ws30r')]
        if e['kind'] == 'trough' and e['val'] < 23 and all(x > w[t] for x in v):
            out.append((t, 'over77'))
        elif e['kind'] == 'peak' and e['val'] > 77 and all(x < w[t] for x in v):
            out.append((t, 'under23'))
    return out
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(64, 'Idea 62 (ws10r, ws15r, ws30r on the far side of ws60r at T) with the ws3r trough under 23 (the ws3r peak over 77).',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r (val = the trough / peak value); ws10r, ws15r, ws30r, ws60r values at the known row T',
       'ws3r trough < 23 AND min(ws10r, ws15r, ws30r)[T] > ws60r[T] -> over77; ws3r peak > 77 AND max(...)[T] < ws60r[T] -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.92 AND median lead > idea 60 (322 / 310.5) AND events predicted >= 15, on both tables',
       'idea64.py', pred, base, yes_fn=lambda r: h2.yes_lead(r, 0.92, {'1min': 322, '3min': 310.5}, 15), show_days=True)
h3.by_kind(r)
