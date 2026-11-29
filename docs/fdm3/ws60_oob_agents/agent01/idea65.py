"""idea 65: idea 62 (positioning) AND ws60r's last post-jump direction (HIS 1129 seam jump) agrees: up for a trough
(-> over77), down for a peak (-> under23). Post-jump direction = ws60r at hh:09 minus ws60r at hh:00, KNOWN at hh:09."""
import h, h2, h3
def pred(d):
    w = d['ws60r']
    li = h3.last_intent(d, 'ws60r', 60)
    out = []
    for t, k in h.allext(d, 'ws3r'):
        v = [d[L][t] for L in ('ws10r', 'ws15r', 'ws30r')]
        if k == 'over77' and all(x > w[t] for x in v) and li[t] > 0:
            out.append((t, k))
        elif k == 'under23' and all(x < w[t] for x in v) and li[t] < 0:
            out.append((t, k))
    return out
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(65, 'Idea 62 (ws10r, ws15r, ws30r on the far side of ws60r at T) AND ws60r\'s last post-jump direction (seam jump) up for a trough, down for a peak.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r; values at T; ws60r post-jump direction = ws60r[hh:09] - ws60r[hh:00] of the last 60-min seam whose hh:09 row is at or before T (0 = no direction, no call)',
       'ws3r trough AND min(ws10r, ws15r, ws30r)[T] > ws60r[T] AND last ws60r post-jump direction > 0 -> over77; peaks mirrored (direction < 0) -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.92 AND median lead > idea 60 (322 / 310.5) AND events predicted >= 15, on both tables',
       'idea65.py', pred, base, yes_fn=lambda r: h2.yes_lead(r, 0.92, {'1min': 322, '3min': 310.5}, 15), show_days=True)
h3.by_kind(r)
