"""idea 90: idea 80 (two lines agree on the idea 66 stream) with the near side's alternation widened: the alternation
(ws30r's last oob row before its 50 cross on the far side) OR ws30r spent more than 2 h on the other side of 50 before
its last cross of 50 (idea 89). Base = every ws3r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
def tr(w, d, j, e, ex):
    t = e['known']
    return C2.far_tr(w, t) or ((C3.near_gate_tr(w, t) or d['ws15r'][t] > 77) and (C2.alt_tr(w, t) or C4.long_prev(w, t)) and C2.near_tr(w, t))
def pk(w, d, j, e, ex):
    t = e['known']
    return C2.far_pk(w, t) or ((C3.near_gate_pk(w, t) or d['ws15r'][t] < 23) and (C2.alt_pk(w, t) or C4.long_prev(w, t)) and C2.near_pk(w, t))
R = C4.run3(90, 'Alternation OR a long previous ws30r stretch under the idea 80 agreement adds 10-01 06:00 and keeps 97%+.', tr, pk,
            'the idea 66 prediction stream with the alternation widened [any of ws3r / ws10r / ws15r extremum known at T predicts when EITHER the far-side rule holds (trough with ws30r[T] < 50, the last ws30r extremum known by T a trough < 23 known more than 2 h before T, not undercut since -> over77; mirror -> under23) OR (trough: ws30r[T] > 50, (ws30r est. 2 h OR ws30r running max since its cross over 50 > 77 OR ws15r[T] > 77), (ws30r most recent row < 23 or > 77 before that cross was < 23 OR ' + C4.LP_TXT + '), ws30r[T] within 10 points of its running max since that cross -> over77; mirror for a peak -> under23)]' + C4.AGREE_TXT,
            'yes if precision >= 97% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 15 of 17 on both, AND median lead_first >= 357 min on both',
            __file__, C4.yes_std(97, 6, 15, 357), post=lambda w, tg: C3.confirm_alarm(w, tg, 2))
C3.show()
