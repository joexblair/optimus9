import common as C, h9
E = {'n': 1, 'idea': 'a deep ws30r extremum (trough <= 15 / peak >= 85) predicts the ws60r-to-oob better than any ws30r extremum',
     'lines': ['ws30r'],
     'extremum_rule': 'stretch: each below-50 stretch of ws30r (entered by a cross under 50) has one trough = its min; known at the row ws30r crosses back over 50. Peak mirrors it (above-50 stretch, max, known at the cross back under 50).',
     'condition': 'trough value <= 15 -> predict over77; peak value >= 85 -> predict under23. Base: every ws30r stretch trough / peak.',
     'yes_if': C.YES_STD, 'script': 'agent09/idea01.py'}
f = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws30r']), lambda z, d: (z['ext'] == 'trough' and z['v'] <= 15) or (z['ext'] == 'peak' and z['v'] >= 85))
b = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws30r']))
C.go(E, f, b)
