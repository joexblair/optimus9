"""idea 80: idea 71 (fence part OR idea 61) AND the called kind armed at T (idea 79's arming). No last counted event."""
import h, h2, h3, h5
def f61(d, e, T):
    return h2.w60_ext_row(d, T, e['kind']) < e['at']
pred = lambda d: h5.arm_filter(d, h5.fence(d) + h5.p60(d, filt=f61))
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(80, 'Idea 71 (beyond the fence any ws3r extremum, otherwise idea 61) AND the called kind armed at T (ws60r crossed 50 since its last cross of that kind).',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; values at T; ws60r 2 h low / high row over [T-2h, T] (last row on ties); arming from ws60r rows at or before T',
       '((ws3r trough AND ws60r[T] < 23) OR idea 61 trough) AND over77 armed[T] -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.98 AND events predicted >= 16 AND median lead >= 500, on both tables',
       'idea80.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.98 and r[k][0]['events_predicted'] >= 16 and r[k][0]['median_lead_min'] >= 500 for k in r), show_days=True)
h3.by_kind(r)
for k in ('1min', '3min'):
    h2.diag(k, pred)
