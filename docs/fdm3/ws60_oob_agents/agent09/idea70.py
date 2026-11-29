import common as C, h9, s3, idea62, numpy as np
E = {'n': 70, 'idea': 'ws30r itself past the oob line since its 50 cross: in idea 63, a trough row also needs ws30r to have been > 77 at some row from its cross over 50 up to k; a peak row needs ws30r < 23 at some row since its cross under 50',
     'lines': ['ws3r', 'ws10r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r and ws10r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'idea 63 (ws30r[k] > 50, side age at k in (60, 240] min, 2h-lookback ws30r start trough <= 35, ws10r trough or ws3r trough agreeing with the last ws10r extremum) AND max of ws30r from its cross over 50 to k > 77 -> over77; peaks mirror it (min of ws30r since its cross under 50 < 23) -> under23. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.95 on both tables AND events_predicted >= 15 of 17 on both tables AND median lead >= 221 min on both tables', 'script': 'agent09/idea70.py'}
def past(d):
    x = d['ws30r']; age, s = h9.side_age(x)
    hi = np.zeros(len(x), bool); lo = np.zeros(len(x), bool)
    for i in range(len(x)):
        if age[i] == 0:
            hi[i] = x[i] > 77; lo[i] = x[i] < 23
        else:
            hi[i] = hi[i - 1] or x[i] > 77; lo[i] = lo[i - 1] or x[i] < 23
    return lambda z, dd=None: hi[z['k']] if z['ext'] == 'trough' else lo[z['k']]
def f(d):
    g = C.both_and(C.both_and(s3.g47(d), idea62.gmin(d)), past(d))
    return s3.agree_mk(d, ('ws3r', 'ws10r'), g)
b = lambda d: C.preds(C.ext2(d, None, ('ws3r', 'ws10r')))
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.95 and o[k][0]['events_predicted'] >= 15 and o[k][0]['median_lead_min'] >= 221 for k in ('1min', '3min')))
    s3.show_ev('i70', f)
