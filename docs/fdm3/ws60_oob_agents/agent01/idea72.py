"""idea 72: idea 71 with ws60r's own 2 h lookback depth in the band part: a peak call needs ws60r's 2 h min >= 23 (ws60r
not beyond the low fence in the last 2 h), a trough call needs ws60r's 2 h max <= 77."""
import h, h2, h3
def f(d, e, T):
    w = d['ws60r']
    v = [d[L][T] for L in ('ws10r', 'ws15r', 'ws30r')]
    pos = all(x > w[T] for x in v) if e['kind'] == 'trough' else all(x < w[T] for x in v)
    seg = w[max(T - d['LB'], 0):T + 1]
    deep = seg.max() <= 77 if e['kind'] == 'trough' else seg.min() >= 23
    return pos and deep and h2.w60_ext_row(d, T, e['kind']) < e['at']
def pred(d):
    w = d['ws60r']
    oob = [(t, k) for t, k in h.allext(d, 'ws3r') if (k == 'over77' and w[t] < 23) or (k == 'under23' and w[t] > 77)]
    return oob + h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f)
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(72, 'Idea 71 with ws60r\'s own 2 h lookback in the band part: a ws3r peak call only when ws60r stayed at or above 23 over the 2 h lookback, a trough call only when it stayed at or below 77.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; values at T; ws60r 2 h lookback = ws60r over [T-2h, T]',
       '(ws3r trough AND ws60r[T] < 23) OR (idea 61 trough AND max ws60r[T-2h..T] <= 77) -> over77; peaks mirrored (min ws60r[T-2h..T] >= 23) -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.975 AND events predicted >= 16 AND median lead >= 500, on both tables',
       'idea72.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.975 and r[k][0]['events_predicted'] >= 16 and r[k][0]['median_lead_min'] >= 500 for k in r), show_days=True)
h3.by_kind(r)
h2.diag('1min', pred)
