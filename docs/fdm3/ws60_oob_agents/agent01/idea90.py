"""idea 90: idea 85 with ws5r as the trigger line in both parts (fence part: any ws5r extremum beyond the fence; band part:
ws5r extremum + ws10r, ws15r, ws30r agreement + positioning + ws60r seam jump), the called kind armed."""
import h, h2, h3, h5
def fj(d, e, T):
    s = h5.last_step(d, 'ws60r', 60)[T]
    return (e['kind'] == 'trough' and s > 0) or (e['kind'] == 'peak' and s < 0)
pred = lambda d: h5.arm_filter(d, h5.fence(d, 'ws5r') + h5.p60(d, trig='ws5r', filt=fj))
base = lambda d: h.allext(d, 'ws5r')
r = h2.run(90, 'Idea 85 with ws5r as the trigger in place of ws3r: beyond the fence any ws5r extremum, otherwise a ws5r extremum with ws10r, ws15r, ws30r agreement and positioning AND the ws60r seam jump agreeing; the called kind armed.',
       ['ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws5r, ws10r, ws15r, ws30r; values at T; ws60r seam jump of the last hh:00 seam; arming from ws60r rows at or before T',
       '((ws5r trough AND ws60r[T] < 23) OR (ws5r trough AND ws10r, ws15r, ws30r last troughs AND min(ws10r, ws15r, ws30r)[T] > ws60r[T] AND jump > 0)) AND over77 armed[T] -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.99 AND events predicted >= 16 AND median lead >= 480, on both tables (the idea 85 bar)',
       'idea90.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.99 and r[k][0]['events_predicted'] >= 16 and r[k][0]['median_lead_min'] >= 480 for k in r), show_days=True)
h3.by_kind(r)
for k in ('1min', '3min'):
    h2.diag(k, pred)
