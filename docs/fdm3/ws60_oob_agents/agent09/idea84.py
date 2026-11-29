import common as C, h9, s3, s4, idea68, idea82
E = {'n': 84, 'idea': 'no 240 min bound: idea 81 (ws15r same-kind agreement on both kinds) with the ws30r side age upper bound removed (age > 30 min only); does the ws15r agreement do the work the 240 bound did in idea 33',
     'lines': ['ws3r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r, ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'ws30r on the side at k, side age at k > 30 min (no upper bound), deep 2h-lookback ws30r start <= 35 / >= 65; rows = ws10r extrema and ws3r extrema agreeing with the last ws10r stretch extremum; every row also needs the last ws15r stretch extremum to be the same kind. Trough -> over77, peak -> under23. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.95 on both tables AND events_predicted >= 16 (1min) and >= 15 (3min) AND median lead >= 260 min on both tables', 'script': 'agent09/idea84.py'}
f = idea82.mk(35, 30, None)
b = idea68.b
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.95 and o[k][0]['median_lead_min'] >= 260 for k in ('1min', '3min')) and o['1min'][0]['events_predicted'] >= 16 and o['3min'][0]['events_predicted'] >= 15)
    s3.show_ev('i84', f)
