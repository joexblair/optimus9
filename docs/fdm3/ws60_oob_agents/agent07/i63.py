"""idea 63: idea 59 with the far-side wait carried across ws30r's cross of 50: on the near side the gate (ws30r est.
2 h OR oob since its cross) also opens when ws30r's last deep trough (< 23) was known more than 2 h before T (mirror:
last high peak > 77). Base = every ws3r / ws10r / ws15r extremum (as idea 59)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3
def tr(w, d, j, e, ex):
    t = e['known']
    return (C2.far_tr(w, t) or ((C3.near_gate_tr(w, t) or C3.wait_tr(w, t)) and C2.alt_tr(w, t) and C2.near_tr(w, t)))
def pk(w, d, j, e, ex):
    t = e['known']
    return (C2.far_pk(w, t) or ((C3.near_gate_pk(w, t) or C3.wait_pk(w, t)) and C2.alt_pk(w, t) and C2.near_pk(w, t)))
R = H.union(63, 'Idea 59 with the near-side gate also opened by the far-side wait (ws30r last deep trough known more than 2 h before) gains lead at 92%+.', C3.L3,
        tr, pk, 'any of ws3r / ws10r / ws15r' + C2.TXT47 + '; the near-side gate (ws30r est. 2 h OR oob since its 50 cross) also opens when the last ws30r trough known by T is < 23 and was known more than 2 h before T (trough -> over77; mirror: last ws30r peak > 77 known more than 2 h before T, for a peak -> under23)',
        'yes if precision >= 92% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 15 of 17 on both, AND median lead_first >= 380 min on both',
        __file__, lines=C3.L3 + ['ws30r'],
        yes=lambda R: C2.lead_yes(R, 10, 6, 15, {'1min': 380, '3min': 380}) and all(R[w]['precision'] >= 92 for w in H.TABLES))
C3.show()
