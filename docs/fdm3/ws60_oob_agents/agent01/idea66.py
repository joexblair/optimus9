"""idea 66: idea 60 AND each agreeing line's last trough sat below ws60r on its own row (peak: above), i.e. the line went
beyond ws60r at its extremum and is back on the far side of ws60r at T."""
import h, h2, h3
E = {}
def f(d, e, T):
    w = d['ws60r'][T]
    v = [d[L][T] for L in ('ws10r', 'ws15r', 'ws30r')]
    if not (all(x > w for x in v) if e['kind'] == 'trough' else all(x < w for x in v)):
        return False
    for L in ('ws10r', 'ws15r', 'ws30r'):
        key = (d['k'], L)
        if key not in E:
            E[key] = h.extrema(d, L)
        g = h.last_ext(E[key], T)
        if not h.beyond60(d, g):
            return False
    return True
pred = lambda d: h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f)
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(66, 'Idea 60 AND each of the ws10r, ws15r, ws30r last troughs below ws60r on its own row (peaks above): the lines went beyond ws60r and are back across it at T.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; beyond = trough value < ws60r at the trough row (peak > ws60r); values at T',
       'idea 60 AND for each of ws10r, ws15r, ws30r: last trough value < ws60r[trough row] -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision > idea 60 (0.935 / 0.914) AND events predicted >= 15, on both tables',
       'idea66.py', pred, base, yes_fn=lambda r: h2.yes_beat(r, {'1min': .935, '3min': .914}, 15), show_days=True)
h3.by_kind(r)
