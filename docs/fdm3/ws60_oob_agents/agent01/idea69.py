"""idea 69: idea 60 without ws15r: ws3r extremum, ws10r and ws30r last the same kind and both on the far side of ws60r at T."""
import h, h2, h3
def f(d, e, T):
    w = d['ws60r'][T]
    v = [d[L][T] for L in ('ws10r', 'ws30r')]
    return all(x > w for x in v) if e['kind'] == 'trough' else all(x < w for x in v)
pred = lambda d: h2.conf(d, 'ws3r', ['ws30r', 'ws10r'], filt=f)
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(69, 'Idea 60 without ws15r: a ws3r extremum while ws10r and ws30r last are the same kind and both on the far side of ws60r at T.',
       ['ws3r', 'ws10r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws30r; values at T',
       'ws3r trough AND ws10r, ws30r last troughs AND min(ws10r, ws30r)[T] > ws60r[T] -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= idea 60 (0.935 / 0.914) AND median lead > idea 60 (322 / 310.5) AND events predicted >= 16, on both tables',
       'idea69.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= {'1min': .935, '3min': .914}[k] and r[k][0]['median_lead_min'] > {'1min': 322, '3min': 310.5}[k] and r[k][0]['events_predicted'] >= 16 for k in r), show_days=True)
h3.by_kind(r)
