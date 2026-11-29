"""idea 63: idea 62 (positioning) AND ws30r's last extremum the same kind (the one slow line's agreement)."""
import h, h2, h3
def f(d, e, T):
    w = d['ws60r'][T]
    v = [d[L][T] for L in ('ws10r', 'ws15r', 'ws30r')]
    return all(x > w for x in v) if e['kind'] == 'trough' else all(x < w for x in v)
pred = lambda d: h2.conf(d, 'ws3r', ['ws30r'], filt=f)
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(63, 'Idea 62 (ws10r, ws15r, ws30r on the far side of ws60r at T) AND ws30r last extremum the same kind as the ws3r extremum.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws30r; ws10r, ws15r, ws30r, ws60r values at the known row T',
       'ws3r trough AND ws30r last trough AND min(ws10r, ws15r, ws30r)[T] > ws60r[T] -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.92 AND median lead > idea 60 (322 / 310.5) AND events predicted >= 15, on both tables',
       'idea63.py', pred, base, yes_fn=lambda r: h2.yes_lead(r, 0.92, {'1min': 322, '3min': 310.5}, 15), show_days=True)
h3.by_kind(r)
