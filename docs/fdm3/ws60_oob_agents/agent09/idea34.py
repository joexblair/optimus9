import common as C, h9
E = {'n': 34, 'idea': 'idea 32 with all four faster lines as extremum lines (ws3r, ws5r, ws10r, ws15r): more extrema under the same ws30r gate, so the first gated extremum can come earlier',
     'lines': ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r, ws5r, ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r trough at its cross over 50 = min of ws30r over the 2h lookback up to that cross (known at the cross); peak mirrors it.',
     'condition': 'a ws3r, ws5r, ws10r or ws15r trough known at k, ws30r[k] > 50, ws30r side age <= 240 min, and the 2h-lookback ws30r trough at the cross that started this side <= 35 -> over77; peaks mirror it (>= 65) -> under23. Base: every ws3r, ws5r, ws10r and ws15r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.85 on both tables AND events_predicted >= 14 of 17 AND median lead > 278 min (1min) / 277.5 min (3min), idea 32', 'script': 'agent09/idea34.py'}
LN = ('ws3r', 'ws5r', 'ws10r', 'ws15r')
def f(d):
    g = C.gate30(d, 10 ** 9, 240, 35, ext_fn=lambda x, kind: h9.ext_lookback(x, kind, d['L2h']))
    return C.preds(C.ext2(d, None, LN), g, d)
b = lambda d: C.preds(C.ext2(d, None, LN))
C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.85 and o[k][0]['events_predicted'] >= 14 for k in ('1min', '3min')) and (o['1min'][0]['median_lead_min'] or 0) > 278 and (o['3min'][0]['median_lead_min'] or 0) > 277.5)
