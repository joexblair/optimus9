import common as C, h9, s3, s4, idea68
E = {'n': 77, 'idea': 'the seam jump (HIS 1129) as the rule for when a ws10r extremum is known: in idea 68, a ws10r trough is known at the first ws10r seam inside its below-50 stretch whose post-seam move is up (ws10r 10 min after the seam minus ws10r at the first row after it > 0), instead of at the cross back over 50; peaks mirror it',
     'lines': ['ws3r', 'ws10r', 'ws30r'],
     'extremum_rule': 'ws10r: inside each below-50 stretch, the trough (min of the stretch up to the known row) is known at the r_end row (last row read <= seam + 10 min) of the first ws10r seam (every 10 min) after the stretch starts whose post-seam move x[r_end] - x[r1] > 0; none before the cross back over 50 -> known at the cross. Peaks mirror it (move < 0). ws3r: stretch (known at the cross back over 50). ws30r start extremum = min / max over the 2h lookback at its 50 cross.',
     'condition': 'idea 68 gate (ws30r on the side at k, side age in (30, 240] min, deep 2h-lookback ws30r start <= 35 / >= 65); rows = seam-known ws10r extrema, and ws3r stretch extrema whose kind matches the last seam-known ws10r extremum. Trough -> over77, peak -> under23. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.92 on both tables AND events_predicted >= 15 of 17 on both tables AND median lead > idea 68 (275 min 1min / 270 min 3min)', 'script': 'agent09/idea77.py'}
def f(d):
    fs = s4.ext_seam(d, 'ws10r')
    return s4.mk_agree(d, s4.gate68(d), fns={'ws10r': fs}, helper_fn=fs)
b = idea68.b
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.92 and o[k][0]['events_predicted'] >= 15 for k in ('1min', '3min')) and o['1min'][0]['median_lead_min'] > 275 and o['3min'][0]['median_lead_min'] > 270)
    s3.show_ev('i77', f)
