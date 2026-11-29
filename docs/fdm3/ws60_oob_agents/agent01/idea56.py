"""idea 56: the same-kind call (the only event idea 54 misses inside the run): a ws3r extremum of the SAME kind as the
last ws60r-to-oob, with ws10r, ws15r, ws30r last the same kind, 23 <= ws60r[T] <= 77, and ws60r's 2 h low (trough) /
high (peak) earlier on the x axis than the ws3r extremum."""
import h, h2, h3
def pred(d):
    w = d['ws60r']
    f = lambda d, e, T: h2.w60_ext_row(d, T, e['kind']) < e['at'] and 23 <= w[T] <= 77
    return h3.same_last(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f))
base = lambda d: h3.same_last(d, h.allext(d, 'ws3r'))
r = h2.run(56, 'A ws3r extremum of the same kind as the last ws60r-to-oob, with ws10r, ws15r, ws30r last the same kind, ws60r inside 23..77 and its own 2 h low / high earlier than the ws3r extremum.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; ws60r 2 h low = min of ws60r over [T-2h, T], last row on ties (high mirrored)',
       'ws3r trough AND last event over77 AND ws10r, ws15r, ws30r last troughs AND 23 <= ws60r[T] <= 77 AND row(ws60r 2 h low) < row(ws3r trough) -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'base = same-kind ws3r extrema at level. precision >= base + 0.10 AND >= 0.50 AND the 2026-09-29 08:00:00 over77 is among the events predicted, on both tables',
       'idea56.py', pred, base, yes_fn=lambda r: all(h2.gain(r, k) >= 0.10 and r[k][0]['precision'] is not None and r[k][0]['precision'] >= 0.5 for k in r) and all(any(q == 2 for t, kk, o, q in r[k][0]['_S'] if o) for k in r))
h3.by_kind(r)
