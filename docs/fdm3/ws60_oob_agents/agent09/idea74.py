import common as C, h9, s3, idea62
E = {'n': 74, 'idea': 'the ACTUAL ws10r extremum (his "2 hour lookback is needed to find the actual extremum"): in idea 73, a ws10r stretch trough counts (as a row and as the ws3r agreement read) only when it is the min of ws10r over the 2h lookback up to its known row; a jag stretch is dropped. Steering read before the yes_if: the 3min fail at 09-30 17:33 is a ws10r stretch trough of 48',
     'lines': ['ws3r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'ws10r: stretch trough (min of its below-50 stretch, known at the cross back over 50) kept only when it is <= the min of ws10r over the 2h lookback up to that row; peaks mirror it. ws3r and ws15r: stretch. ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'ws30r on the side at k, side age at k in (30, 240] min, deep 2h-lookback ws30r start (<= 35 / >= 65), AND (an actual ws10r trough known at k, OR a ws3r trough known at k with the last actual ws10r extremum a trough) -> over77; peaks mirror it and also need the last ws15r stretch extremum to be a peak -> under23. Base: every ws3r stretch and actual ws10r trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.93 on both tables AND events_predicted >= 15 of 17 on both tables AND median lead >= 260 min on both tables', 'script': 'agent09/idea74.py'}
def ext_mix(d):
    a = [dict(z, line='ws3r') for z in h9.both(h9.ext_stretch, d['ws3r'])]
    b = [dict(z, line='ws10r') for z in h9.both(s3.ext_new, d['ws10r'], d['L2h'])]
    return sorted(a + b, key=lambda z: z['k'])
def f(d):
    g = C.both_and(s3.g47(d), idea62.gmin(d, 30)); X10 = h9.both(s3.ext_new, d['ws10r'], d['L2h'])
    X15 = h9.both(h9.ext_stretch, d['ws15r'])
    def keep(z, dd=None):
        if not g(z):
            return False
        if z['line'] != 'ws10r':
            q = h9.last_ext_before(X10, z['k'])
            if q is None or q['ext'] != z['ext']:
                return False
        if z['ext'] == 'peak':
            q = h9.last_ext_before(X15, z['k'])
            if q is None or q['ext'] != 'peak':
                return False
        return True
    return C.preds(ext_mix(d), keep, d)
b = lambda d: C.preds(ext_mix(d))
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.93 and o[k][0]['events_predicted'] >= 15 and o[k][0]['median_lead_min'] >= 260 for k in ('1min', '3min')))
    s3.show_ev('i74', f)
