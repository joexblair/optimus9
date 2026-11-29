"""idea 68: idea 39 (any ws3r extremum while ws60r is beyond the fence) OR idea 60 (positioning confluence); no last event."""
import h, h2, h3
def f(d, e, T):
    w = d['ws60r'][T]
    v = [d[L][T] for L in ('ws10r', 'ws15r', 'ws30r')]
    return all(x > w for x in v) if e['kind'] == 'trough' else all(x < w for x in v)
def pred(d):
    w = d['ws60r']
    oob = [(t, k) for t, k in h.allext(d, 'ws3r') if (k == 'over77' and w[t] < 23) or (k == 'under23' and w[t] > 77)]
    return oob + h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f)
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(68, 'Two parts with no last event: while ws60r is beyond the fence any ws3r extremum; otherwise idea 60 (ws10r, ws15r, ws30r last the same kind and all on the far side of ws60r at T).',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; values at T',
       '(ws3r trough AND ws60r[T] < 23) OR (idea 60 trough) -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.98 AND events predicted >= 15 AND median lead >= 500, on both tables',
       'idea68.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.98 and r[k][0]['events_predicted'] >= 15 and r[k][0]['median_lead_min'] >= 500 for k in r), show_days=True)
h3.by_kind(r)
