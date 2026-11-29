"""idea 99: idea 95 without the seam jump: fence part OR (ws3r extremum AND ws10r, ws15r, ws30r last extrema the same
kind), the called kind armed. Measures what the seam jump does inside idea 95."""
import h, h2, h3, h5
pred = lambda d: h5.arm_filter(d, h5.fence(d) + h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r']))
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(99, 'Idea 95 without the seam jump: beyond the fence any ws3r extremum, otherwise a ws3r extremum with ws10r, ws15r, ws30r last extrema the same kind; the called kind armed.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; arming from ws60r rows at or before T',
       '((ws3r trough AND ws60r[T] < 23) OR (ws3r trough AND ws10r, ws15r, ws30r last troughs)) AND over77 armed[T] -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.95 AND events predicted >= 16 on both tables (idea 95 without the jump keeps >= 0.95)',
       'idea99.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.95 and r[k][0]['events_predicted'] >= 16 for k in r), show_days=True)
h3.by_kind(r)
for k in ('1min', '3min'):
    h2.diag(k, pred)
