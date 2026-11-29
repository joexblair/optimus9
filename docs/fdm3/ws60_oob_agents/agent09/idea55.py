import common as C, h9, s3
E = {'n': 55, 'idea': 'ws15r extrema ALONE under the idea-47 ws30r gate (decompose idea 32 the other way: 47 was ws10r alone)',
     'lines': ['ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'a ws15r trough known at k, ws30r[k] > 50, ws30r side age <= 240 min, 2h-lookback ws30r start trough <= 35 -> over77; peaks mirror it (>= 65) -> under23. Base: every ws15r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.90 on both tables AND events_predicted >= 13 of 17 on both tables', 'script': 'agent09/idea55.py'}
LN = ('ws15r',)
f = lambda d: C.preds(C.ext2(d, None, LN), s3.g47(d), d)
b = lambda d: C.preds(C.ext2(d, None, LN))
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.90 and o[k][0]['events_predicted'] >= 13 for k in ('1min', '3min')))
    s3.show_ev('i55', f)
