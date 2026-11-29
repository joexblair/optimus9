import common as C, h9, s3, s4, numpy as np
E = {'n': 88, 'idea': 'ws30r alone, its deep start extremum confirmed by holding the side: the 2h-lookback ws30r trough found at its cross over 50 predicts over77 at the first row where ws30r has stayed above 50 for more than 30 min (the idea-68 minimum age); peaks mirror it. One prediction per ws30r side. Idea 60 predicted at the cross row itself (jags)',
     'lines': ['ws30r'],
     'extremum_rule': 'ws30r start extremum = min (trough) / max (peak) of ws30r over the 2h lookback up to its cross over / under 50; KNOWN at the first row whose ws30r side age is > 30 min (ws30r has not crossed back over 50 in between).',
     'condition': 'trough <= 35 -> over77; peak >= 65 -> under23; one prediction per ws30r side, at the row the side age first exceeds 30 min. Base: the same row for every ws30r side (any start depth).',
     'yes_if': C.YES_STD.replace('>= 10 predictions', '>= 10 predictions') + '; AND precision >= 0.85 on both tables AND events_predicted >= 12 of 17 on both tables AND median lead >= 260 min on both tables', 'script': 'agent09/idea88.py'}
def rows(d, lo=30, deep=35):
    x = d['ws30r']; runs, s = h9.side_runs(x); m = h9.STEP_MIN[d['k']]; L = d['L2h']; out = []
    for j, (a, b, sd) in enumerate(runs):
        if j == 0:
            continue
        r = a + lo // m + 1
        if r >= b or r >= len(x):
            continue
        seg = x[max(0, a - L):a + 1]
        if sd == 1:
            v = seg.min(); ok = deep is None or v <= deep; kd = 'over77'
        else:
            v = seg.max(); ok = deep is None or v >= 100 - deep; kd = 'under23'
        if ok:
            out.append((r, kd))
    return out
f = lambda d: rows(d)
b = lambda d: rows(d, deep=None)
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.85 and o[k][0]['median_lead_min'] >= 260 and o[k][0]['events_predicted'] >= 12 for k in ('1min', '3min')))
    s3.show_ev('i88', f)
