"""idea 77: idea 29 (no ws60r read at all) AND the slower lines sit above the faster ones at T for a trough-call:
ws30r[T] > ws15r[T] > ws10r[T] (peak-call: ws30r < ws15r < ws10r)."""
import h, h2, h3
def f(d, e, T):
    a, b, c = d['ws30r'][T], d['ws15r'][T], d['ws10r'][T]
    return a > b > c if e['kind'] == 'trough' else a < b < c
pred = lambda d: h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f)
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(77, 'Idea 29 (ws3r extremum, ws10r ws15r ws30r last extrema the same kind; no ws60r read) AND the slower lines above the faster ones at T for a trough (ws30r > ws15r > ws10r), below for a peak.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r'],
       'xback on ws3r, ws10r, ws15r, ws30r; last = last KNOWN at or before T; values at T',
       'idea 29 trough AND ws30r[T] > ws15r[T] > ws10r[T] -> over77; idea 29 peak AND ws30r[T] < ws15r[T] < ws10r[T] -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= idea 29 + 0.10 (0.755 / 0.722) AND events predicted >= 15, on both tables',
       'idea77.py', pred, base, yes_fn=lambda r: h2.yes_beat(r, {'1min': .754, '3min': .721}, 15), show_days=True)
h3.by_kind(r)
