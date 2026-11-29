import common as C, h9, s3, s4, idea68, idea80, idea87, idea89
E = {'n': 97, 'idea': 'idea 89 with the ws15r read on PEAKS only (as idea 73): over77 rows need no ws15r agreement, under23 rows still need the last ws15r stretch extremum to be a peak; the seam-step block and the under23 helper-age rule stay. Idea 94 (no ws15r read) gave 09-30 13:00 a lead of 970 min from over77 rows that the ws15r agreement removes in 89',
     'lines': ['ws3r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r, ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross. ws30r seam step = x[r1] - x[r1 - 1] at each 30-min seam, known at r1. ws10r side age = minutes since ws10r last crossed 50.',
     'condition': 'ws30r on the side at k, side age in (30, 240] min, 2h-lookback ws30r start trough <= 35 / start peak >= 60; rows = ws10r extrema and ws3r extrema agreeing with the last ws10r stretch extremum; under23 rows also need the last ws15r stretch extremum to be a peak; latest ws30r seam step not against the kind by more than M (6.25 / 6.32); an under23 ws3r row needs ws10r side age <= 120 min. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.97 on both tables AND events_predicted >= 16 (1min) and >= 15 (3min) AND median lead > idea 89 (275 min 1min / 270 min 3min)', 'script': 'agent09/idea97.py'}
f = idea89.mk(idea87.mk(idea80.mk(40)))
b = idea68.b
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.97 for k in ('1min', '3min')) and o['1min'][0]['events_predicted'] >= 16 and o['3min'][0]['events_predicted'] >= 15 and o['1min'][0]['median_lead_min'] > 275 and o['3min'][0]['median_lead_min'] > 270)
    s3.show_ev('i97', f)
