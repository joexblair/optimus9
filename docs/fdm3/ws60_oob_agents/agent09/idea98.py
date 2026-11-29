import common as C, h9, s3, s4, idea68, idea87, idea97
E = {'n': 98, 'idea': 'idea 97 (ws15r read on under23 rows only) with the idea-96 ws15r seam-step block: a row is also blocked when the latest ws15r 15-min seam step is against the predicted kind by more than the median |ws15r seam step| (6.85 1min / 7.07 3min). The idea-97 fails are over77 rows (09-29 08:24 on both tables, 09-30 17:33 on 3min); 96 removed 17:33',
     'lines': ['ws3r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r, ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross. Seam step of a line = x[r1] - x[r1 - 1] at each own-TF seam, known at r1. ws10r side age = minutes since ws10r last crossed 50.',
     'condition': 'idea 97 AND latest ws15r seam step not against the kind by more than M15 (6.85 / 7.07). Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.98 on both tables AND events_predicted >= 16 (1min) and >= 15 (3min) AND median lead >= 270 min on both tables', 'script': 'agent09/idea98.py'}
f = idea87.mk(idea97.f, 'ws15r')
b = idea68.b
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.98 and o[k][0]['median_lead_min'] >= 270 for k in ('1min', '3min')) and o['1min'][0]['events_predicted'] >= 16 and o['3min'][0]['events_predicted'] >= 15)
    s3.show_ev('i98', f)
