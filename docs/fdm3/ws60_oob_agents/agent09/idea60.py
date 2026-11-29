import common as C, h9, s3, numpy as np
E = {'n': 60, 'idea': 'earlier first prediction: idea 47 plus a prediction AT the ws30r 50-cross row that opens the gate (start extremum deep: trough <= 35 / peak >= 65), made only when the last ws10r stretch extremum known at that row is the same kind (ws10r turned before ws30r crossed)',
     'lines': ['ws10r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross (row c30).',
     'condition': 'idea 47 predictions, plus: at a ws30r cross over 50 (row c30) whose 2h-lookback trough <= 35, if the last ws10r stretch extremum known at or before c30 is a trough -> over77 at c30; peaks mirror it (cross under 50, 2h-lookback peak >= 65, last ws10r extremum a peak) -> under23. Base: every ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.88 on both tables AND events_predicted >= 14 of 17 on both tables AND median lead > 275 min on both tables (idea 47: 275 / 274.5)', 'script': 'agent09/idea60.py'}
def f(d):
    P = C.preds(C.ext2(d, None, ('ws10r',)), s3.g47(d), d)
    X10 = h9.both(h9.ext_stretch, d['ws10r'])
    for q in h9.both(s3.L2(d), d['ws30r']):
        deep = (q['ext'] == 'trough' and q['v'] <= 35) or (q['ext'] == 'peak' and q['v'] >= 65)
        z = h9.last_ext_before(X10, q['k'])
        if deep and z is not None and z['ext'] == q['ext']:
            P.append((q['k'], q['kind']))
    return P
b = lambda d: C.preds(C.ext2(d, None, ('ws10r',)))
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.88 and o[k][0]['events_predicted'] >= 14 and o[k][0]['median_lead_min'] > 275 for k in ('1min', '3min')))
    s3.show_ev('i60', f)
