"""idea 99 (depth of ws30r's last extremum, brief item 2): idea 90 with the far side's depth fence removed: ws30r's last
known extremum a trough of ANY depth (not only < 23) known more than 2 h before T, ws30r still < 50, not undercut since
-> over77 (mirror: a peak of any height, ws30r still > 50, not exceeded -> under23), under the two-line agreement.
Base = every ws3r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
def tr(w, d, j, e, ex):
    t = e['known']
    return C4.far_g_tr(w, t, 50, 2) or ((C3.near_gate_tr(w, t) or d['ws15r'][t] > 77) and (C2.alt_tr(w, t) or C4.long_prev(w, t)) and C2.near_tr(w, t))
def pk(w, d, j, e, ex):
    t = e['known']
    return C4.far_g_pk(w, t, 50, 2) or ((C3.near_gate_pk(w, t) or d['ws15r'][t] < 23) and (C2.alt_pk(w, t) or C4.long_prev(w, t)) and C2.near_pk(w, t))
R = C4.run3(99, 'The far side with no depth fence on the ws30r extremum (any trough / peak, 2 h wait kept) under the idea 90 agreement predicts sooner and stays 97%+.', tr, pk,
            C4.TXT90.format(lines='ws3r / ws10r / ws15r').replace('a trough < 23 known more than 2 h', 'a trough (any depth) known more than 2 h') + ' [far-side mirror: the last ws30r extremum a peak of any height known more than 2 h before T, ws30r[T] > 50, not exceeded -> under23]' + C4.AGREE_TXT,
            'yes if precision >= 97% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 15 of 17 on both, AND median lead_first >= 370 min on both',
            __file__, C4.yes_std(97, 6, 15, 370), post=lambda w, tg: C3.confirm_alarm(w, tg, 2))
C3.show()
