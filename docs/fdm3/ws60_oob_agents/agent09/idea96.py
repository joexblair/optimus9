import common as C, h9, s3, s4, idea68, idea87, idea89
E = {'n': 96, 'idea': 'the seam-step block on ws15r as well: in idea 89, a row is also blocked when the latest ws15r 15-min seam step is against the predicted kind by more than the median |ws15r seam step| (6.85 1min / 7.07 3min). Steering read before the yes_if: the one idea-89 fail left (3min 09-30 17:33) has a ws15r seam step of 13.2 against over77; correct rows have a 25th percentile of -6.4 (1min) / -4.9 (3min)',
     'lines': ['ws3r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r, ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross. Seam step of a line = x[r1] - x[r1 - 1] at each own-TF seam, known at r1.',
     'condition': 'idea 89 AND latest ws15r seam step not against the kind by more than M15 = median |ws15r seam step| (6.85 / 7.07). Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.99 on both tables AND events_predicted >= 16 (1min) and >= 15 (3min) AND median lead >= 260 min on both tables', 'script': 'agent09/idea96.py'}
f = idea87.mk(idea89.f, 'ws15r')
b = idea68.b
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.99 and o[k][0]['median_lead_min'] >= 260 for k in ('1min', '3min')) and o['1min'][0]['events_predicted'] >= 16 and o['3min'][0]['events_predicted'] >= 15)
    s3.show_ev('i96', f)
