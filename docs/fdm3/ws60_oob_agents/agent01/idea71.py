"""idea 71: idea 68 with idea 61 in the band (positioning confluence AND ws60r's own 2 h low / high earlier than the ws3r
extremum); no last event."""
import h, h2, h3
def f(d, e, T):
    w = d['ws60r'][T]
    v = [d[L][T] for L in ('ws10r', 'ws15r', 'ws30r')]
    pos = all(x > w for x in v) if e['kind'] == 'trough' else all(x < w for x in v)
    return pos and h2.w60_ext_row(d, T, e['kind']) < e['at']
def pred(d):
    w = d['ws60r']
    oob = [(t, k) for t, k in h.allext(d, 'ws3r') if (k == 'over77' and w[t] < 23) or (k == 'under23' and w[t] > 77)]
    return oob + h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f)
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(71, 'Two parts with no last event: beyond the fence any ws3r extremum; otherwise idea 61 (idea 60 AND ws60r\'s own 2 h low / high earlier than the ws3r extremum).',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; values at T; ws60r 2 h low = min over [T-2h, T], last row on ties (high mirrored)',
       '(ws3r trough AND ws60r[T] < 23) OR (idea 61 trough) -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.975 AND events predicted >= 16 AND median lead >= 500, on both tables',
       'idea71.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.975 and r[k][0]['events_predicted'] >= 16 and r[k][0]['median_lead_min'] >= 500 for k in r), show_days=True)
h3.by_kind(r)
