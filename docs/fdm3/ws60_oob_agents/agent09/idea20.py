import common as C, h9
E = {'n': 20, 'idea': 'a ws15r extremum with ws30r on that side of 50 for more than 120 min (idea 16 with ws15r as the extremum line)',
     'lines': ['ws15r', 'ws30r'],
     'extremum_rule': 'stretch: ws15r trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it. ws30r side age read at k.',
     'condition': 'trough known at k, ws30r[k] > 50 and ws30r crossed over 50 more than 120 min before k -> over77; peak known at k, ws30r[k] < 50 and ws30r crossed under 50 more than 120 min before k -> under23. Base: every ws15r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision above idea 7 (ws15r with the plain ws30r gate: 0.732 1min, 0.667 3min) on both tables', 'script': 'agent09/idea20.py'}
def f(d):
    age, s = h9.side_age(d['ws30r']); m = h9.STEP_MIN[d['k']]
    return C.preds(h9.both(h9.ext_stretch, d['ws15r']), lambda z, d: s[z['k']] == (1 if z['ext'] == 'trough' else -1) and age[z['k']] * m > 120, d)
b = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws15r']))
C.go(E, f, b, lambda o: C.yes_std(o) and o['1min'][0]['precision'] > 0.732 and o['3min'][0]['precision'] > 0.667)
