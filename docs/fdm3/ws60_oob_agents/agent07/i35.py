"""idea 35: idea 26 OR idea 32 context: (ws30r established 2 h OR ws30r gone oob since its 50 cross) + shallow + near.
Base = the four-line union on the ws30r side."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond21 as C, cond2 as C2
tr = lambda w, d, j, e, ex: (C.est_tr_t(w, e['known']) or C2.oob_tr(w, e['known'])) and C.shal_tr_t(w, e['known']) and C2.near_tr(w, e['known'])
pk = lambda w, d, j, e, ex: (C.est_pk_t(w, e['known']) or C2.oob_pk(w, e['known'])) and C.shal_pk_t(w, e['known']) and C2.near_pk(w, e['known'])
R = H.union(35, 'Either context (ws30r side established for 2 h, OR ws30r gone over 77 / under 23 since its 50 cross) with shallow + near keeps 85%+ and predicts more events than idea 32.', C2.LS4,
        tr, pk, C2.TXT4 + ' trough known at T, ws30r[T] > 50, (ws30r last crossed over 50 before T - 2 h OR ws30r running max since that cross > 77), last ws30r peak known by T < 77, ws30r[T] within 10 points of its running max -> over77; mirror for a peak -> under23; each lasts until the next ws60r-to-oob',
        'yes if precision >= base (the four-line union on the ws30r side) + 10 points on both tables, precision >= 85% on both, days_held >= 5 on both, events_predicted >= 16 of 17 on both, AND median lead_first >= idea 32 (290 / 282 min)',
        __file__, lines=C2.LS4 + ['ws30r'], base_tr=C2.SIDE_TR, base_pk=C2.SIDE_PK,
        yes=lambda R: C2.lead_yes(R, 10, 5, 16, {'1min': 290, '3min': 282}) and all(R[w]['precision'] >= 85 for w in H.TABLES))
for w in H.TABLES:
    print(w, " | ".join(H.ev_table(w)))
