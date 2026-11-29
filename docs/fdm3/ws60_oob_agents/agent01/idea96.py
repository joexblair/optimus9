"""idea 96: idea 95 without the fence part: a ws3r extremum with ws10r, ws15r, ws30r last extrema the same kind AND ws60r's
last seam jump agreeing, the called kind armed. How early the lines call with no extremum taken beyond the fence."""
import h, h2, h3, h5
def fj(d, e, T):
    s = h5.last_step(d, 'ws60r', 60)[T]
    return (e['kind'] == 'trough' and s > 0) or (e['kind'] == 'peak' and s < 0)
pred = lambda d: h5.arm_filter(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=fj))
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(96, 'Idea 95 without the fence part: a ws3r extremum with ws10r, ws15r, ws30r last extrema the same kind AND ws60r\'s last seam jump agreeing; the called kind armed.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; ws60r seam jump of the last hh:00 seam at or before T; arming from ws60r rows at or before T',
       'ws3r trough AND ws10r, ws15r, ws30r last troughs AND last ws60r seam jump > 0 AND over77 armed[T] -> over77; peaks mirrored (jump < 0) -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.97 AND events predicted >= 16 AND median lead >= 300, on both tables',
       'idea96.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.97 and r[k][0]['events_predicted'] >= 16 and r[k][0]['median_lead_min'] >= 300 for k in r), show_days=True)
h3.by_kind(r)
for k in ('1min', '3min'):
    h2.diag(k, pred)
