"""idea 100: idea 95 with the HIS 1129 post-jump direction (sitting 3 reading: ws60r at the hh:09 row minus ws60r at the
hh:00 row, KNOWN at hh:09) in place of the seam jump step. Tests the two seam readings in the same frame."""
import h, h2, h3, h5
def fj(d, e, T):
    s = h3.last_intent(d, 'ws60r', 60)[T]
    return (e['kind'] == 'trough' and s > 0) or (e['kind'] == 'peak' and s < 0)
pred = lambda d: h5.arm_filter(d, h5.fence(d) + h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=fj))
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(100, 'Idea 95 with ws60r\'s post-jump direction (ws60r at hh:09 minus ws60r at hh:00, known at hh:09) in place of the seam jump step.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; ws60r post-jump direction of the last 60-min seam whose hh:09 row is at or before T; arming from ws60r rows at or before T',
       '((ws3r trough AND ws60r[T] < 23) OR (ws3r trough AND ws10r, ws15r, ws30r last troughs AND post-jump direction > 0)) AND over77 armed[T] -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.99 AND events predicted >= 17 on both tables (the idea 95 result)',
       'idea100.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.99 and r[k][0]['events_predicted'] >= 17 for k in r), show_days=True)
h3.by_kind(r)
for k in ('1min', '3min'):
    h2.diag(k, pred)
