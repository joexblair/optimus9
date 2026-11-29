import common as C, h9, s3, idea63
E = {'n': 66, 'idea': 'idea 63 with a ws15r read on PEAKS only: an under23 prediction (ws10r or ws3r peak) also needs the last ws15r stretch extremum known at or before k to be a peak; troughs keep the idea-63 rule (5 of the 6 fails of 63 on 1min are under23 rows)',
     'lines': ['ws3r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r, ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'idea 63 (ws30r side age 60..240 min, deep 2h-lookback ws30r start, ws10r extremum or ws3r extremum agreeing with the last ws10r extremum); for peaks also the last ws15r stretch extremum is a peak -> under23; troughs as idea 63 -> over77. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.95 on both tables AND events_predicted >= 15 of 17 on both tables AND median lead >= 221 min on both tables (idea 62)', 'script': 'agent09/idea66.py'}
def f(d):
    X15 = h9.both(h9.ext_stretch, d['ws15r']); P = set(idea63.f(d)); out = []
    for k, kind in P:
        if kind == 'under23':
            q = h9.last_ext_before(X15, k)
            if q is None or q['ext'] != 'peak':
                continue
        out.append((k, kind))
    return out
b = idea63.b
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.95 and o[k][0]['events_predicted'] >= 15 and o[k][0]['median_lead_min'] >= 221 for k in ('1min', '3min')))
    s3.show_ev('i66', f)
