import common as C, h9, s3
E = {'n': 54, 'idea': 'x-axis position: the 240 min bound of idea 47 read from the ROW OF the ws30r start extremum (e30) instead of the ws30r 50-cross row: a ws10r extremum counts while it is known <= 240 min (2 x the 2h lookback) after the ws30r start extremum',
     'lines': ['ws10r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross (row e30), known at the cross.',
     'condition': 'a ws10r trough known at k, ws30r[k] > 50 (same side since its cross over 50), the 2h-lookback ws30r start trough <= 35, and (k - e30) <= 240 min -> over77; peaks mirror it (>= 65) -> under23. Base: every ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.92 on both tables AND events_predicted >= 13 of 17 on both tables', 'script': 'agent09/idea54.py'}
def mk(B):
    def f(d):
        m = h9.STEP_MIN[d['k']]; g = s3.g47(d, 35, None); X = h9.both(s3.L2(d), d['ws30r'])
        def pos(z, dd=None):
            q = h9.last_ext_before(X, z['k'])
            return q is not None and (z['k'] - q['e']) * m <= B
        return C.preds(C.ext2(d, None, ('ws10r',)), C.both_and(g, pos), d)
    return f
b = lambda d: C.preds(C.ext2(d, None, ('ws10r',)))
if __name__ == '__main__':
    C.go(E, mk(240), b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.92 and o[k][0]['events_predicted'] >= 13 for k in ('1min', '3min')))
    s3.show_ev('i54', mk(240))
