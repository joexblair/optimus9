"""idea 86: idea 85 without the arming: fence part OR (idea 60 AND ws60r's last 60-min seam jump agrees). Nothing read
from ws60r's cross history."""
import h, h2, h3, h5
def f(d, e, T):
    s = h5.last_step(d, 'ws60r', 60)[T]
    return (e['kind'] == 'trough' and s > 0) or (e['kind'] == 'peak' and s < 0)
pred = lambda d: h5.fence(d) + h5.p60(d, filt=f)
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(86, 'Idea 85 without the arming: beyond the fence any ws3r extremum, otherwise idea 60 AND ws60r\'s last 60-min seam jump agrees; nothing read from ws60r\'s cross history.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; values at T; ws60r seam jump of the last hh:00 seam at or before T',
       '(ws3r trough AND ws60r[T] < 23) OR (idea 60 trough AND last ws60r seam jump > 0) -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.99 AND events predicted >= 16 AND median lead >= 480, on both tables',
       'idea86.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.99 and r[k][0]['events_predicted'] >= 16 and r[k][0]['median_lead_min'] >= 480 for k in r), show_days=True)
h3.by_kind(r)
for k in ('1min', '3min'):
    h2.diag(k, pred)
