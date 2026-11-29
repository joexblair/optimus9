import common as C, h9
E = {'n': 30, 'idea': 'idea 25 with the deep-start branch read through the 2 hour lookback: the ws30r trough that started the current above-50 side is the min of ws30r over the 2 hours up to its cross over 50 (jag-proof), not the min of the last below-50 stretch',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it). ws30r: at its cross over 50 (row c), the trough = min of ws30r[c-2h .. c], known at c; at its cross under 50, the peak = max over the same lookback.',
     'condition': 'a ws10r or ws15r trough known at k, ws30r[k] > 50, ws30r side age <= 240 min, and (age > 120 min OR the 2h-lookback ws30r trough at the cross that started this side <= 25) -> over77; peaks mirror it (2h-lookback ws30r peak >= 75) -> under23. Base: every ws10r and ws15r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.75 (1min) / 0.78 (3min) AND median lead > 238 min (1min) / 183 min (3min), idea 25 re-run on the 50-crossed events', 'script': 'agent09/idea30.py'}
def f(d):
    L = d['L2h'] if d['k'] == '1min' else d['L2h']
    g = C.gate30(d, 120, 240, 25, ext_fn=lambda x, kind: h9.ext_lookback(x, kind, d['L2h']))
    return C.preds(C.ext2(d), g, d)
b = lambda d: C.preds(C.ext2(d))
C.go(E, f, b, lambda o: C.yes_std(o) and o['1min'][0]['precision'] >= 0.75 and o['3min'][0]['precision'] >= 0.78 and (o['1min'][0]['median_lead_min'] or 0) > 238 and (o['3min'][0]['median_lead_min'] or 0) > 183)
