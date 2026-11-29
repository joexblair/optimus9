import common as C, h9, s3, idea68
E = {'n': 73, 'idea': 'idea 68 (ws30r side age 30..240 min, ws10r rows + ws3r rows agreeing with ws10r) with the idea-66 ws15r read on PEAKS only: an under23 row also needs the last ws15r stretch extremum to be a peak. Steering read before the yes_if: 6 of the 7 fails of 68 on 1min are under23 rows',
     'lines': ['ws3r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r, ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'idea 68 (ws30r[k] on the side, side age at k in (30, 240] min, deep 2h-lookback ws30r start <= 35 / >= 65, ws10r extremum or ws3r extremum agreeing with the last ws10r extremum); peaks also need the last ws15r stretch extremum to be a peak -> under23; troughs as 68 -> over77. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.93 on both tables AND events_predicted >= 15 of 17 on both tables AND median lead >= 260 min on both tables', 'script': 'agent09/idea73.py'}
def f(d):
    X15 = h9.both(h9.ext_stretch, d['ws15r']); out = []
    for k, kind in set(idea68.f(d)):
        if kind == 'under23':
            q = h9.last_ext_before(X15, k)
            if q is None or q['ext'] != 'peak':
                continue
        out.append((k, kind))
    return out
b = idea68.b
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.93 and o[k][0]['events_predicted'] >= 15 and o[k][0]['median_lead_min'] >= 260 for k in ('1min', '3min')))
    s3.show_ev('i73', f)
