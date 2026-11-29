import common as C, h9
E = {'n': 35, 'idea': 'idea 32 plus the deep ws30r start extremum itself as a prediction: the 2h-lookback ws30r trough <= 35, known at the ws30r cross over 50, predicts over77 from that row (before any ws10r / ws15r extremum)',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r and ws15r; ws30r trough at its cross over 50 = min of ws30r over the 2h lookback up to that cross, known at the cross; peak mirrors it.',
     'condition': 'idea 32 predictions (ws10r / ws15r trough known at k, ws30r[k] > 50, side age <= 240 min, 2h-lookback ws30r start trough <= 35 -> over77; peaks mirror it) PLUS every 2h-lookback ws30r trough <= 35 at its cross over 50 -> over77 at the cross row, every 2h-lookback ws30r peak >= 65 at its cross under 50 -> under23. Base: every ws10r and ws15r stretch extremum plus every ws30r 2h-lookback extremum.',
     'yes_if': C.YES_STD + '; AND precision >= 0.85 on both tables AND events_predicted >= 14 of 17 AND median lead > 278 min (1min) / 277.5 min (3min), idea 32', 'script': 'agent09/idea35.py'}
def w30(d):
    return [dict(z, line='ws30r') for z in h9.both(h9.ext_lookback, d['ws30r'], d['L2h'])]
def f(d):
    g = C.gate30(d, 10 ** 9, 240, 35, ext_fn=lambda x, kind: h9.ext_lookback(x, kind, d['L2h']))
    own = [(z['k'], z['kind']) for z in w30(d) if (z['ext'] == 'trough' and z['v'] <= 35) or (z['ext'] == 'peak' and z['v'] >= 65)]
    return C.preds(C.ext2(d), g, d) + own
b = lambda d: C.preds(C.ext2(d)) + [(z['k'], z['kind']) for z in w30(d)]
C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.85 and o[k][0]['events_predicted'] >= 14 for k in ('1min', '3min')) and (o['1min'][0]['median_lead_min'] or 0) > 278 and (o['3min'][0]['median_lead_min'] or 0) > 277.5)
