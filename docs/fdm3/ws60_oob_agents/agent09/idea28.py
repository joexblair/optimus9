import common as C, h9
E = {'n': 28, 'idea': 'idea 25 plus ws30r inside the 23..77 fence at the known row (a trough needs ws30r[k] <= 77, a peak needs ws30r[k] >= 23): a ws30r already past the oob line stops the prediction',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r, ws15r and ws30r: trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it. ws30r side age and value read at k.',
     'condition': 'idea 25 gate (ws10r or ws15r trough known at k, ws30r[k] > 50, ws30r side age <= 240 min, and (age > 120 min OR last ws30r stretch extremum a trough <= 25)) AND ws30r[k] <= 77 -> over77; peaks mirror it (ws30r[k] >= 23) -> under23. NOTE: the 1min idea-25 fails (explore5.py) were seen with their ws30r values before this run; the successes were not. Base: every ws10r and ws15r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.82 on both tables AND events_predicted >= 13 of 17 on both tables', 'script': 'agent09/idea28.py'}
def f(d):
    g = C.gate30(d, 120, 240, 25); w = d['ws30r']
    fence = lambda z, dd=None: (w[z['k']] <= 77) if z['ext'] == 'trough' else (w[z['k']] >= 23)
    return C.preds(C.ext2(d), C.both_and(g, fence), d)
b = lambda d: C.preds(C.ext2(d))
C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.82 and o[k][0]['events_predicted'] >= 13 for k in ('1min', '3min')))
