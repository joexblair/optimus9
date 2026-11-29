import common as C, h9
E = {'n': 49, 'idea': 'ws10r extrema alone (idea 47) with the ws15r depth on PEAKS only (idea 45 rule): troughs keep the ws30r gate alone, an under23 also needs the last ws15r 2h-lookback extremum to be a peak >= 65',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws15r and ws30r 2h-lookback extrema: at each cross over 50 the trough = min over the 2h up to the cross, known at the cross; peak mirrors it.',
     'condition': 'troughs: a ws10r trough known at k, ws30r[k] > 50, ws30r side age <= 240 min, 2h-lookback ws30r start trough <= 35 -> over77. Peaks: mirrored (ws30r[k] < 50, age <= 240, start peak >= 65) AND the last ws15r 2h-lookback extremum known at or before k is a peak >= 65 -> under23. Base: every ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.92 on both tables AND events_predicted >= 13 of 17 on both tables', 'script': 'agent09/idea49.py'}
def f(d):
    fn = lambda x, kind: h9.ext_lookback(x, kind, d['L2h'])
    g = C.gate30(d, 10 ** 9, 240, 35, ext_fn=fn); X15 = h9.both(fn, d['ws15r'])
    def deep15(z, dd=None):
        if z['ext'] == 'trough': return True
        q = h9.last_ext_before(X15, z['k'])
        return q is not None and q['ext'] == 'peak' and q['v'] >= 65
    return C.preds(C.ext2(d, None, ('ws10r',)), C.both_and(g, deep15), d)
b = lambda d: C.preds(C.ext2(d, None, ('ws10r',)))
C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.92 and o[k][0]['events_predicted'] >= 13 for k in ('1min', '3min')))
