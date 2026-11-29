import common as C, h9
E = {'n': 22, 'idea': 'idea 21 with a wider ws30r gate: the ws30r side counts when it is more than 120 min old OR when the ws30r extremum that started it was deep (trough <= 25 / peak >= 75)',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r, ws15r and ws30r: trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it. The ws30r extremum read is the last ws30r stretch extremum known at or before k.',
     'condition': 'a ws10r or ws15r trough known at k, ws30r[k] > 50, and (ws30r crossed over 50 more than 120 min before k OR the last ws30r extremum is a trough <= 25) -> over77; peaks mirror it (ws30r < 50, age > 120 min OR last ws30r peak >= 75) -> under23. Base: every ws10r and ws15r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND runfirst median lead above idea 21 (170 min 1min, 168 min 3min) on both tables AND precision >= 0.75 on both tables', 'script': 'agent09/idea22.py'}
def f(d):
    age, s = h9.side_age(d['ws30r']); m = h9.STEP_MIN[d['k']]
    X = h9.both(h9.ext_stretch, d['ws30r'])
    def keep(z, d):
        k = z['k']; up = z['ext'] == 'trough'
        if s[k] != (1 if up else -1): return False
        if age[k] * m > 120: return True
        q = h9.last_ext_before(X, k)
        return q is not None and ((up and q['ext'] == 'trough' and q['v'] <= 25) or (not up and q['ext'] == 'peak' and q['v'] >= 75))
    return C.preds(h9.both(h9.ext_stretch, d['ws10r']) + h9.both(h9.ext_stretch, d['ws15r']), keep, d)
b = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws10r']) + h9.both(h9.ext_stretch, d['ws15r']))
def y(o):
    return C.yes_std(o) and all((o[k][0]['runfirst_median_lead_min'] or 0) > t and o[k][0]['precision'] >= 0.75 for k, t in (('1min', 170), ('3min', 168)))
C.go(E, f, b, y)
