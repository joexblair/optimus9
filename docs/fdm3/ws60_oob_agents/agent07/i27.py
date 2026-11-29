"""idea 27: idea 26 without the 'established' part: ws30r side + shallow last far-side ws30r extremum + ws30r within
10 points of its running extreme. Base = the same union on the ws30r side only."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond21 as C, cond2 as C2
tr = lambda w, d, j, e, ex: C2.side_tr(w, e['known']) and C.shal_tr_t(w, e['known']) and C2.near_tr(w, e['known'])
pk = lambda w, d, j, e, ex: C2.side_pk(w, e['known']) and C.shal_pk_t(w, e['known']) and C2.near_pk(w, e['known'])
R = H.union(27, 'Idea 26 without the established-side part (ws30r side + shallow last far-side ws30r extremum + ws30r within 10 points of its running extreme) predicts earlier at the same precision.', C2.LS4,
        tr, pk, C2.TXT4 + ' trough known at T, ws30r[T] > 50, the last ws30r peak known by T < 77, ws30r[T] within 10 points of its running max since its last cross over 50 -> over77; mirror for a peak (ws30r[T] < 50, last ws30r trough > 23, within 10 points of its running min) -> under23; each lasts until the next ws60r-to-oob',
        'yes if precision >= base (the same union on the ws30r side only) + 10 points on both tables, days_held >= 5 on both, events_predicted >= 11 of 17 on both, AND median lead_first >= idea 26 (170 min 1min / 165 min 3min)',
        __file__, lines=C2.LS4 + ['ws30r'], base_tr=C2.SIDE_TR, base_pk=C2.SIDE_PK,
        yes=lambda R: C2.lead_yes(R, 10, 5, 11, {'1min': 170, '3min': 165}))
for w in H.TABLES:
    print(w, " | ".join(H.ev_table(w)))
