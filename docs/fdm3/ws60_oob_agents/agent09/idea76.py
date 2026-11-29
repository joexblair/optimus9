import common as C, h9, s3, s4, idea68
E = {'n': 76, 'idea': 'the seam jump (HIS 1129): idea 68 plus the ws30r post-seam direction - a row counts only when the latest ws30r post-seam move known at k (ws30r 10 min after its own 30-min seam minus ws30r at the first row after that seam) points the predicted way (up for over77, down for under23)',
     'lines': ['ws3r', 'ws10r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r and ws10r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross. ws30r post-seam move: x[r_end] - x[r1], r1 = first row read after a ws30r seam (hh:00 / hh:30), r_end = last row read <= seam + 10 min, known at r_end.',
     'condition': 'idea 68 (ws30r on the side at k, side age in (30, 240] min, deep 2h-lookback ws30r start <= 35 / >= 65, ws10r extremum or ws3r extremum agreeing with the last ws10r stretch extremum) AND the latest ws30r post-seam move known at k > 0 for over77 / < 0 for under23. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision > idea 68 (0.931 1min / 0.914 3min) on both tables AND events_predicted >= 15 of 17 on both tables', 'script': 'agent09/idea76.py'}
def f(d):
    S, Z, R = s4.intent_at(d, 'ws30r')
    return s4.filt(idea68.f(d), lambda k, kd: S[k] == s4.kind_sign(kd))
b = idea68.b
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and o['1min'][0]['precision'] > 0.931 and o['3min'][0]['precision'] > 0.914 and all(o[k][0]['events_predicted'] >= 15 for k in ('1min', '3min')))
    s3.show_ev('i76', f)
