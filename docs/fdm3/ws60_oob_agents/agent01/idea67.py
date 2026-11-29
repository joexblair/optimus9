"""idea 67: idea 62 (positioning) AND ws30r's last post-jump direction (its own 30-min seam, HIS 1129 seam jump) agrees:
up for a trough, down for a peak."""
import h, h2, h3
def pred(d):
    w = d['ws60r']
    li = h3.last_intent(d, 'ws30r', 30)
    out = []
    for t, k in h.allext(d, 'ws3r'):
        v = [d[L][t] for L in ('ws10r', 'ws15r', 'ws30r')]
        if k == 'over77' and all(x > w[t] for x in v) and li[t] > 0:
            out.append((t, k))
        elif k == 'under23' and all(x < w[t] for x in v) and li[t] < 0:
            out.append((t, k))
    return out
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(67, 'Idea 62 (ws10r, ws15r, ws30r on the far side of ws60r at T) AND ws30r\'s last post-jump direction (seam jump) up for a trough, down for a peak.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r; values at T; ws30r post-jump direction = ws30r 9 min after its 30-min seam minus ws30r at the first row after the seam (hh:09 - hh:00, hh:39 - hh:30), the last one KNOWN at or before T; 0 = no call',
       'ws3r trough AND min(ws10r, ws15r, ws30r)[T] > ws60r[T] AND last ws30r post-jump direction > 0 -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.92 AND median lead > idea 60 (322 / 310.5) AND events predicted >= 15, on both tables',
       'idea67.py', pred, base, yes_fn=lambda r: h2.yes_lead(r, 0.92, {'1min': 322, '3min': 310.5}, 15), show_days=True)
h3.by_kind(r)
