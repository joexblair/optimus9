import common as C, h9
E = {'n': 19, 'idea': 'a ws10r extremum inside the ws30r side gate predicts better when the ws30r trough (peak) that started the current ws30r side was deep (trough <= 25 / peak >= 75)',
     'lines': ['ws10r', 'ws30r'],
     'extremum_rule': 'stretch for both lines: trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it. The ws30r extremum read is the last ws30r stretch extremum known at or before k.',
     'condition': 'ws10r trough at k, ws30r[k] > 50, and the last ws30r extremum known by k is a trough with value <= 25 -> over77; ws10r peak at k, ws30r[k] < 50, and the last ws30r extremum is a peak with value >= 75 -> under23. Base: every ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision above idea 8 (0.688 1min, 0.730 3min) on both tables', 'script': 'agent09/idea19.py'}
def f(d):
    X = h9.both(h9.ext_stretch, d['ws30r'])
    def keep(z, d):
        k = z['k']; q = h9.last_ext_before(X, k)
        if q is None: return False
        if z['ext'] == 'trough':
            return d['ws30r'][k] > 50 and q['ext'] == 'trough' and q['v'] <= 25
        return d['ws30r'][k] < 50 and q['ext'] == 'peak' and q['v'] >= 75
    return C.preds(h9.both(h9.ext_stretch, d['ws10r']), keep, d)
b = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws10r']))
C.go(E, f, b, lambda o: C.yes_std(o) and o['1min'][0]['precision'] > 0.688 and o['3min'][0]['precision'] > 0.730)
