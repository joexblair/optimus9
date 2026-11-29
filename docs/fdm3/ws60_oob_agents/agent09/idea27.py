import common as C, h9
E = {'n': 27, 'idea': 'idea 25, but only the FIRST gated ws10r / ws15r extremum on each ws30r side of 50 makes a prediction (a new extremum per side, not per ws10r / ws15r stretch)',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r, ws15r and ws30r: trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it. ws30r side age read at k.',
     'condition': 'idea 25 gate (ws10r or ws15r trough known at k, ws30r[k] > 50, ws30r side age <= 240 min, and (age > 120 min OR last ws30r stretch extremum a trough <= 25)) -> over77, and only the first such trough since ws30r crossed over 50; peaks mirror it -> under23. Base: every ws10r and ws15r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.85 on both tables AND events_predicted >= 12 of 17 on both tables', 'script': 'agent09/idea27.py'}
f = lambda d: C.first_per_side(d, C.ext2(d), C.gate30(d, 120, 240, 25))
b = lambda d: C.preds(C.ext2(d))
C.go(E, f, b, lambda o: C.yes_std(o, minp=10) and all(o[k][0]['precision'] >= 0.85 and o[k][0]['events_predicted'] >= 12 for k in ('1min', '3min')))
