"""idea 61: idea 60 AND ws60r's own 2 h low earlier on the x axis than the ws3r trough (2 h high earlier than the ws3r peak)."""
import h, h2, h3
def f(d, e, T):
    w = d['ws60r'][T]
    v = [d[L][T] for L in ('ws10r', 'ws15r', 'ws30r')]
    pos = all(x > w for x in v) if e['kind'] == 'trough' else all(x < w for x in v)
    return pos and h2.w60_ext_row(d, T, e['kind']) < e['at']
pred = lambda d: h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f)
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(61, 'Idea 60 with ws60r\'s own 2 h low earlier on the x axis than the ws3r trough (2 h high earlier than the ws3r peak); no fence and no last event.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; ws60r 2 h low = min of ws60r over [T-2h, T], last row on ties (high mirrored)',
       'idea 60 AND row(ws60r 2 h low) < row(ws3r trough) -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision > idea 60 (0.935 / 0.914) AND events predicted >= 15, on both tables',
       'idea61.py', pred, base, yes_fn=lambda r: h2.yes_beat(r, {'1min': .935, '3min': .914}, 15), show_days=True)
h3.by_kind(r)
h2.diag('1min', lambda d: h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f))
