"""idea 95: idea 85 without the positioning: fence part OR (ws3r extremum AND ws10r, ws15r, ws30r last extrema the same
kind AND ws60r seam jump agreeing), the called kind armed. Tests whether the seam jump replaces the ws60r positioning."""
import h, h2, h3, h5
def fj(d, e, T):
    s = h5.last_step(d, 'ws60r', 60)[T]
    return (e['kind'] == 'trough' and s > 0) or (e['kind'] == 'peak' and s < 0)
pred = lambda d: h5.arm_filter(d, h5.fence(d) + h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=fj))
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(95, 'Idea 85 without positioning: beyond the fence any ws3r extremum, otherwise a ws3r extremum with ws10r, ws15r, ws30r last extrema the same kind AND ws60r\'s last seam jump agreeing; the called kind armed.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; ws60r seam jump of the last hh:00 seam; arming from ws60r rows at or before T',
       '((ws3r trough AND ws60r[T] < 23) OR (ws3r trough AND ws10r, ws15r, ws30r last troughs AND jump > 0)) AND over77 armed[T] -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.99 AND events predicted >= 16 AND median lead >= 480, on both tables (the idea 85 bar)',
       'idea95.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.99 and r[k][0]['events_predicted'] >= 16 and r[k][0]['median_lead_min'] >= 480 for k in r), show_days=True)
h3.by_kind(r)
for k in ('1min', '3min'):
    h2.diag(k, pred)
