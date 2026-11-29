"""idea 73: idea 60 with the ws10r, ws15r, ws30r troughs / peaks known by the turn rule (10 points back off the running
extremum, or the cross back over 50 if sooner)."""
import h, h2, h3
def f(d, e, T):
    w = d['ws60r'][T]
    v = [d[L][T] for L in ('ws10r', 'ws15r', 'ws30r')]
    return all(x > w for x in v) if e['kind'] == 'trough' else all(x < w for x in v)
pred = lambda d: h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], orule='turn', filt=f)
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(73, 'Idea 60 with the ws10r, ws15r and ws30r extrema known by the turn rule (10 points back off the extremum).',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'ws3r xback; ws10r, ws15r, ws30r turn k = 10 (KNOWN at the first row the line is >= its running 2 h min after the last peak + 10 while under 50, or at the cross back over 50); values at T',
       'ws3r trough AND ws10r, ws15r, ws30r last (turn) troughs AND min(ws10r, ws15r, ws30r)[T] > ws60r[T] -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.92 AND median lead > idea 60 (322 / 310.5) AND events predicted >= 16, on both tables',
       'idea73.py', pred, base, yes_fn=lambda r: h2.yes_lead(r, 0.92, {'1min': 322, '3min': 310.5}, 16), show_days=True)
h3.by_kind(r)
