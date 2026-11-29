import common as C, h9
E = {'n': 13, 'idea': 'inside the ws30r side gate, a SHALLOW ws10r extremum (trough >= 35 / peak <= 65) predicts better than any gated ws10r extremum',
     'lines': ['ws10r', 'ws30r'],
     'extremum_rule': 'stretch: ws10r trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it.',
     'condition': 'trough value >= 35 and ws30r[k] > 50 -> over77; peak value <= 65 and ws30r[k] < 50 -> under23. Base: every ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision above idea 8 (0.688 1min, 0.730 3min) on both tables', 'script': 'agent09/idea13.py'}
def keep(z, d):
    k = z['k']
    return (z['v'] >= 35 and d['ws30r'][k] > 50) if z['ext'] == 'trough' else (z['v'] <= 65 and d['ws30r'][k] < 50)
f = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws10r']), keep, d)
b = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws10r']))
C.go(E, f, b, lambda o: C.yes_std(o) and o['1min'][0]['precision'] > 0.688 and o['3min'][0]['precision'] > 0.730)
