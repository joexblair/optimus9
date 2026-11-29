"""idea 32: ws30r having gone over 77 (trough) / under 23 (peak) since its last cross of 50 replaces the 2 h
established wait, with the shallow and near-extreme parts kept. Base = the four-line union on the ws30r side."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond21 as C, cond2 as C2
tr = lambda w, d, j, e, ex: C2.oob_tr(w, e['known']) and C.shal_tr_t(w, e['known']) and C2.near_tr(w, e['known'])
pk = lambda w, d, j, e, ex: C2.oob_pk(w, e['known']) and C.shal_pk_t(w, e['known']) and C2.near_pk(w, e['known'])
R = H.union(32, 'ws30r having already gone over 77 / under 23 since its last cross of 50 replaces the 2 h established wait in idea 26.', C2.LS4,
        tr, pk, C2.TXT4 + ' trough known at T, ws30r[T] > 50, ws30r running max since its last cross over 50 > 77, last ws30r peak known by T < 77, ws30r[T] within 10 points of that running max -> over77; mirror for a peak (running min < 23, last ws30r trough > 23, within 10 points of the running min) -> under23; each lasts until the next ws60r-to-oob',
        'yes if precision >= base (the four-line union on the ws30r side) + 10 points on both tables, precision >= 85% on both, days_held >= 5 on both, events_predicted >= 13 of 17 on both, AND median lead_first >= idea 26 (170 / 165 min)',
        __file__, lines=C2.LS4 + ['ws30r'], base_tr=C2.SIDE_TR, base_pk=C2.SIDE_PK,
        yes=lambda R: C2.lead_yes(R, 10, 5, 13, {'1min': 170, '3min': 165}) and all(R[w]['precision'] >= 85 for w in H.TABLES))
for w in H.TABLES:
    print(w, " | ".join(H.ev_table(w)))
