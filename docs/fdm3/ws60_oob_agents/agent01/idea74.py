"""idea 74: idea 60 AND the x-axis order of the troughs: ws30r's last trough row <= ws15r's <= ws10r's <= the ws3r trough
row (slow line first; peaks mirrored). HIS 1129 note: the positioning of lines on the x axis."""
import h, h2, h3
E = {}
def f(d, e, T):
    w = d['ws60r'][T]
    v = [d[L][T] for L in ('ws10r', 'ws15r', 'ws30r')]
    if not (all(x > w for x in v) if e['kind'] == 'trough' else all(x < w for x in v)):
        return False
    rows = []
    for L in ('ws30r', 'ws15r', 'ws10r'):
        key = (d['k'], L)
        if key not in E:
            E[key] = h.extrema(d, L)
        rows.append(h.last_ext(E[key], T)['at'])
    rows.append(e['at'])
    return all(rows[i] <= rows[i + 1] for i in range(3))
pred = lambda d: h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f)
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(74, 'Idea 60 AND the troughs sit in order on the x axis: ws30r last trough row <= ws15r <= ws10r <= the ws3r trough row (peaks mirrored).',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; row = the extremum\'s own row (at); values at T',
       'idea 60 AND at(ws30r) <= at(ws15r) <= at(ws10r) <= at(ws3r) -> over77 / under23 by kind; lasts until the next ws60r-to-oob',
       'default AND precision > idea 60 (0.935 / 0.914) AND events predicted >= 15 AND median lead >= 300, on both tables',
       'idea74.py', pred, base, yes_fn=lambda r: h2.yes_beat(r, {'1min': .935, '3min': .914}, 15) and all(r[k][0]['median_lead_min'] >= 300 for k in r), show_days=True)
h3.by_kind(r)
