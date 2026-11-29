"""idea 81: idea 80, with the band part (idea 61) also needing ws60r's last 60-min seam jump to agree with the call: the
jump = ws60r at the first row read after the hh:00 seam minus ws60r at the row before, KNOWN at the hh:00 row; > 0 for an
over77-call, < 0 for an under23-call. The fence part is unchanged. Chosen after the 2026-10-04 15:00 trace (ws60r jumped
31.0 -> 25.1 on the 15:00 seam while ws10r / ws15r sat at 96-98): partly IN-SAMPLE."""
import h, h2, h3, h5
def f(d, e, T):
    s = h5.last_step(d, 'ws60r', 60)[T]
    return h2.w60_ext_row(d, T, e['kind']) < e['at'] and ((e['kind'] == 'trough' and s > 0) or (e['kind'] == 'peak' and s < 0))
pred = lambda d: h5.arm_filter(d, h5.fence(d) + h5.p60(d, filt=f))
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(81, 'Idea 80 with the band part also needing ws60r\'s last 60-min seam jump (first row after the hh:00 seam minus the row before) up for a trough-call, down for a peak-call; chosen after the 2026-10-04 15:00 trace.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; values at T; ws60r 2 h low / high row; ws60r seam jump of the last hh:00 seam at or before T; arming from ws60r rows at or before T',
       '((ws3r trough AND ws60r[T] < 23) OR (idea 61 trough AND last ws60r seam jump > 0)) AND over77 armed[T] -> over77; peaks mirrored (jump < 0) -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.99 AND events predicted >= 16 AND median lead >= 480, on both tables',
       'idea81.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.99 and r[k][0]['events_predicted'] >= 16 and r[k][0]['median_lead_min'] >= 480 for k in r), show_days=True)
h3.by_kind(r)
for k in ('1min', '3min'):
    h2.diag(k, pred)
