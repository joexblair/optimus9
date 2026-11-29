"""idea 87: idea 85 with the band part read on positioning only (no last-extremum agreement of ws10r / ws15r / ws30r):
fence part OR (ws3r extremum AND positioning AND ws60r seam jump agrees), AND the called kind armed."""
import h, h2, h3, h5
def pred(d):
    s = h5.last_step(d, 'ws60r', 60)
    band = [(t, k) for t, k in h.allext(d, 'ws3r') if h5.pos(d, t, k) and ((k == 'over77' and s[t] > 0) or (k == 'under23' and s[t] < 0))]
    return h5.arm_filter(d, h5.fence(d) + band)
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(87, 'Idea 85 with no last-extremum agreement: beyond the fence any ws3r extremum, otherwise a ws3r extremum with ws10r, ws15r, ws30r on the far side of ws60r at T AND ws60r\'s last seam jump agreeing; the called kind armed.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r; ws10r, ws15r, ws30r, ws60r values at T; ws60r seam jump of the last hh:00 seam at or before T; arming from ws60r rows at or before T',
       '((ws3r trough AND ws60r[T] < 23) OR (ws3r trough AND min(ws10r, ws15r, ws30r)[T] > ws60r[T] AND jump > 0)) AND over77 armed[T] -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.99 AND events predicted >= 16 AND median lead >= 480, on both tables',
       'idea87.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.99 and r[k][0]['events_predicted'] >= 16 and r[k][0]['median_lead_min'] >= 480 for k in r), show_days=True)
h3.by_kind(r)
for k in ('1min', '3min'):
    h2.diag(k, pred)
