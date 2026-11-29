import common as C, h9
E = {'n': 10, 'idea': 'a ws10r trough predicts over77 when BOTH ws15r and ws30r are above 50 at the known row; a ws10r peak predicts under23 when both are below 50',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch: ws10r trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it.',
     'condition': 'trough known at k and ws15r[k] > 50 and ws30r[k] > 50 -> over77; peak known at k and ws15r[k] < 50 and ws30r[k] < 50 -> under23. Base: every ws10r stretch trough / peak.',
     'yes_if': C.YES_STD, 'script': 'agent09/idea10.py'}
def keep(z, d):
    k = z['k']
    return (d['ws15r'][k] > 50 and d['ws30r'][k] > 50) if z['ext'] == 'trough' else (d['ws15r'][k] < 50 and d['ws30r'][k] < 50)
f = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws10r']), keep, d)
b = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws10r']))
C.go(E, f, b)
