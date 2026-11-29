import common as C, h9
E = {'n': 46, 'idea': 'ws30r alone as a single line: each NEW deep ws30r extremum read through the 2h lookback predicts (trough <= 35 at its cross over 50 -> over77; peak >= 65 at its cross under 50 -> under23); a jag re-cross that finds the same extremum row again makes no prediction',
     'lines': ['ws30r'],
     'extremum_rule': 'ws30r 2h lookback: at each cross over 50 (row c) the trough = min of ws30r[c-2h .. c] at row e, known at c; peak mirrors it at each cross under 50. NEW = its row e differs from the row of every earlier extremum of the same kind.',
     'condition': 'a new ws30r 2h-lookback trough <= 35 known at k -> over77; a new peak >= 65 known at k -> under23. Base: every new ws30r 2h-lookback trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.80 on both tables AND events_predicted >= 10 of 17 on both tables', 'script': 'agent09/idea46.py'}
def new_ext(d):
    seen, out = set(), []
    for z in h9.both(h9.ext_lookback, d['ws30r'], d['L2h']):
        key = (z['ext'], z['e'])
        if key in seen: continue
        seen.add(key); out.append(z)
    return out
f = lambda d: [(z['k'], z['kind']) for z in new_ext(d) if (z['v'] <= 35 if z['ext'] == 'trough' else z['v'] >= 65)]
b = lambda d: [(z['k'], z['kind']) for z in new_ext(d)]
C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.80 and o[k][0]['events_predicted'] >= 10 for k in ('1min', '3min')))
