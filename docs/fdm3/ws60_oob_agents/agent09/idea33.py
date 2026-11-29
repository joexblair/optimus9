import common as C, h9
E = {'n': 33, 'idea': 'idea 32 without the 240 min bound on the ws30r side age: the deep (<= 35 / >= 65) 2h-lookback ws30r start gates the whole ws30r side, however long it lasts',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'as idea 32: stretch on ws10r and ws15r; ws30r trough at its cross over 50 = min of ws30r over the 2h lookback up to that cross (known at the cross); peak mirrors it.',
     'condition': 'a ws10r or ws15r trough known at k, ws30r[k] > 50, and the 2h-lookback ws30r trough at the cross that started this side <= 35 -> over77; peaks mirror it (>= 65) -> under23. No side-age bound. Base: every ws10r and ws15r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.85 on both tables AND events_predicted >= 14 of 17 on both tables', 'script': 'agent09/idea33.py'}
def f(d):
    g = C.gate30(d, 10 ** 9, None, 35, ext_fn=lambda x, kind: h9.ext_lookback(x, kind, d['L2h']))
    return C.preds(C.ext2(d), g, d)
b = lambda d: C.preds(C.ext2(d))
C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.85 and o[k][0]['events_predicted'] >= 14 for k in ('1min', '3min')))
