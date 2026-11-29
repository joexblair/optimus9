"""idea 70: idea 60 with ws5r added: ws5r, ws10r, ws15r, ws30r last the same kind and all four on the far side of ws60r at T."""
import h, h2, h3
LS = ('ws5r', 'ws10r', 'ws15r', 'ws30r')
def f(d, e, T):
    w = d['ws60r'][T]
    v = [d[L][T] for L in LS]
    return all(x > w for x in v) if e['kind'] == 'trough' else all(x < w for x in v)
pred = lambda d: h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r', 'ws5r'], filt=f)
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(70, 'Idea 60 with ws5r added: a ws3r extremum while ws5r, ws10r, ws15r and ws30r last are the same kind and all four on the far side of ws60r at T.',
       ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on all five; values at T',
       'ws3r trough AND ws5r, ws10r, ws15r, ws30r last troughs AND min(ws5r, ws10r, ws15r, ws30r)[T] > ws60r[T] -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision > idea 60 (0.935 / 0.914) AND events predicted >= 15, on both tables',
       'idea70.py', pred, base, yes_fn=lambda r: h2.yes_beat(r, {'1min': .935, '3min': .914}, 15), show_days=True)
h3.by_kind(r)
