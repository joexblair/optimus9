import common as C, h9, s3, s4, idea68, data as D
E = {'n': 78, 'idea': 'the seam jump on the gate line: in idea 68, the ws30r 50 cross that started the current ws30r side must fall on a ws30r seam jump row (a 30-min seam, hh:00 / hh:30, between the previous row read and the cross row); a side started by an off-seam drift across 50 opens no gate',
     'lines': ['ws3r', 'ws10r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r and ws10r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross. Seam row: data.seam_in_row(d, 30).',
     'condition': 'idea 68 (ws30r on the side at k, side age in (30, 240] min, deep 2h-lookback ws30r start <= 35 / >= 65, ws10r extremum or ws3r extremum agreeing with the last ws10r stretch extremum) AND the row where the current ws30r side began (its 50 cross) is a ws30r seam row. Trough -> over77, peak -> under23. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision > idea 68 (0.931 1min / 0.914 3min) on both tables AND events_predicted >= 15 of 17 on both tables', 'script': 'agent09/idea78.py'}
def f(d):
    age, s = h9.side_age(d['ws30r']); sr = D.seam_in_row(d, 30)
    return s4.filt(idea68.f(d), lambda k, kd: bool(sr[k - age[k]]))
b = idea68.b
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and o['1min'][0]['precision'] > 0.931 and o['3min'][0]['precision'] > 0.914 and all(o[k][0]['events_predicted'] >= 15 for k in ('1min', '3min')))
    s3.show_ev('i78', f)
