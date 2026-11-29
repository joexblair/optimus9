import common as C, h9
E = {'n': 16, 'idea': 'a ws10r extremum inside the ws30r side gate predicts better when ws30r crossed to that side MORE than 120 min before k (an established ws30r side, more than 2 hours old)',
     'lines': ['ws10r', 'ws30r'],
     'extremum_rule': 'stretch: ws10r trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it. ws30r side age = minutes since ws30r last crossed 50, read at k.',
     'condition': 'trough known at k, ws30r[k] > 50 and ws30r crossed over 50 more than 120 min before k -> over77; peak known at k, ws30r[k] < 50 and ws30r crossed under 50 more than 120 min before k -> under23. Base: every ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision above idea 8 (0.688 1min, 0.730 3min) on both tables', 'script': 'agent09/idea16.py'}
def f(d):
    age, s = h9.side_age(d['ws30r']); m = h9.STEP_MIN[d['k']]
    return C.preds(h9.both(h9.ext_stretch, d['ws10r']), lambda z, d: s[z['k']] == (1 if z['ext'] == 'trough' else -1) and age[z["k"]] * m > 120, d)
b = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws10r']))
C.go(E, f, b, lambda o: C.yes_std(o) and o['1min'][0]['precision'] > 0.688 and o['3min'][0]['precision'] > 0.730)
