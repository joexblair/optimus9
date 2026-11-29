import common as C, h9
E = {'n': 37, 'idea': 'the idea-32 structure shifted one line faster: ws10r extrema gated by ws15r (side of 50, side age <= 240 min, 2h-lookback ws15r start extremum <= 35 / >= 65) instead of ws30r',
     'lines': ['ws10r', 'ws15r'],
     'extremum_rule': 'stretch on ws10r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws15r trough at its cross over 50 = min of ws15r over the 2h lookback up to that cross, known at the cross; peak mirrors it.',
     'condition': 'a ws10r trough known at k, ws15r[k] > 50, ws15r side age <= 240 min, and the 2h-lookback ws15r trough at the cross that started this ws15r side <= 35 -> over77; peaks mirror it (>= 65) -> under23. Base: every ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.80 on both tables AND events_predicted >= 12 of 17 on both tables', 'script': 'agent09/idea37.py'}
def f(d):
    g = C.gate30(d, 10 ** 9, 240, 35, gate_line='ws15r', ext_fn=lambda x, kind: h9.ext_lookback(x, kind, d['L2h']))
    return C.preds(C.ext2(d, None, ('ws10r',)), g, d)
b = lambda d: C.preds(C.ext2(d, None, ('ws10r',)))
C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.80 and o[k][0]['events_predicted'] >= 12 for k in ('1min', '3min')))
