import common as C, h9
E = {'n': 36, 'idea': 'x-axis position between lines: in the idea-32 gate, a ws10r / ws15r trough counts only when it sits to the RIGHT of the ws30r 2h-lookback trough that started the side (its row is later than the ws30r trough row); peaks mirror it',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r and ws15r (trough = min of its below-50 stretch at row e, known at the cross back over 50); ws30r trough at its cross over 50 = min of ws30r over the 2h lookback up to that cross (row e30), known at the cross; peak mirrors it.',
     'condition': 'idea 32 (ws10r / ws15r trough known at k, ws30r[k] > 50, side age <= 240 min, 2h-lookback ws30r start trough <= 35) AND the ws10r / ws15r trough row e > e30 -> over77; peaks mirror it (peak row after the ws30r 2h-lookback peak row) -> under23. Base: every ws10r and ws15r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.90 on both tables AND events_predicted >= 13 of 17 on both tables', 'script': 'agent09/idea36.py'}
def f(d):
    fn = lambda x, kind: h9.ext_lookback(x, kind, d['L2h'])
    g = C.gate30(d, 10 ** 9, 240, 35, ext_fn=fn); X = h9.both(fn, d['ws30r'])
    def right(z, dd=None):
        q = h9.last_ext_before(X, z['k'])
        return q is not None and z['e'] > q['e']
    return C.preds(C.ext2(d), C.both_and(g, right), d)
b = lambda d: C.preds(C.ext2(d))
C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.90 and o[k][0]['events_predicted'] >= 13 for k in ('1min', '3min')))
