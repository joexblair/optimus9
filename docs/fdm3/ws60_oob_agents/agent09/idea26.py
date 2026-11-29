import common as C, h9
E = {'n': 26, 'idea': 'idea 25 (ws30r side age <= 240 min) with the ws10r / ws15r extremum known EARLIER by a 10-point rebound (idea 24): earlier known rows inside the bounded gate',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'rebound on ws10r and ws15r: inside each below-50 stretch, running min m; the trough is known at the first row where the line >= m + 10 (or at the cross back over 50 if that comes first); one trough per stretch; peak mirrors it (<= running max - 10). ws30r: stretch extrema, side age read at k.',
     'condition': 'a ws10r or ws15r rebound trough known at k, ws30r[k] > 50, ws30r side age <= 240 min and (age > 120 min OR the last ws30r stretch extremum is a trough <= 25) -> over77; peaks mirror it -> under23. Base: every ws10r and ws15r rebound trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.80 on both tables AND runfirst predicted >= 15 of 16 on both tables', 'script': 'agent09/idea26.py'}
f = lambda d: C.preds(C.ext2(d, h9.ext_rebound, ('ws10r', 'ws15r'), 10), C.gate30(d, 120, 240, 25), d)
b = lambda d: C.preds(C.ext2(d, h9.ext_rebound, ('ws10r', 'ws15r'), 10))
C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.80 and o[k][0]['runfirst_predicted'] >= 15 for k in ('1min', '3min')))
