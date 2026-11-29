import common as C, h9
E = {'n': 17, 'idea': 'combine idea 13 and idea 16: a SHALLOW ws10r extremum (trough >= 35 / peak <= 65) with ws30r on that side of 50 for more than 120 min',
     'lines': ['ws10r', 'ws30r'],
     'extremum_rule': 'stretch: ws10r trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it. ws30r side age read at k.',
     'condition': 'trough value >= 35, ws30r[k] > 50 and ws30r crossed over 50 more than 120 min before k -> over77; peak value <= 65, ws30r[k] < 50 and ws30r crossed under 50 more than 120 min before k -> under23. Base: every ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision above idea 16 (0.781 1min, 0.780 3min) on both tables', 'script': 'agent09/idea17.py'}
def f(d):
    age, s = h9.side_age(d['ws30r']); m = h9.STEP_MIN[d['k']]
    def keep(z, d):
        k = z['k']; ok_side = s[k] == (1 if z['ext'] == 'trough' else -1) and age[k] * m > 120
        return ok_side and (z['v'] >= 35 if z['ext'] == 'trough' else z['v'] <= 65)
    return C.preds(h9.both(h9.ext_stretch, d['ws10r']), keep, d)
b = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws10r']))
C.go(E, f, b, lambda o: C.yes_std(o) and o['1min'][0]['precision'] > 0.781 and o['3min'][0]['precision'] > 0.780)
