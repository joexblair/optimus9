"""idea 84: idea 51 (any ws3r extremum of the kind opposite to the last 50-crossed ws60r-to-oob) AND ws60r's last 60-min
seam jump agrees with the call (> 0 trough-call, < 0 peak-call). No agreeing lines."""
import h, h2, h3, h5
def pred(d):
    s = h5.last_step(d, 'ws60r', 60)
    return [(t, k) for t, k in h3.opp_last(d, h.allext(d, 'ws3r')) if (k == 'over77' and s[t] > 0) or (k == 'under23' and s[t] < 0)]
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(84, 'Idea 51 (any ws3r extremum whose kind is opposite to the last ws60r-to-oob) AND ws60r\'s last 60-min seam jump up for a trough, down for a peak.',
       ['ws3r', 'ws60r'],
       'xback on ws3r; last 50-crossed ws60r-to-oob at or before T; ws60r seam jump of the last hh:00 seam at or before T',
       'ws3r trough AND last event under23 AND last ws60r seam jump > 0 -> over77; ws3r peak AND last event over77 AND jump < 0 -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.97 AND events predicted >= 15 AND median lead >= 500, on both tables (idea 51: 0.903 / 0.908)',
       'idea84.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.97 and r[k][0]['events_predicted'] >= 15 and r[k][0]['median_lead_min'] >= 500 for k in r), show_days=True)
h3.by_kind(r)
for k in ('1min', '3min'):
    h2.diag(k, pred)
