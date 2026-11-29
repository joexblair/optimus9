import common as C, h9
E = {'n': 18, 'idea': 'a ws5r extremum with ws30r on that side of 50 for more than 120 min (idea 16 with the faster ws5r as the extremum line)',
     'lines': ['ws5r', 'ws30r'],
     'extremum_rule': 'stretch: ws5r trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it. ws30r side age read at k.',
     'condition': 'trough known at k, ws30r[k] > 50 and ws30r crossed over 50 more than 120 min before k -> over77; peak known at k, ws30r[k] < 50 and ws30r crossed under 50 more than 120 min before k -> under23. Base: every ws5r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND runfirst median lead above idea 16 (170 min 1min, 168 min 3min) on both tables', 'script': 'agent09/idea18.py'}
def f(d):
    age, s = h9.side_age(d['ws30r']); m = h9.STEP_MIN[d['k']]
    return C.preds(h9.both(h9.ext_stretch, d['ws5r']), lambda z, d: s[z['k']] == (1 if z['ext'] == 'trough' else -1) and age[z['k']] * m > 120, d)
b = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws5r']))
def y(o):
    return C.yes_std(o) and all((o[k][0]['runfirst_median_lead_min'] or 0) > t for k, t in (('1min', 170), ('3min', 168)))
C.go(E, f, b, y)
