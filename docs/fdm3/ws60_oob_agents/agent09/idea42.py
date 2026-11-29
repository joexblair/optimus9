import common as C, h9
E = {'n': 42, 'idea': 'two extrema of one line: idea 32 plus the ws30r 2h-lookback extremum BEFORE the start extremum must be deep on the other side (a ws30r peak >= 65 before the start trough <= 35, a full ws30r swing); peaks mirror it',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r and ws15r for the predicting extremum; ws30r 2h-lookback extrema: at each cross over 50 the trough = min over the 2h up to the cross; at each cross under 50 the peak = max over the 2h up to the cross; each known at its cross.',
     'condition': 'idea 32 (ws10r / ws15r trough known at k, ws30r[k] > 50, ws30r side age <= 240 min, 2h-lookback ws30r start trough <= 35) AND the ws30r 2h-lookback peak just before that start trough >= 65 -> over77; peaks mirror it (start peak >= 65 and the trough before it <= 35) -> under23. Base: every ws10r and ws15r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.90 on both tables AND events_predicted >= 13 of 17 on both tables', 'script': 'agent09/idea42.py'}
def f(d):
    fn = lambda x, kind: h9.ext_lookback(x, kind, d['L2h'])
    g = C.gate30(d, 10 ** 9, 240, 35, ext_fn=fn); X = h9.both(fn, d['ws30r'])
    pos = {id(z): i for i, z in enumerate(X)}
    def swing(z, dd=None):
        q = h9.last_ext_before(X, z['k'])
        if q is None: return False
        i = pos[id(q)]
        if i == 0: return False
        p = X[i - 1]
        return (p['ext'] == 'peak' and p['v'] >= 65) if z['ext'] == 'trough' else (p['ext'] == 'trough' and p['v'] <= 35)
    return C.preds(C.ext2(d), C.both_and(g, swing), d)
b = lambda d: C.preds(C.ext2(d))
C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.90 and o[k][0]['events_predicted'] >= 13 for k in ('1min', '3min')))
