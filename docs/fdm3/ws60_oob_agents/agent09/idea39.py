import common as C, h9
E = {'n': 39, 'idea': 'idea 32 with the gate opened EARLIER: also while ws30r is still below 50 once its trough is known by a 10-point rebound and the ws30r 2h-lookback min is <= 35 (before ws30r crosses over 50); peaks mirror it',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it). ws30r: (A) at its cross over 50 the trough = min over the 2h lookback, known at the cross; (B) inside a below-50 stretch the trough is known at the first row where ws30r >= its running min + 10. Peaks mirror both.',
     'condition': 'a ws10r or ws15r trough known at k AND either (A) idea 32: ws30r[k] > 50, side age <= 240 min, 2h-lookback ws30r start trough <= 35, or (B) ws30r[k] <= 50, the ws30r trough of this stretch known by the 10-point rebound at or before k, and min of ws30r over the 2h up to k <= 35 -> over77; peaks mirror it -> under23. Base: every ws10r and ws15r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.85 on both tables AND events_predicted >= 14 of 17 AND median lead > 278 min (1min) / 277.5 min (3min), idea 32', 'script': 'agent09/idea39.py'}
def f(d):
    g = C.gate30(d, 10 ** 9, 240, 35, ext_fn=lambda x, kind: h9.ext_lookback(x, kind, d['L2h'])); r = C.rebound_open(d, 10, 35)
    keep = lambda z, dd=None: g(z) or r[z['k']] == (1 if z['ext'] == 'trough' else -1)
    return C.preds(C.ext2(d), keep, d)
b = lambda d: C.preds(C.ext2(d))
C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.85 and o[k][0]['events_predicted'] >= 14 for k in ('1min', '3min')) and (o['1min'][0]['median_lead_min'] or 0) > 278 and (o['3min'][0]['median_lead_min'] or 0) > 277.5)
