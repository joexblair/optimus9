"""idea 89: idea 54 OR idea 85. Idea 54 = beyond the fence any ws3r extremum, else a ws3r extremum opposite to the last
50-crossed ws60r-to-oob with ws10r, ws15r, ws30r last extrema the same kind. Idea 85 = beyond the fence any ws3r extremum,
else idea 60 AND the ws60r seam jump agreeing, the called kind armed."""
import h, h2, h3, h5
def fj(d, e, T):
    s = h5.last_step(d, 'ws60r', 60)[T]
    return (e['kind'] == 'trough' and s > 0) or (e['kind'] == 'peak' and s < 0)
def pred(d):
    p54 = h5.fence(d) + h3.opp_last(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r']))
    p85 = h5.arm_filter(d, h5.fence(d) + h5.p60(d, filt=fj))
    return p54 + p85
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(89, 'Idea 54 OR idea 85: beyond the fence any ws3r extremum; otherwise either the confluence opposite to the last ws60r-to-oob (idea 54) or the positioning confluence with the ws60r seam jump agreeing and the called kind armed (idea 85).',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; values at T; last 50-crossed event at or before T; ws60r seam jump of the last hh:00 seam; arming from ws60r rows at or before T',
       'idea 54 call OR idea 85 call (a row called by both counts once); lasts until the next ws60r-to-oob',
       'default AND precision >= 0.99 AND events predicted >= 16 AND median lead >= 530, on both tables',
       'idea89.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.99 and r[k][0]['events_predicted'] >= 16 and r[k][0]['median_lead_min'] >= 530 for k in r), show_days=True)
h3.by_kind(r)
for k in ('1min', '3min'):
    h2.diag(k, pred)
