"""idea 85: the two-line agreement in place of the near-side gate: near side = alternation + near only (no est 2 h, no
ws30r oob, no ws15r fence), OR the far side (2 h wait); one alarm of each kind per ws30r stretch at the row a second
line gives that kind. Base = every ws3r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
tr = lambda w, d, j, e, ex: C2.far_tr(w, e['known']) or (C2.alt_tr(w, e['known']) and C2.near_tr(w, e['known']))
pk = lambda w, d, j, e, ex: C2.far_pk(w, e['known']) or (C2.alt_pk(w, e['known']) and C2.near_pk(w, e['known']))
R = C4.run3(85, 'The two-line agreement replaces the near-side gate: with no gate the alarms come sooner and the agreement keeps them 95%+.', tr, pk,
            'any of ws3r / ws10r / ws15r extremum known at T predicts when EITHER [trough: ws30r[T] > 50, ws30r most recent row < 23 or > 77 before its last cross over 50 was < 23, ws30r[T] within 10 points of its running max since that cross -> over77; mirror for a peak -> under23] OR the far-side rule [trough with ws30r[T] < 50, the last ws30r extremum known by T a trough < 23 known more than 2 h before T, not undercut since -> over77; mirror -> under23]' + C4.AGREE_TXT,
            'yes if precision >= 95% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 14 of 17 on both, AND median lead_first >= 380 min on both',
            __file__, C4.yes_std(95, 6, 14, 380), post=lambda w, tg: C3.confirm_alarm(w, tg, 2))
C3.show()
