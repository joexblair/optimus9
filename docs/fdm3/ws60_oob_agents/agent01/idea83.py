"""idea 83: idea 62 (positioning alone) AND ws30r's own last 30-min seam jump agrees with the call: ws30r at the first row
read after the hh:00 / hh:30 seam minus the row before, > 0 for a trough-call, < 0 for a peak-call. Tests the seam jump on
a slower agreeing line instead of ws60r."""
import h, h2, h3, h5
def pred(d):
    s = h5.last_step(d, 'ws30r', 30)
    return [(t, k) for t, k in h.allext(d, 'ws3r') if h5.pos(d, t, k) and ((k == 'over77' and s[t] > 0) or (k == 'under23' and s[t] < 0))]
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(83, 'Idea 62 (ws10r, ws15r, ws30r on the far side of ws60r at T) AND ws30r\'s own last 30-min seam jump up for a trough, down for a peak.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r; values at T; ws30r seam jump = ws30r at the first row read after the last hh:00 / hh:30 seam at or before T minus the row before',
       'ws3r trough AND min(ws10r, ws15r, ws30r)[T] > ws60r[T] AND last ws30r seam jump > 0 -> over77; peaks mirrored (jump < 0) -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.90 AND events predicted >= 15, on both tables (idea 62: 0.850 / 0.822)',
       'idea83.py', pred, base, yes_fn=lambda r: h2.yes_beat(r, {'1min': .8999, '3min': .8999}, 15), show_days=True)
h3.by_kind(r)
