import common as C, h9
E = {'n': 5, 'idea': 'ws30r with the 2 hour lookback extremum, keeping only NEW extrema (a jag that finds the same extremum row again makes no prediction), predicts better than every stretch extremum',
     'lines': ['ws30r'],
     'extremum_rule': 'lookback: at each ws30r cross back over 50 (row k), trough = min of ws30r over rows [k-2h, k]; known at k. Peak mirrors it at each cross back under 50. A trough whose row equals the previous trough row (same extremum found again) is dropped; same for peaks.',
     'condition': 'every new 2h-lookback trough -> over77, every new peak -> under23. Base: every ws30r stretch trough / peak (one per stretch, known at the cross back over / under 50).',
     'yes_if': C.YES_STD, 'script': 'agent09/idea05.py'}
def f(d):
    out = []
    for kind in ('trough', 'peak'):
        last = None
        for z in h9.ext_lookback(d['ws30r'], kind, d['L2h']):
            if z['e'] != last:
                out.append((z['k'], 'over77' if kind == 'trough' else 'under23'))
            last = z['e']
    return out
b = lambda d: C.preds(h9.both(h9.ext_stretch, d['ws30r']))
C.go(E, f, b)
