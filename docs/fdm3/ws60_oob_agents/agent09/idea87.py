import common as C, h9, s3, s4, idea68, idea82, numpy as np, data as D
E = {'n': 87, 'idea': 'the seam jump on the gate line, read as the jump itself: in idea 82, a row is blocked when the latest ws30r seam step (ws30r at the first row after a 30-min seam minus the row before it) is AGAINST the predicted kind by more than the median absolute ws30r seam step on that table (6.25 1min / 6.32 3min, measured over every ws30r seam in the window). Steering read before the yes_if: the 1min idea-82 fails at 09-30 22:17, 22:19 and 10-01 11:02 carry a ws30r seam step of 12.1, 12.1 and 7.9 against the kind; correct rows have a median of +5.9 toward the kind',
     'lines': ['ws3r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r, ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross. ws30r seam step = x[r1] - x[r1 - 1] at each 30-min seam (hh:00 / hh:30), known at r1.',
     'condition': 'idea 82 (ws30r on the side at k, side age in (30, 240] min, 2h-lookback ws30r start trough <= 35 / start peak >= 60, ws10r rows and ws3r rows agreeing with the last ws10r stretch extremum, last ws15r stretch extremum the same kind) AND NOT (latest ws30r seam step known at k < -M for over77 / > +M for under23), M = median |ws30r seam step| over the window (6.25 1min, 6.32 3min). Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.95 on both tables AND events_predicted >= 16 (1min) and >= 15 (3min) AND median lead >= 260 min on both tables', 'script': 'agent09/idea87.py'}
def med_step(d, line='ws30r'):
    sr = np.flatnonzero(D.seam_in_row(d, s4.TF[line])); sr = sr[d['in_window'][sr]]
    return float(np.median(np.abs(d[line][sr] - d[line][sr - 1])))
def mk(base_f, line='ws30r'):
    def f(d):
        J = s4.jump_at(d, line); M = med_step(d, line)
        return s4.filt(base_f(d), lambda k, kd: J[k] * s4.kind_sign(kd) >= -M)
    return f
f = mk(idea82.f)
b = idea68.b
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.95 and o[k][0]['median_lead_min'] >= 260 for k in ('1min', '3min')) and o['1min'][0]['events_predicted'] >= 16 and o['3min'][0]['events_predicted'] >= 15)
    s3.show_ev('i87', f)
