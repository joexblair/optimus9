import common as C, h9
E = {'n': 43, 'idea': 'a rolling 2h read instead of the anchored one: a ws10r / ws15r trough predicts over77 when ws30r[k] > 50 and ws30r was <= 35 somewhere in the 2 hours up to k (min of ws30r over the 2h lookback at k); peaks mirror it; no side-age bound',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it). ws30r read at k: its value and its min / max over the 2h lookback rows [k-2h, k].',
     'condition': 'a ws10r or ws15r trough known at k, ws30r[k] > 50 and min(ws30r over the 2h up to k) <= 35 -> over77; a peak known at k, ws30r[k] < 50 and max(ws30r over the 2h up to k) >= 65 -> under23. Base: every ws10r and ws15r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.889 (1min) / 0.877 (3min) AND events_predicted >= 14 of 17 on both tables (idea 32)', 'script': 'agent09/idea43.py'}
def f(d):
    w = d['ws30r']; L = d['L2h']; mn = h9.roll(w, L + 1, 'min'); mx = h9.roll(w, L + 1, 'max')
    keep = lambda z, dd=None: (w[z['k']] > 50 and mn[z['k']] <= 35) if z['ext'] == 'trough' else (w[z['k']] < 50 and mx[z['k']] >= 65)
    return C.preds(C.ext2(d), keep, d)
b = lambda d: C.preds(C.ext2(d))
C.go(E, f, b, lambda o: C.yes_std(o) and o['1min'][0]['precision'] >= 0.889 and o['3min'][0]['precision'] >= 0.877 and all(o[k][0]['events_predicted'] >= 14 for k in ('1min', '3min')))
