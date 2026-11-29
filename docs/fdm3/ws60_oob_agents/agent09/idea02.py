import common as C, h9
E = {'n': 2, 'idea': 'a shallow ws30r extremum (trough >= 35 / peak <= 65) predicts the ws60r-to-oob better than any ws30r extremum',
     'lines': ['ws30r'],
     'extremum_rule': 'stretch: each below-50 stretch of ws30r has one trough = its min; known at the row ws30r crosses back over 50. Peak mirrors it.',
     'condition': 'trough value >= 35 -> predict over77; peak value <= 65 -> predict under23. Base: every ws30r stretch trough / peak.',
     'yes_if': C.YES_STD, 'script': 'agent09/idea02.py'}
f = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws30r']), lambda z, d: (z['ext'] == 'trough' and z['v'] >= 35) or (z['ext'] == 'peak' and z['v'] <= 65))
b = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws30r']))
C.go(E, f, b)
