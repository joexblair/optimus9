import common as C, h9
E = {'n': 21, 'idea': 'the ws10r AND the ws15r extrema together (either line emits a prediction), with ws30r on that side of 50 for more than 120 min',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r and on ws15r: trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it. ws30r side age read at k.',
     'condition': 'a ws10r or ws15r trough known at k, ws30r[k] > 50 and ws30r crossed over 50 more than 120 min before k -> over77; a ws10r or ws15r peak known at k with ws30r < 50 for more than 120 min -> under23. Base: every ws10r and ws15r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND events_predicted above idea 16 (21/72 1min, 18/56 3min) on both tables', 'script': 'agent09/idea21.py'}
def f(d):
    age, s = h9.side_age(d['ws30r']); m = h9.STEP_MIN[d['k']]
    ex = h9.both(h9.ext_stretch, d['ws10r']) + h9.both(h9.ext_stretch, d['ws15r'])
    return C.preds(ex, lambda z, d: s[z['k']] == (1 if z['ext'] == 'trough' else -1) and age[z['k']] * m > 120, d)
b = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws10r']) + h9.both(h9.ext_stretch, d['ws15r']))
C.go(E, f, b, lambda o: C.yes_std(o) and o['1min'][0]['events_predicted'] > 21 and o['3min'][0]['events_predicted'] > 18)
