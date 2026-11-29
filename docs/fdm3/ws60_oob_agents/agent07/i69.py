"""idea 69: idea 59 with two faster lines opening the near-side gate: the gate (ws30r est. 2 h OR ws30r oob since its 50
cross) also opens when ws15r[T] AND ws10r[T] are both already beyond the fence on the predicted side (> 77 for a trough -> over77, < 23
for a peak -> under23). Base = every ws3r / ws10r / ws15r extremum (as idea 59)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3
def tr(w, d, j, e, ex):
    t = e['known']
    return C2.far_tr(w, t) or ((C3.near_gate_tr(w, t) or (d["ws15r"][t] > 77 and d["ws10r"][t] > 77)) and C2.alt_tr(w, t) and C2.near_tr(w, t))
def pk(w, d, j, e, ex):
    t = e['known']
    return C2.far_pk(w, t) or ((C3.near_gate_pk(w, t) or (d["ws15r"][t] < 23 and d["ws10r"][t] < 23)) and C2.alt_pk(w, t) and C2.near_pk(w, t))
R = H.union(69, 'Idea 59 with ws15r AND ws10r both beyond the fence on the predicted side opening the near-side gate keeps 92%+ and predicts earlier.', C3.L3,
        tr, pk, 'any of ws3r / ws10r / ws15r' + C2.TXT47 + '; the near-side gate (ws30r est. 2 h OR ws30r oob since its 50 cross) also opens when ws15r[T] > 77 and ws10r[T] > 77 (trough -> over77) / ws15r[T] < 23 and ws10r[T] < 23 (peak -> under23)',
        'yes if precision >= 92% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 15 of 17 on both, AND (median lead_first >= 380 min on both OR median lead_stable >= 290 min on both)',
        __file__, lines=C3.L3 + ['ws30r'],
        yes=lambda R: C2.lead_yes(R, 10, 6, 15, {'1min': 0, '3min': 0}) and all(R[w]['precision'] >= 92 for w in H.TABLES) and (all(R[w]['median_lead_min'] >= 380 for w in H.TABLES) or all(R[w]['median_lead_stable_min'] >= 290 for w in H.TABLES)))
C3.show()
