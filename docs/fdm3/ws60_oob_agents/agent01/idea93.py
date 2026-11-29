"""idea 93: a control for the seam jump. Idea 85 with the seam jump replaced by ws60r's change over the last row
(ws60r[T] - ws60r[T-1], any row, seam or not): > 0 for a trough-call, < 0 for a peak-call. If it scores as idea 85 does,
the seam is not what carries the read."""
import h, h2, h3, h5
def fj(d, e, T):
    s = d['ws60r'][T] - d['ws60r'][T - 1]
    return (e['kind'] == 'trough' and s > 0) or (e['kind'] == 'peak' and s < 0)
pred = lambda d: h5.arm_filter(d, h5.fence(d) + h5.p60(d, filt=fj))
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(93, 'Control for the seam jump: idea 85 with ws60r\'s change over the last row (ws60r[T] - ws60r[T-1], seam or not) in place of the last 60-min seam jump.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; values at T and T-1; arming from ws60r rows at or before T',
       '((ws3r trough AND ws60r[T] < 23) OR (idea 60 trough AND ws60r[T] > ws60r[T-1])) AND over77 armed[T] -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.99 AND events predicted >= 16 AND median lead >= 480, on both tables (the idea 85 bar)',
       'idea93.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.99 and r[k][0]['events_predicted'] >= 16 and r[k][0]['median_lead_min'] >= 480 for k in r), show_days=True)
h3.by_kind(r)
for k in ('1min', '3min'):
    h2.diag(k, pred)
