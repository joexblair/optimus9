import common as C, h9, s3
E = {'n': 69, 'idea': 'jag-proof ws30r side age ("a new extremum for each peak and trough"): in idea 63 the side age is counted from the FIRST ws30r 50 cross that found the same 2h-lookback start extremum, so a jag re-cross that finds the same extremum does not restart the age; window (60, 240] min',
     'lines': ['ws3r', 'ws10r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r and ws10r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at each 50 cross, known at the cross; crosses that find the same extremum row are one extremum, and its age starts at the first of them.',
     'condition': 'ws30r[k] > 50, the last ws30r 2h-lookback extremum is a trough <= 35, its jag-proof age at k in (60, 240] min, AND (a ws10r trough known at k, OR a ws3r trough known at k with the last ws10r stretch extremum a trough) -> over77; peaks mirror it -> under23. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.92 on both tables AND events_predicted >= 16 of 17 on both tables AND median lead > 236 min (1min) / 235.5 min (3min) (idea 63)', 'script': 'agent09/idea69.py'}
def mk(lo=60, hi=240, lines=('ws3r', 'ws10r')):
    return lambda d: s3.agree_mk(d, lines, s3.g_jp(d, 35, lo, hi))
f = mk()
b = lambda d: C.preds(C.ext2(d, None, ('ws3r', 'ws10r')))
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.92 and o[k][0]['events_predicted'] >= 16 for k in ('1min', '3min')) and o['1min'][0]['median_lead_min'] > 236 and o['3min'][0]['median_lead_min'] > 235.5)
    s3.show_ev('i69', f)
