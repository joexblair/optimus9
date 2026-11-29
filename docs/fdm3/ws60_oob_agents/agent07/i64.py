"""idea 64: idea 59 with ws30r's far-side extremum RE-FOUND: when ws30r goes beyond its known deep trough inside the
same search, a new trough is found (known again at 10 points off) and the far side's 2 h wait restarts from it, in place
of the far side ending at the undercut. Base = every ws3r / ws10r / ws15r extremum (as idea 59)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3
tr = lambda w, d, j, e, ex: C2.ctx41_tr(w, e['known']) or C3.far_rf_tr(w, e['known'])
pk = lambda w, d, j, e, ex: C2.ctx41_pk(w, e['known']) or C3.far_rf_pk(w, e['known'])
R = H.union(64, 'Idea 59 with the ws30r far-side extremum re-found after an undercut (the 2 h wait restarts from the new trough) predicts more events or earlier at 92%+.', C3.L3,
        tr, pk, 'any of ws3r / ws10r / ws15r extremum known at T predicts when EITHER the idea 41 rule holds [' + C2.TXT41 + '] OR the far-side rule holds with ws30r extremums re-found [ws30r extremum rule: ' + (C3.extrema_refound.__doc__.replace(chr(10), ' ').replace('    ', ' ')) + '; trough with ws30r[T] < 50, the last ws30r extremum known by T a trough < 23 known more than 2 h before T, ws30r not below it since -> over77; mirror for a peak -> under23]',
        'yes if precision >= 92% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 15 of 17 on both, AND (median lead_first >= 380 min on both OR events_predicted >= 16 on both)',
        __file__, lines=C3.L3 + ['ws30r'],
        yes=lambda R: C2.lead_yes(R, 10, 6, 15, {'1min': 0, '3min': 0}) and all(R[w]['precision'] >= 92 for w in H.TABLES) and (all(R[w]['median_lead_min'] >= 380 for w in H.TABLES) or all(R[w]['events_predicted'] >= 16 for w in H.TABLES)))
C3.show()
for w in H.TABLES:
    print(w, 'ws30r extremums re-found %d vs rise rule %d' % (len(C3.st_rf(w)[0]), len(H.ex_of(w, 'ws30r', 'rise', 10))))
