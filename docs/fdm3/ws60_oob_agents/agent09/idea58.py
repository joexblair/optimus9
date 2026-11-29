import common as C, h9, s3
E = {'n': 58, 'idea': 'depth of multiple lines last extremum, no ws30r side gate: a ws10r extremum predicts when at least 3 of the other 4 lines (ws3r, ws5r, ws15r, ws30r) have their last 2h-lookback extremum of the same kind and deep (trough <= 25 / peak >= 75)',
     'lines': ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'ws10r: stretch (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it). Other lines: 2h-lookback extremum at each 50 cross (trough = min over the 2h up to the cross over 50, known at the cross; peak mirrors it); the last one known at or before k is read.',
     'condition': 'a ws10r trough known at k AND >= 3 of (ws3r, ws5r, ws15r, ws30r) have a last 2h-lookback extremum that is a trough <= 25 -> over77; peaks mirror it (>= 75) -> under23. Base: every ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.85 on both tables AND events_predicted >= 13 of 17 on both tables', 'script': 'agent09/idea58.py'}
def f(d):
    X = s3.last_kinds(d, ('ws3r', 'ws5r', 'ws15r', 'ws30r'))
    return C.preds(C.ext2(d, None, ('ws10r',)), lambda z, dd=None: s3.count_deep(X, z, 25) >= 3, d)
b = lambda d: C.preds(C.ext2(d, None, ('ws10r',)))
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.85 and o[k][0]['events_predicted'] >= 13 for k in ('1min', '3min')))
    s3.show_ev('i58', f)
