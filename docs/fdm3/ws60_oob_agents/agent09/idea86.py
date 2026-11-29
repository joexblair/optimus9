import common as C, h9, s3, s4, idea85
E = {'n': 86, 'idea': 'decompose idea 81: ws10r rows ONLY (no ws3r rows), each needing the last ws15r stretch extremum to be the same kind, under the ws30r gate with side age (30, 240] min (idea 57 had no minimum age)',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'a ws10r trough known at k, ws30r[k] > 50, ws30r side age at k in (30, 240] min, 2h-lookback ws30r start trough <= 35, last ws15r stretch extremum a trough -> over77; peaks mirror it -> under23. Base: every ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.95 on both tables AND events_predicted >= 14 of 17 on both tables AND median lead >= 260 min on both tables', 'script': 'agent09/idea86.py'}
f = idea85.mk(('ws10r',))
b = lambda d: C.preds(C.ext2(d, None, ('ws10r',)))
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.95 and o[k][0]['median_lead_min'] >= 260 and o[k][0]['events_predicted'] >= 14 for k in ('1min', '3min')))
    s3.show_ev('i86', f)
