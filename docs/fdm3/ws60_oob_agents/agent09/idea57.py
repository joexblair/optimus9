import common as C, h9, s3
E = {'n': 57, 'idea': 'two-line agreement without depth: idea 47 (ws10r extrema, ws30r gate) plus the last ws15r stretch extremum known at or before k must be the SAME kind (a trough for over77, a peak for under23), any depth',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'idea 47 (ws10r trough known at k, ws30r[k] > 50, ws30r side age <= 240 min, 2h-lookback ws30r start trough <= 35) AND the last ws15r stretch extremum known at or before k is a trough -> over77; peaks mirror it -> under23. Base: every ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.93 on both tables AND events_predicted >= 13 of 17 on both tables', 'script': 'agent09/idea57.py'}
def f(d):
    g = s3.g47(d); X15 = h9.both(h9.ext_stretch, d['ws15r'])
    def agree(z, dd=None):
        q = h9.last_ext_before(X15, z['k'])
        return q is not None and q['ext'] == z['ext']
    return C.preds(C.ext2(d, None, ('ws10r',)), C.both_and(g, agree), d)
b = lambda d: C.preds(C.ext2(d, None, ('ws10r',)))
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.93 and o[k][0]['events_predicted'] >= 13 for k in ('1min', '3min')))
    s3.show_ev('i57', f)
