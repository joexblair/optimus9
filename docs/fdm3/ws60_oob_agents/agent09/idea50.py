import common as C, h9
E = {'n': 50, 'idea': 'x-axis position of the ws30r start extremum: in the idea-47 gate (ws10r extrema), the ws30r 2h-lookback start trough must sit within 60 min (half the 2h lookback) before its cross over 50 (a ws30r climb from the trough to 50 in <= 60 min); peaks mirror it',
     'lines': ['ws10r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross (row e30), known at the cross (row c30).',
     'condition': 'idea 47 (ws10r trough known at k, ws30r[k] > 50, ws30r side age <= 240 min, 2h-lookback ws30r start trough <= 35) AND c30 - e30 <= 60 min -> over77; peaks mirror it -> under23. The 60 min is part of this idea (half the 2h lookback). Base: every ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.92 on both tables AND events_predicted >= 13 of 17 on both tables', 'script': 'agent09/idea50.py'}
def mk(fast):
    def f(d):
        fn = lambda x, kind: h9.ext_lookback(x, kind, d['L2h']); m = h9.STEP_MIN[d['k']]
        g = C.gate30(d, 10 ** 9, 240, 35, ext_fn=fn); X = h9.both(fn, d['ws30r'])
        def climb(z, dd=None):
            q = h9.last_ext_before(X, z['k'])
            return q is not None and (((q['k'] - q['e']) * m <= 60) == fast)
        return C.preds(C.ext2(d, None, ('ws10r',)), C.both_and(g, climb), d)
    return f
b = lambda d: C.preds(C.ext2(d, None, ('ws10r',)))
if __name__ == '__main__':
    C.go(E, mk(True), b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.92 and o[k][0]['events_predicted'] >= 13 for k in ('1min', '3min')))
    print('complement (climb > 60 min), for the learned line:')
    h9.run('c50', mk(False), b)
