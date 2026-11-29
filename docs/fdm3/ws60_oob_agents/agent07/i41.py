"""idea 41: the oob alternation of ws30r replaces the shallow part of idea 35: ws30r's most recent oob row before its
current cross of 50 was on the far side (under 23 for an over77, over 77 for an under23). Base = the four-line union
on the ws30r side."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond21 as C, cond2 as C2
tr = lambda w, d, j, e, ex: (C.est_tr_t(w, e['known']) or C2.oob_tr(w, e['known'])) and C2.alt_tr(w, e['known']) and C2.near_tr(w, e['known'])
pk = lambda w, d, j, e, ex: (C.est_pk_t(w, e['known']) or C2.oob_pk(w, e['known'])) and C2.alt_pk(w, e['known']) and C2.near_pk(w, e['known'])
R = H.union(41, 'ws30r oob alternation (its last oob row before the current 50 cross was on the far side) replaces the shallow last far-side ws30r extremum in idea 35.', C2.LS4,
        tr, pk, C2.TXT4 + ' trough known at T, ws30r[T] > 50, (ws30r last crossed over 50 before T - 2 h OR ws30r running max since that cross > 77), ws30r most recent row < 23 or > 77 before that cross was < 23, ws30r[T] within 10 points of its running max since that cross -> over77; mirror for a peak (most recent oob row before the cross under 50 was > 77) -> under23; each lasts until the next ws60r-to-oob',
        'yes if precision >= idea 35 (86.5% 1min / 86.3% 3min) on both tables, precision >= base (the four-line union on the ws30r side) + 10, days_held >= 5 on both, events_predicted >= 16 of 17 on both, AND median lead_first >= 290 / 282 min',
        __file__, lines=C2.LS4 + ['ws30r'], base_tr=C2.SIDE_TR, base_pk=C2.SIDE_PK,
        yes=lambda R: C2.lead_yes(R, 10, 5, 16, {'1min': 290, '3min': 282}) and R['1min']['precision'] >= 86.5 and R['3min']['precision'] >= 86.3)
for w in H.TABLES:
    print(w, " | ".join(H.ev_table(w)))
