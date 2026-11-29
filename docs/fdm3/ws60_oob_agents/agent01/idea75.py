"""idea 75: idea 60 AND ws30r's last trough sits earlier on the x axis than ws10r's last trough (peaks mirrored).
IN-SAMPLE: the pair was picked after tabulating the trough orders of idea 60's calls on this same week (all 5 wrongs had
ws10r's trough row before ws30r's)."""
import h, h2, h3
E = {}
def f(d, e, T):
    w = d['ws60r'][T]
    v = [d[L][T] for L in ('ws10r', 'ws15r', 'ws30r')]
    if not (all(x > w for x in v) if e['kind'] == 'trough' else all(x < w for x in v)):
        return False
    a = {}
    for L in ('ws30r', 'ws10r'):
        key = (d['k'], L)
        if key not in E:
            E[key] = h.extrema(d, L)
        a[L] = h.last_ext(E[key], T)['at']
    return a['ws30r'] < a['ws10r']
pred = lambda d: h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f)
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(75, 'Idea 60 AND ws30r\'s last trough earlier on the x axis than ws10r\'s last trough (peaks mirrored); the pair was chosen in-sample from the idea 60 trough orders.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; row = the extremum\'s own row (at); values at T',
       'idea 60 AND at(ws30r last trough) < at(ws10r last trough) -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.97 AND events predicted >= 15 AND median lead >= 300, on both tables',
       'idea75.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.97 and r[k][0]['events_predicted'] >= 15 and r[k][0]['median_lead_min'] >= 300 for k in r), show_days=True)
h3.by_kind(r)
h2.diag('1min', pred)
