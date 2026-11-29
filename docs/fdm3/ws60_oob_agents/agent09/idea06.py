import common as C, h9
E = {'n': 6, 'idea': 'a ws30r trough predicts over77 when the 2 hour mean of ws30r at the known row is above 50; a peak predicts under23 when that mean is below 50',
     'lines': ['ws30r'],
     'extremum_rule': 'stretch: ws30r trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it.',
     'condition': 'm = mean of ws30r over rows [k-2h+1, k]; trough and m > 50 -> over77; peak and m < 50 -> under23. Base: every ws30r stretch trough / peak.',
     'yes_if': C.YES_STD, 'script': 'agent09/idea06.py'}
def f(d):
    m = h9.roll(d['ws30r'], d['L2h'])
    return C.preds(h9.both(h9.ext_stretch, d['ws30r']), lambda z, d: (m[z['k']] > 50) == (z['ext'] == 'trough'), d)
b = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws30r']))
C.go(E, f, b)
