import common as C, h9
E = {'n': 41, 'idea': 'idea 32 with the ws10r / ws15r extremum known EARLIER by a 10-point rebound from the running extreme inside its stretch (instead of at its cross back over / under 50)',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'rebound on ws10r and ws15r: inside each below-50 stretch, running min m; the trough is known at the first row where the line >= m + 10 (or at the cross back over 50 if that comes first); one per stretch; peak mirrors it. ws30r trough at its cross over 50 = min over the 2h lookback, known at the cross; peak mirrors it.',
     'condition': 'a ws10r or ws15r rebound trough known at k, ws30r[k] > 50, ws30r side age <= 240 min, 2h-lookback ws30r start trough <= 35 -> over77; peaks mirror it (>= 65) -> under23. Base: every ws10r and ws15r rebound trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.85 on both tables AND events_predicted >= 15 of 17 on both tables', 'script': 'agent09/idea41.py'}
def f(d):
    g = C.gate30(d, 10 ** 9, 240, 35, ext_fn=lambda x, kind: h9.ext_lookback(x, kind, d['L2h']))
    return C.preds(C.ext2(d, h9.ext_rebound, ('ws10r', 'ws15r'), 10), g, d)
b = lambda d: C.preds(C.ext2(d, h9.ext_rebound, ('ws10r', 'ws15r'), 10))
C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.85 and o[k][0]['events_predicted'] >= 15 for k in ('1min', '3min')))
