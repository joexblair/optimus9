"""idea 96: idea 85 (two lines agree, NO near-side gate) with the alternation widened as in idea 90 (alternation OR
ws30r more than 2 h on the other side of 50 before its last cross of 50). Base = every ws3r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
tr = lambda w, d, j, e, ex: C2.far_tr(w, e['known']) or ((C2.alt_tr(w, e['known']) or C4.long_prev(w, e['known'])) and C2.near_tr(w, e['known']))
pk = lambda w, d, j, e, ex: C2.far_pk(w, e['known']) or ((C2.alt_pk(w, e['known']) or C4.long_prev(w, e['known'])) and C2.near_pk(w, e['known']))
R = C4.run3(96, 'With no near gate, the widened alternation adds 10-01 06:00 to idea 85: 16 events at 95%+ and a lead past 360.', tr, pk,
            'any of ws3r / ws10r / ws15r extremum known at T predicts when EITHER [trough: ws30r[T] > 50, (ws30r most recent row < 23 or > 77 before its last cross over 50 was < 23 OR ' + C4.LP_TXT + '), ws30r[T] within 10 points of its running max since that cross -> over77; mirror for a peak -> under23] OR the far-side rule [trough with ws30r[T] < 50, the last ws30r extremum known by T a trough < 23 known more than 2 h before T, not undercut since -> over77; mirror -> under23]' + C4.AGREE_TXT,
            'yes if precision >= 95% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 16 of 17 on both, AND median lead_first >= 360 min on both',
            __file__, C4.yes_std(95, 6, 16, 360), post=lambda w, tg: C3.confirm_alarm(w, tg, 2))
C3.show()
