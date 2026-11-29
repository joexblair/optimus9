import common as C, h9
E = {'n': 4, 'idea': 'a ws30r trough predicts over77 when the ws30r peak before it was high (>= 85); a ws30r peak predicts under23 when the trough before it was low (<= 15)',
     'lines': ['ws30r'],
     'extremum_rule': 'stretch: ws30r trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it. The previous opposite extremum is the stretch extremum of the stretch just before.',
     'condition': 'trough known at k and the previous ws30r peak value >= 85 -> over77; peak known at k and the previous ws30r trough value <= 15 -> under23. Base: every ws30r stretch trough / peak.',
     'yes_if': C.YES_STD, 'script': 'agent09/idea04.py'}
def f(d):
    ex = h9.both(h9.ext_stretch, d['ws30r']); out = []
    for i, z in enumerate(ex):
        prev = [q for q in ex[:i] if q['ext'] != z['ext']]
        if not prev: continue
        p = prev[-1]['v']
        if (z['ext'] == 'trough' and p >= 85) or (z['ext'] == 'peak' and p <= 15):
            out.append((z['k'], z['kind']))
    return out
b = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws30r']))
C.go(E, f, b)
