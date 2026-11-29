import common as C, h9
E = {'n': 29, 'idea': 'ws3r extrema under the idea-25 ws30r gate: does the fastest line, read through the same gate, predict as well as ws10r / ws15r',
     'lines': ['ws3r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r and ws30r: trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it. ws30r side age read at k.',
     'condition': 'a ws3r trough known at k, ws30r[k] > 50, ws30r side age <= 240 min and (age > 120 min OR the last ws30r stretch extremum is a trough <= 25) -> over77; peaks mirror it -> under23. Base: every ws3r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.75 on 1min and >= 0.78 on 3min (idea 25 re-run on the 50-crossed events)', 'script': 'agent09/idea29.py'}
f = lambda d: C.preds(C.ext2(d, None, ('ws3r',)), C.gate30(d, 120, 240, 25), d)
b = lambda d: C.preds(C.ext2(d, None, ('ws3r',)))
C.go(E, f, b, lambda o: C.yes_std(o) and o['1min'][0]['precision'] >= 0.75 and o['3min'][0]['precision'] >= 0.78)
