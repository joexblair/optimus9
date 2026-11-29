"""idea 44: the two-part read: beyond the fence any ws3r extremum (idea 39), inside the band idea 43."""
import h, h2
f = lambda d, e, T: h2.w60_ext_row(d, T, e['kind']) < e['at']
def pred(d):
    w = d['ws60r']
    oob = [(t, k) for t, k in h.allext(d, 'ws3r') if (k == 'over77' and w[t] < 23) or (k == 'under23' and w[t] > 77)]
    return oob + h2.band(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f))
base = lambda d: h.allext(d, 'ws3r')
h2.run(44, 'Two parts on the ws3r extremum: while ws60r is beyond the fence (< 23 / > 77) any ws3r trough / peak; inside the band the idea 43 rule.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; ws60r 2 h low = min of ws60r over [T-2h, T], last row on ties',
       '(ws3r trough AND ws60r[T] < 23) OR (idea 43 trough: ws10r, ws15r, ws30r last troughs, 23 <= ws60r[T] < 50, ws60r 2 h low row < ws3r trough row) -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.95 AND events predicted >= 15, on both tables',
       'idea44.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.95 and r[k][0]['events_predicted'] >= 15 for k in r), show_days=True)
