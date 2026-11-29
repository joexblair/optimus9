"""idea 31: idea 26 with the established-side wait at 1 h (half the 2 h lookback) in place of 2 h.
Base = the four-line union on a ws30r side established for 1 h."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond21 as C, cond2 as C2
tr = lambda w, d, j, e, ex: C.est_tr_t(w, e['known'], h=1) and C.shal_tr_t(w, e['known']) and C2.near_tr(w, e['known'])
pk = lambda w, d, j, e, ex: C.est_pk_t(w, e['known'], h=1) and C.shal_pk_t(w, e['known']) and C2.near_pk(w, e['known'])
btr = lambda w, d, j, e, ex: C.est_tr_t(w, e['known'], h=1)
bpk = lambda w, d, j, e, ex: C.est_pk_t(w, e['known'], h=1)
R = H.union(31, 'Idea 26 with the established ws30r side counted after 1 h (half the lookback) instead of 2 h predicts earlier at about the same precision.', C2.LS4,
        tr, pk, C2.TXT4 + ' trough known at T, ws30r[T] > 50, ws30r last crossed over 50 before T - 1 h, last ws30r peak known by T < 77, ws30r[T] within 10 points of its running max since its last cross over 50 -> over77; mirror for a peak -> under23; each lasts until the next ws60r-to-oob',
        'yes if precision >= base (the four-line union on a ws30r side established for 1 h) + 10 points on both tables, precision >= 85% on both, days_held >= 5 on both, events_predicted >= 13 of 17 on both, AND median lead_first >= idea 26 + 30 min (200 / 195 min)',
        __file__, lines=C2.LS4 + ['ws30r'], base_tr=btr, base_pk=bpk,
        yes=lambda R: C2.lead_yes(R, 10, 5, 13, {'1min': 200, '3min': 195}) and all(R[w]['precision'] >= 85 for w in H.TABLES))
for w in H.TABLES:
    print(w, " | ".join(H.ev_table(w)))
