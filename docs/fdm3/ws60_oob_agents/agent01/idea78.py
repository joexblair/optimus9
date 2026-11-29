"""idea 78: idea 29 (no ws60r read) AND the faster lines above the slower ones at T for a trough-call:
ws10r[T] > ws15r[T] > ws30r[T] (peak-call: ws10r < ws15r < ws30r). The reverse order of idea 77."""
import h, h2, h3
def f(d, e, T):
    a, b, c = d['ws30r'][T], d['ws15r'][T], d['ws10r'][T]
    return c > b > a if e['kind'] == 'trough' else c < b < a
pred = lambda d: h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f)
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(78, 'Idea 29 (no ws60r read) AND the faster lines above the slower ones at T for a trough (ws10r > ws15r > ws30r), below for a peak; the reverse of idea 77.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r'],
       'xback on ws3r, ws10r, ws15r, ws30r; last = last KNOWN at or before T; values at T',
       'idea 29 trough AND ws10r[T] > ws15r[T] > ws30r[T] -> over77; idea 29 peak AND ws10r[T] < ws15r[T] < ws30r[T] -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= idea 29 + 0.10 (0.755 / 0.722) AND events predicted >= 15, on both tables',
       'idea78.py', pred, base, yes_fn=lambda r: h2.yes_beat(r, {'1min': .754, '3min': .721}, 15), show_days=True)
h3.by_kind(r)
