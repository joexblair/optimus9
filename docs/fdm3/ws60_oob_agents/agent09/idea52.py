import common as C, h9, s3
E = {'n': 52, 'idea': 'ws5r extrema alone under the idea-47 ws30r gate (the extremum line one step faster than ws10r)',
     'lines': ['ws5r', 'ws30r'],
     'extremum_rule': 'stretch on ws5r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'a ws5r trough known at k, ws30r[k] > 50, ws30r side age <= 240 min, 2h-lookback ws30r start trough <= 35 -> over77; peaks mirror it (>= 65) -> under23. Base: every ws5r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.90 on both tables AND events_predicted >= 14 of 17 on both tables (idea 47 with ws10r: 0.900 / 0.900, 14 / 14)', 'script': 'agent09/idea52.py'}
LN = ('ws5r',)
f = lambda d: C.preds(C.ext2(d, None, LN), s3.g47(d), d)
b = lambda d: C.preds(C.ext2(d, None, LN))
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.90 and o[k][0]['events_predicted'] >= 14 for k in ('1min', '3min')))
    s3.show_ev('i52', f)
