import common as C, h9
E = {'n': 47, 'idea': 'decompose idea 32 by extremum line: ws10r extrema ALONE under the idea-32 ws30r gate (no ws15r extrema)',
     'lines': ['ws10r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'a ws10r trough known at k, ws30r[k] > 50, ws30r side age <= 240 min, 2h-lookback ws30r start trough <= 35 -> over77; peaks mirror it (>= 65) -> under23. Base: every ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.889 (1min) / 0.877 (3min) AND events_predicted >= 14 of 17 on both tables (idea 32: ws10r + ws15r)', 'script': 'agent09/idea47.py'}
LN = ('ws10r',)
def f(d):
    g = C.gate30(d, 10 ** 9, 240, 35, ext_fn=lambda x, kind: h9.ext_lookback(x, kind, d['L2h']))
    return C.preds(C.ext2(d, None, LN), g, d)
b = lambda d: C.preds(C.ext2(d, None, LN))
C.go(E, f, b, lambda o: C.yes_std(o) and o['1min'][0]['precision'] >= 0.889 and o['3min'][0]['precision'] >= 0.877 and all(o[k][0]['events_predicted'] >= 14 for k in ('1min', '3min')))
