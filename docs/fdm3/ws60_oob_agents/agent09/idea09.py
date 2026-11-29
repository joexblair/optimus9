import common as C, h9
E = {'n': 9, 'idea': 'a ws5r trough predicts over77 when ws30r is above 50 at the known row; a ws5r peak predicts under23 when ws30r is below 50',
     'lines': ['ws5r', 'ws30r'],
     'extremum_rule': 'stretch: ws5r trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it.',
     'condition': 'trough known at k and ws30r[k] > 50 -> over77; peak known at k and ws30r[k] < 50 -> under23. Base: every ws5r stretch trough / peak.',
     'yes_if': C.YES_STD, 'script': 'agent09/idea09.py'}
f = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws5r']), lambda z, d: (d['ws30r'][z['k']] > 50) == (z['ext'] == 'trough'), d)
b = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws5r']))
C.go(E, f, b)
