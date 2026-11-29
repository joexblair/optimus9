"""idea 91: the band part of idea 85 on its own (no fence part): idea 60 AND the ws60r seam jump agreeing AND the called
kind armed. Measures how early the lines themselves call, without any extremum taken while ws60r is beyond the fence."""
import h, h2, h3, h5
def fj(d, e, T):
    s = h5.last_step(d, 'ws60r', 60)[T]
    return (e['kind'] == 'trough' and s > 0) or (e['kind'] == 'peak' and s < 0)
pred = lambda d: h5.arm_filter(d, h5.p60(d, filt=fj))
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(91, 'The band part of idea 85 alone: a ws3r extremum with ws10r, ws15r, ws30r last extrema the same kind and on the far side of ws60r at T AND ws60r\'s last seam jump agreeing; the called kind armed; no fence part.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; values at T; ws60r seam jump of the last hh:00 seam; arming from ws60r rows at or before T',
       'ws3r trough AND ws10r, ws15r, ws30r last troughs AND min(ws10r, ws15r, ws30r)[T] > ws60r[T] AND jump > 0 AND over77 armed[T] -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.97 AND events predicted >= 15 AND median lead >= 300, on both tables',
       'idea91.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.97 and r[k][0]['events_predicted'] >= 15 and r[k][0]['median_lead_min'] >= 300 for k in r), show_days=True)
h3.by_kind(r)
for k in ('1min', '3min'):
    h2.diag(k, pred)
