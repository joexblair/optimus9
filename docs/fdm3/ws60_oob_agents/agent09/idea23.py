import common as C, h9
E = {'n': 23, 'idea': 'shift the structure one line faster: a ws10r extremum with ws15r (not ws30r) on that side of 50 for more than 120 min',
     'lines': ['ws10r', 'ws15r'],
     'extremum_rule': 'stretch: ws10r trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it. ws15r side age read at k.',
     'condition': 'trough known at k, ws15r[k] > 50 and ws15r crossed over 50 more than 120 min before k -> over77; peak known at k, ws15r[k] < 50 and ws15r crossed under 50 more than 120 min before k -> under23. Base: every ws10r stretch trough / peak.',
     'yes_if': C.YES_STD, 'script': 'agent09/idea23.py'}
def f(d):
    age, s = h9.side_age(d['ws15r']); m = h9.STEP_MIN[d['k']]
    return C.preds(h9.both(h9.ext_stretch, d['ws10r']), lambda z, d: s[z['k']] == (1 if z['ext'] == 'trough' else -1) and age[z['k']] * m > 120, d)
b = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws10r']))
C.go(E, f, b)
