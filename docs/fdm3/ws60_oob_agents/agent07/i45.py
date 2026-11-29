"""idea 45: idea 41 with the established wait at 1 h (half the lookback): (est 1 h OR ws30r gone oob) + alternation +
near. Base = the four-line union on the ws30r side."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond21 as C, cond2 as C2
tr = lambda w, d, j, e, ex: (C.est_tr_t(w, e['known'], h=1) or C2.oob_tr(w, e['known'])) and C2.alt_tr(w, e['known']) and C2.near_tr(w, e['known'])
pk = lambda w, d, j, e, ex: (C.est_pk_t(w, e['known'], h=1) or C2.oob_pk(w, e['known'])) and C2.alt_pk(w, e['known']) and C2.near_pk(w, e['known'])
R = H.union(45, 'Idea 41 with the established wait at 1 h instead of 2 h gains lead and keeps 85%+.', C2.LS4,
        tr, pk, C2.TXT4 + C2.TXT41.replace('T - 2 h', 'T - 1 h').replace('est. 2 h', 'est. 1 h'),
        'yes if precision >= 85% on both tables, precision >= base (the four-line union on the ws30r side) + 10, days_held >= 5 on both, events_predicted >= 15 of 17 on both, median lead_first >= idea 41 + 30 min (320 / 312), AND median lead_stable >= idea 41 (210 / 210)',
        __file__, lines=C2.LS4 + ['ws30r'], base_tr=C2.SIDE_TR, base_pk=C2.SIDE_PK,
        yes=lambda R: C2.lead_yes(R, 10, 5, 15, {'1min': 320, '3min': 312}) and all(R[w]['precision'] >= 85 and R[w]['median_lead_stable_min'] >= 210 for w in H.TABLES))
for w in H.TABLES:
    print(w, " | ".join(H.ev_table(w)))
