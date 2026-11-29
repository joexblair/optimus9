import common as C, h9, s3, s4, idea68
E = {'n': 81, 'idea': 'the idea-73 ws15r read on BOTH kinds: in idea 68, every row also needs the last ws15r stretch extremum known at or before k to be the same kind (a trough for over77, a peak for under23). Steering read before the yes_if: the 09-29 08:24 over77 fail (idea 68 / 73) has a last ws15r stretch extremum that is a peak (54)',
     'lines': ['ws3r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r, ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'idea 68 (ws30r on the side at k, side age in (30, 240] min, deep 2h-lookback ws30r start <= 35 / >= 65, ws10r extremum or ws3r extremum agreeing with the last ws10r stretch extremum) AND the last ws15r stretch extremum (known <= k) is the same kind. Trough -> over77, peak -> under23. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.96 on both tables AND events_predicted >= 15 of 17 on both tables AND median lead >= 260 min on both tables', 'script': 'agent09/idea81.py'}
def f(d):
    X15 = h9.both(h9.ext_stretch, d['ws15r'])
    def ok(k, kd):
        q = h9.last_ext_before(X15, k)
        return q is not None and q['kind'] == kd
    return s4.filt(idea68.f(d), ok)
b = idea68.b
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.96 and o[k][0]['events_predicted'] >= 15 and o[k][0]['median_lead_min'] >= 260 for k in ('1min', '3min')))
    s3.show_ev('i81', f)
