import common as C, h9, s3
E = {'n': 62, 'idea': 'x-axis position of the extremum against the ws30r cross: idea 47 with a MINIMUM ws30r side age too - a ws10r extremum counts only when it is known 60..240 min after the ws30r 50 cross (60 = half the 2h lookback). Steering read before the yes_if: gated ws10r extrema at side age 0-60 min were 12/15 on 1min, 10/13 on 3min, against 42/45 and 26/27 at 61-240',
     'lines': ['ws10r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'a ws10r trough known at k, ws30r[k] > 50, ws30r side age at k in (60, 240] min, 2h-lookback ws30r start trough <= 35 -> over77; peaks mirror it (>= 65) -> under23. Base: every ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.93 on both tables AND events_predicted >= 13 of 17 on both tables', 'script': 'agent09/idea62.py'}
def gmin(d, lo=60):
    age, s = h9.side_age(d['ws30r']); m = h9.STEP_MIN[d['k']]
    return lambda z, dd=None: age[z['k']] * m > lo
LN = ('ws10r',)
f = lambda d: C.preds(C.ext2(d, None, LN), C.both_and(s3.g47(d), gmin(d)), d)
b = lambda d: C.preds(C.ext2(d, None, LN))
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.93 and o[k][0]['events_predicted'] >= 13 for k in ('1min', '3min')))
    s3.show_ev('i62', f)
