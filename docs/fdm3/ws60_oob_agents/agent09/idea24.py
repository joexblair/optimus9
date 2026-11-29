import common as C, h9
E = {'n': 24, 'idea': 'idea 22 with the ws10r / ws15r extremum known EARLIER: by a 10-point rebound from the running extreme inside the stretch, instead of at the cross back over / under 50',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'rebound on ws10r and ws15r: inside each below-50 stretch, running min m; the trough is known at the first row where the line >= m + 10 (or at the cross back over 50 if that comes first); one trough per stretch. Peak mirrors it (<= running max - 10). ws30r: stretch extrema and side age as in idea 22.',
     'condition': 'as idea 22: trough known at k, ws30r[k] > 50 and (ws30r side > 120 min old OR the last ws30r extremum is a trough <= 25) -> over77; peaks mirror it -> under23. Base: every ws10r and ws15r rebound trough / peak.',
     'yes_if': C.YES_STD + '; AND runfirst median lead above idea 22 (207 min 1min, 175.5 min 3min) on both tables AND precision >= 0.75 on both tables', 'script': 'agent09/idea24.py'}
def f(d):
    age, s = h9.side_age(d['ws30r']); m = h9.STEP_MIN[d['k']]
    X = h9.both(h9.ext_stretch, d['ws30r'])
    def keep(z, d):
        k = z['k']; up = z['ext'] == 'trough'
        if s[k] != (1 if up else -1): return False
        if age[k] * m > 120: return True
        q = h9.last_ext_before(X, k)
        return q is not None and ((up and q['ext'] == 'trough' and q['v'] <= 25) or (not up and q['ext'] == 'peak' and q['v'] >= 75))
    return C.preds(h9.both(h9.ext_rebound, d['ws10r'], 10) + h9.both(h9.ext_rebound, d['ws15r'], 10), keep, d)
b = lambda d: C.preds(h9.both(h9.ext_rebound, d['ws10r'], 10) + h9.both(h9.ext_rebound, d['ws15r'], 10))
def y(o):
    return C.yes_std(o) and all((o[k][0]['runfirst_median_lead_min'] or 0) > t and o[k][0]['precision'] >= 0.75 for k, t in (('1min', 207), ('3min', 175.5)))
C.go(E, f, b, y)
