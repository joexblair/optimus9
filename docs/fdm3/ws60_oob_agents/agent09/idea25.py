import common as C, h9
E = {'n': 25, 'idea': 'idea 22 with the ws30r side held to at most two 2-hour lookbacks old (side age <= 240 min): a ws30r side older than that stops gating',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r, ws15r and ws30r: trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it. ws30r side age read at k.',
     'condition': 'a ws10r or ws15r trough known at k, ws30r[k] > 50, ws30r side age <= 240 min, and (side age > 120 min OR the last ws30r extremum is a trough <= 25) -> over77; peaks mirror it -> under23. The 240 min bound is part of this idea (2 x the 2 hour lookback). NOTE: on 1min, idea 16 predictions split by age > 240 were seen in steering output (explore4.py) before this run; the 3min table was not. Base: every ws10r and ws15r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.83 on both tables (idea 22 + 0.05)', 'script': 'agent09/idea25.py'}
def f(d):
    age, s = h9.side_age(d['ws30r']); m = h9.STEP_MIN[d['k']]
    X = h9.both(h9.ext_stretch, d['ws30r'])
    def keep(z, d):
        k = z['k']; up = z['ext'] == 'trough'
        if s[k] != (1 if up else -1) or age[k] * m > 240: return False
        if age[k] * m > 120: return True
        q = h9.last_ext_before(X, k)
        return q is not None and ((up and q['ext'] == 'trough' and q['v'] <= 25) or (not up and q['ext'] == 'peak' and q['v'] >= 75))
    return C.preds(h9.both(h9.ext_stretch, d['ws10r']) + h9.both(h9.ext_stretch, d['ws15r']), keep, d)
b = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws10r']) + h9.both(h9.ext_stretch, d['ws15r']))
C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.83 for k in ('1min', '3min')))
