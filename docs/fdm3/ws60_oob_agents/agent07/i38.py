"""idea 38: idea 35 with the near-extreme distance at 20 points (twice the extremum rule's 10) in place of 10.
Base = the four-line union on the ws30r side."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond21 as C, cond2 as C2
tr = lambda w, d, j, e, ex: (C.est_tr_t(w, e['known']) or C2.oob_tr(w, e['known'])) and C.shal_tr_t(w, e['known']) and C2.near_tr(w, e['known'], X=20)
pk = lambda w, d, j, e, ex: (C.est_pk_t(w, e['known']) or C2.oob_pk(w, e['known'])) and C.shal_pk_t(w, e['known']) and C2.near_pk(w, e['known'], X=20)
R = H.union(38, 'Idea 35 with ws30r within 20 points (not 10) of its running extreme keeps 85%+ precision and adds lead_stable.', C2.LS4,
        tr, pk, C2.TXT4 + C2.TXT35.replace('within 10 points', 'within 20 points'),
        'yes if precision >= base (the four-line union on the ws30r side) + 10 points on both tables, precision >= 85% on both, days_held >= 5 on both, events_predicted >= 16 of 17 on both, AND median lead_stable >= idea 35 (222.5 / 204 min)',
        __file__, lines=C2.LS4 + ['ws30r'], base_tr=C2.SIDE_TR, base_pk=C2.SIDE_PK,
        yes=lambda R: H.std_yes(R, 10, 5, 16 / 17 - 1e-9) and all(R[w]['precision'] >= 85 for w in H.TABLES) and R['1min']['median_lead_stable_min'] >= 222.5 and R['3min']['median_lead_stable_min'] >= 204)
for w in H.TABLES:
    print(w, " | ".join(H.ev_table(w)))
