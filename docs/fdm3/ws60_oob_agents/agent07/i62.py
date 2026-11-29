"""idea 62: the deep ws30r extremum that has stood 2 h (not broken) as the whole context, on either side of 50:
a ws3r / ws10r / ws15r trough predicts over77 while the last ws30r trough < 23 has stood more than 2 h since known
(mirror for peaks). Base = every ws3r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3
tr = lambda w, d, j, e, ex: C3.stood(w, 'trough')[e['known']]
pk = lambda w, d, j, e, ex: C3.stood(w, 'peak')[e['known']]
R = H.union(62, 'A deep ws30r trough that has stood 2 h since it is known (on either side of 50) is the whole context: line troughs predict an over77 (mirror for peaks).', C3.L3,
        tr, pk, 'any of ws3r / ws10r / ws15r ' + C3.STOOD_TXT + '; each lasts until the next ws60r-to-oob',
        'yes if precision >= 90% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 12 of 17 on both, AND median lead_first >= 400 min on both',
        __file__, lines=C3.L3 + ['ws30r'],
        yes=lambda R: C2.lead_yes(R, 10, 6, 12, {'1min': 400, '3min': 400}) and all(R[w]['precision'] >= 90 for w in H.TABLES))
C3.show()
