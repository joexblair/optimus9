"""idea 67: idea 59 with the far-side wait at 1 h (half the lookback) in place of 2 h, in the one stream.
Base = every ws3r / ws10r / ws15r extremum (as idea 59)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3
tr = lambda w, d, j, e, ex: C2.ctx41_tr(w, e['known']) or C2.far_tr(w, e['known'], h=1)
pk = lambda w, d, j, e, ex: C2.ctx41_pk(w, e['known']) or C2.far_pk(w, e['known'], h=1)
R = H.union(67, 'Idea 59 with the far-side wait at 1 h gains lead at 92%+.', C3.L3,
        tr, pk, 'any of ws3r / ws10r / ws15r extremum known at T predicts when EITHER the idea 41 rule holds [' + C2.TXT41 + '] OR the far-side rule holds with a 1 h wait [trough with ws30r[T] < 50, the last ws30r extremum known by T a trough < 23 known more than 1 h before T, not undercut since -> over77; mirror for a peak -> under23]',
        'yes if precision >= 92% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 15 of 17 on both, AND median lead_first >= 380 min on both',
        __file__, lines=C3.L3 + ['ws30r'],
        yes=lambda R: C2.lead_yes(R, 10, 6, 15, {'1min': 380, '3min': 380}) and all(R[w]['precision'] >= 92 for w in H.TABLES))
C3.show()
