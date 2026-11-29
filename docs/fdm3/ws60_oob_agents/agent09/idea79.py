import common as C, h9, s3, s4, idea68
E = {'n': 79, 'idea': 'the seam jump on ws15r, on peaks only: in idea 68, an under23 row also needs the latest ws15r post-seam move known at k (ws15r 10 min after its own 15-min seam minus ws15r at the first row after the seam) to be down; troughs as 68. Idea 73 read the ws15r last stretch extremum instead. Steering read before the yes_if: 6 of the 7 idea-68 fails on 1min are under23 rows (also read in sitting 3)',
     'lines': ['ws3r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r and ws10r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross. ws15r post-seam move x[r_end] - x[r1] (r1 = first row read after a 15-min seam, r_end = last row read <= seam + 10 min), known at r_end.',
     'condition': 'idea 68 (ws30r on the side at k, side age in (30, 240] min, deep 2h-lookback ws30r start <= 35 / >= 65, ws10r extremum or ws3r extremum agreeing with the last ws10r stretch extremum); an under23 row also needs the latest ws15r post-seam move < 0; over77 rows as 68. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.95 on both tables AND events_predicted >= 15 of 17 on both tables AND median lead >= 260 min on both tables', 'script': 'agent09/idea79.py'}
def f(d):
    S, Z, R = s4.intent_at(d, 'ws15r')
    return s4.filt(idea68.f(d), lambda k, kd: kd == 'over77' or S[k] < 0)
b = idea68.b
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.95 and o[k][0]['events_predicted'] >= 15 and o[k][0]['median_lead_min'] >= 260 for k in ('1min', '3min')))
    s3.show_ev('i79', f)
