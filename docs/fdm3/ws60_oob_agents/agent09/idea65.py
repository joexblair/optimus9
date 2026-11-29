import common as C, h9, s3, idea64
E = {'n': 65, 'idea': 'idea 63 with ws5r in place of ws3r: ws10r extrema plus ws5r extrema that agree with the last ws10r extremum, ws30r side age 60..240 min, deep 2h-lookback ws30r start',
     'lines': ['ws5r', 'ws10r', 'ws30r'],
     'extremum_rule': 'stretch on ws5r and ws10r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'ws30r[k] > 50, ws30r side age at k in (60, 240] min, 2h-lookback ws30r start trough <= 35, AND (a ws10r trough known at k, OR a ws5r trough known at k with the last ws10r stretch extremum a trough) -> over77; peaks mirror it -> under23. Base: every ws5r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.93 on both tables AND events_predicted >= 16 of 17 on both tables AND median lead > 236 min (1min) / 235.5 min (3min) (idea 63)', 'script': 'agent09/idea65.py'}
f = idea64.mk(('ws5r', 'ws10r'))
b = lambda d: C.preds(C.ext2(d, None, ('ws5r', 'ws10r')))
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.93 and o[k][0]['events_predicted'] >= 16 for k in ('1min', '3min')) and o['1min'][0]['median_lead_min'] > 236 and o['3min'][0]['median_lead_min'] > 235.5)
    s3.show_ev('i65', f)
