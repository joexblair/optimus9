import common as C, h9
E = {'n': 3, 'idea': 'a ws30r extremum predicts better when ws5r, ws10r and ws15r are on the same side of 50 as ws30r at the known row',
     'lines': ['ws30r', 'ws15r', 'ws10r', 'ws5r'],
     'extremum_rule': 'stretch: ws30r trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it.',
     'condition': 'at the trough known row k: ws5r[k], ws10r[k], ws15r[k] all > 50 -> predict over77; at a peak known row: all three < 50 -> predict under23. Base: every ws30r stretch trough / peak.',
     'yes_if': C.YES_STD, 'script': 'agent09/idea03.py'}
def keep(z, d):
    k = z['k']; v = [d[n][k] for n in ('ws5r', 'ws10r', 'ws15r')]
    return all(x > 50 for x in v) if z['ext'] == 'trough' else all(x < 50 for x in v)
f = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws30r']), keep, d)
b = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws30r']))
C.go(E, f, b)
