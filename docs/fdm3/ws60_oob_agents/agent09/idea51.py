import common as C, h9, s3
E = {'n': 51, 'idea': 'idea 47 with a depth per kind: the 2h-lookback ws30r start trough <= 35 for troughs (as 47), the start peak >= 75 for peaks (stricter, since the under23 predictions carry 5 of the 6 fails of idea 47)',
     'lines': ['ws10r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'a ws10r trough known at k, ws30r[k] > 50, ws30r side age <= 240 min, 2h-lookback ws30r start trough <= 35 -> over77; a ws10r peak known at k, ws30r[k] < 50, side age <= 240 min, 2h-lookback ws30r start peak >= 75 -> under23. Base: every ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.93 on both tables AND events_predicted >= 13 of 17 on both tables', 'script': 'agent09/idea51.py'}
f = lambda d: C.preds(C.ext2(d, None, ('ws10r',)), s3.g47(d, 35, 240, 25), d)
b = lambda d: C.preds(C.ext2(d, None, ('ws10r',)))
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.93 and o[k][0]['events_predicted'] >= 13 for k in ('1min', '3min')))
    s3.show_ev('i51', f)
