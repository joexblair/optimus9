import common as C, h9, s3, idea68
E = {'n': 75, 'idea': 'a faster line agrees with the ws10r row: in idea 73, a ws10r row also needs the last ws5r stretch extremum known at or before k to be the same kind (ws3r rows keep their ws10r agreement). Steering read before the yes_if: at the 3min fail 09-30 17:33 (a ws10r trough of 48) the last ws5r and ws3r extrema are peaks',
     'lines': ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r, ws5r, ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'ws30r on the side at k, side age at k in (30, 240] min, deep 2h-lookback ws30r start (<= 35 / >= 65), AND (a ws10r trough known at k with the last ws5r stretch extremum a trough, OR a ws3r trough known at k with the last ws10r stretch extremum a trough) -> over77; peaks mirror it and also need the last ws15r stretch extremum to be a peak -> under23. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.93 on both tables AND events_predicted >= 15 of 17 on both tables AND median lead >= 260 min on both tables', 'script': 'agent09/idea75.py'}
def f(d):
    import idea73
    X5 = h9.both(h9.ext_stretch, d['ws5r'])
    P = set(idea73.f(d)); Z = {(z['k'], z['kind']): z['line'] for z in C.ext2(d, None, ('ws3r', 'ws10r'))}
    R10 = {(z['k'], z['kind']) for z in C.ext2(d, None, ('ws10r',))}
    R3 = {(z['k'], z['kind']) for z in C.ext2(d, None, ('ws3r',))}
    out = []
    for k, kind in P:
        ok3 = (k, kind) in R3   # a ws3r row (already passed its ws10r agreement in idea 73)
        ok10 = False
        if (k, kind) in R10:
            q = h9.last_ext_before(X5, k)
            ok10 = q is not None and q['ext'] == ('trough' if kind == 'over77' else 'peak')
        if ok3 or ok10:
            out.append((k, kind))
    return out
b = idea68.b
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.93 and o[k][0]['events_predicted'] >= 15 and o[k][0]['median_lead_min'] >= 260 for k in ('1min', '3min')))
    s3.show_ev('i75', f)
