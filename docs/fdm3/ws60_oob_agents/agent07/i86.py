"""idea 86: idea 85 (two lines agree, no near-side gate) with the near side read only when ws30r[T] is at least 10
points beyond 50 on its side (> 60 for a trough -> over77, < 40 for a peak -> under23); 10 = the extremum rule's
distance. Meant to stop alarms made inside a ws30r chop across 50. Base = every ws3r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
tr = lambda w, d, j, e, ex: C2.far_tr(w, e['known']) or (d['ws30r'][e['known']] > 60 and C2.alt_tr(w, e['known']) and C2.near_tr(w, e['known']))
pk = lambda w, d, j, e, ex: C2.far_pk(w, e['known']) or (d['ws30r'][e['known']] < 40 and C2.alt_pk(w, e['known']) and C2.near_pk(w, e['known']))
R = C4.run3(86, 'Idea 85 with ws30r at least 10 points beyond 50 for a near-side prediction: the chop alarms go and the gate-free lead stays at 100%.', tr, pk,
            'any of ws3r / ws10r / ws15r extremum known at T predicts when EITHER [trough: ws30r[T] > 60, ws30r most recent row < 23 or > 77 before its last cross over 50 was < 23, ws30r[T] within 10 points of its running max since that cross -> over77; mirror for a peak with ws30r[T] < 40 -> under23] OR the far-side rule [trough with ws30r[T] < 50, the last ws30r extremum known by T a trough < 23 known more than 2 h before T, not undercut since -> over77; mirror -> under23]' + C4.AGREE_TXT,
            'yes if precision >= 97% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 15 of 17 on both, AND median lead_first >= 360 min on both',
            __file__, C4.yes_std(97, 6, 15, 360), post=lambda w, tg: C3.confirm_alarm(w, tg, 2))
C3.show()
