import common as C, h9
E = {'n': 31, 'idea': 'idea 30 with ONLY the deep 2h-lookback ws30r start opening the gate (the side-age > 120 min branch removed): does the depth of the ws30r start extremum carry the prediction alone',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'as idea 30: stretch on ws10r and ws15r; ws30r trough at its cross over 50 = min of ws30r over the 2h lookback up to that cross (known at the cross); peak mirrors it.',
     'condition': 'a ws10r or ws15r trough known at k, ws30r[k] > 50, ws30r side age <= 240 min, and the 2h-lookback ws30r trough at the cross that started this side <= 25 -> over77; peaks mirror it (>= 75) -> under23. Base: every ws10r and ws15r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.80 on both tables AND events_predicted >= 12 of 17 on both tables', 'script': 'agent09/idea31.py'}
def f(d):
    g = C.gate30(d, 10 ** 9, 240, 25, ext_fn=lambda x, kind: h9.ext_lookback(x, kind, d['L2h']))
    return C.preds(C.ext2(d), g, d)
b = lambda d: C.preds(C.ext2(d))
C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.80 and o[k][0]['events_predicted'] >= 12 for k in ('1min', '3min')))
