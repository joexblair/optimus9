import common as C, h9
E = {'n': 11, 'idea': 'a ws10r trough predicts over77 when ws30r is above 65 at the known row; a ws10r peak predicts under23 when ws30r is below 35 (the gate line far from 50)',
     'lines': ['ws10r', 'ws30r'],
     'extremum_rule': 'stretch: ws10r trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it.',
     'condition': 'trough known at k and ws30r[k] > 65 -> over77; peak known at k and ws30r[k] < 35 -> under23. Base: every ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision above idea 8 (ws30r > 50 gate: 0.688 1min, 0.730 3min) on both tables', 'script': 'agent09/idea11.py'}
f = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws10r']), lambda z, d: d['ws30r'][z['k']] > 65 if z['ext'] == 'trough' else d['ws30r'][z['k']] < 35, d)
b = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws10r']))
C.go(E, f, b, lambda o: C.yes_std(o) and o['1min'][0]['precision'] > 0.688 and o['3min'][0]['precision'] > 0.730)
