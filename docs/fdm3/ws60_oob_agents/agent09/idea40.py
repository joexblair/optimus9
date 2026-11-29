import common as C, h9
E = {'n': 40, 'idea': 'replace the fixed 240 min bound of idea 32 by a line read: the ws30r-side gate closes at the first 2h-lookback ws15r extremum of the OTHER kind that is deep (a ws15r peak >= 65 closes an over77 gate, a ws15r trough <= 35 closes an under23 gate), known after the ws30r side began',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r and ws15r for the predicting extremum; ws30r and ws15r 2h-lookback extrema: at each cross over 50 the trough = min over the 2h up to the cross, known at the cross; peak mirrors it at each cross under 50.',
     'condition': 'a ws10r or ws15r trough known at k, ws30r[k] > 50, 2h-lookback ws30r start trough <= 35, no side-age bound, AND no 2h-lookback ws15r peak >= 65 known in (ws30r side start, k] -> over77; peaks mirror it -> under23. Base: every ws10r and ws15r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.889 (1min) / 0.877 (3min) AND events_predicted >= 14 of 17 on both tables (idea 32)', 'script': 'agent09/idea40.py'}
def f(d):
    fn = lambda x, kind: h9.ext_lookback(x, kind, d['L2h'])
    g = C.gate30(d, 10 ** 9, None, 35, ext_fn=fn); X15 = h9.both(fn, d['ws15r']); age, s = h9.side_age(d['ws30r'])
    pk = [z['k'] for z in X15 if z['ext'] == 'peak' and z['v'] >= 65]; tr = [z['k'] for z in X15 if z['ext'] == 'trough' and z['v'] <= 35]
    import numpy as np
    pk, tr = np.array(pk), np.array(tr)
    def open_(z, dd=None):
        k = z['k']; s0 = k - age[k]; A = pk if z['ext'] == 'trough' else tr
        return not ((A > s0) & (A <= k)).any()
    return C.preds(C.ext2(d), C.both_and(g, open_), d)
b = lambda d: C.preds(C.ext2(d))
C.go(E, f, b, lambda o: C.yes_std(o) and o['1min'][0]['precision'] >= 0.889 and o['3min'][0]['precision'] >= 0.877 and all(o[k][0]['events_predicted'] >= 14 for k in ('1min', '3min')))
