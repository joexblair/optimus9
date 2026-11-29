"""idea 79: idea 68 (fence part OR idea 60) AND the call's kind is armed at T: an over77-call only while ws60r has been
under 50 since its last cross over 77, an under23-call only while ws60r has been over 50 since its last cross under 23
(HIS 1129 50-crossed rule read forward, from ws60r's own every-cross history at or before T). No last counted event."""
import h, h2, h3, h5
pred = lambda d: h5.arm_filter(d, h5.fence(d) + h5.p60(d))
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(79, 'Idea 68 (beyond the fence any ws3r extremum, otherwise idea 60) AND the called kind is armed at T: ws60r has been under 50 since its last cross over 77 (over77-call) / over 50 since its last cross under 23 (under23-call).',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; values at T; arming from ws60r rows at or before T (every cross of 77 / 23 on the table rows)',
       '((ws3r trough AND ws60r[T] < 23) OR idea 60 trough) AND over77 armed[T] -> over77; peaks mirrored with under23 armed -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.98 AND events predicted >= 16 AND median lead >= 500, on both tables',
       'idea79.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.98 and r[k][0]['events_predicted'] >= 16 and r[k][0]['median_lead_min'] >= 500 for k in r), show_days=True)
h3.by_kind(r)
for k in ('1min', '3min'):
    h2.diag(k, pred)
