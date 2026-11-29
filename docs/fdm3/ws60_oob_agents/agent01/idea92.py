"""idea 92: idea 91 with the agreeing lines (ws10r, ws15r, ws30r) read on the turn rule (known 10 points off the extremum,
or at the cross back over 50 if sooner) - to see if the seam jump + arming keep the turn rule's earlier calls right."""
import h, h2, h3, h5
def fj(d, e, T):
    s = h5.last_step(d, 'ws60r', 60)[T]
    return (e['kind'] == 'trough' and s > 0) or (e['kind'] == 'peak' and s < 0) if h5.pos(d, T, e['kind']) else False
pred = lambda d: h5.arm_filter(d, h2.conf_mix(d, 'ws3r', [('ws30r', 'turn'), ('ws15r', 'turn'), ('ws10r', 'turn')], filt=fj))
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(92, 'Idea 91 with ws10r, ws15r, ws30r read on the turn rule (known at the first row 10 points off the extremum, or the cross back over 50 if sooner); ws3r stays on xback.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r; turn (k = 10 r points) on ws10r, ws15r, ws30r; values at T; ws60r seam jump of the last hh:00 seam; arming from ws60r rows at or before T',
       'ws3r trough AND ws10r, ws15r, ws30r last troughs (turn) AND min(ws10r, ws15r, ws30r)[T] > ws60r[T] AND jump > 0 AND over77 armed[T] -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.97 AND events predicted >= 15 AND median lead > idea 91 (235.5 / 234), on both tables',
       'idea92.py', pred, base, yes_fn=lambda r: h2.yes_lead(r, 0.97, {'1min': 235.5, '3min': 234}, 15), show_days=True)
h3.by_kind(r)
for k in ('1min', '3min'):
    h2.diag(k, pred)
