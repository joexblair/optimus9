"""idea 42: idea 41 without the near-extreme part: (est 2 h OR ws30r gone oob since its 50 cross) + ws30r oob
alternation. Base = the four-line union on the ws30r side."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond21 as C, cond2 as C2
tr = lambda w, d, j, e, ex: (C.est_tr_t(w, e['known']) or C2.oob_tr(w, e['known'])) and C2.alt_tr(w, e['known'])
pk = lambda w, d, j, e, ex: (C.est_pk_t(w, e['known']) or C2.oob_pk(w, e['known'])) and C2.alt_pk(w, e['known'])
R = H.union(42, 'Idea 41 without the near-extreme part: the ws30r oob alternation does the job of the near-extreme condition.', C2.LS4,
        tr, pk, C2.TXT4 + ' trough known at T, ws30r[T] > 50, (ws30r last crossed over 50 before T - 2 h OR ws30r running max since that cross > 77), ws30r most recent row < 23 or > 77 before that cross was < 23 -> over77; mirror for a peak -> under23; each lasts until the next ws60r-to-oob',
        'yes if precision >= 85% on both tables, precision >= base (the four-line union on the ws30r side) + 10, days_held >= 5 on both, events_predicted >= 15 of 17 on both, AND median lead_stable >= idea 41 (210 / 210 min)',
        __file__, lines=C2.LS4 + ['ws30r'], base_tr=C2.SIDE_TR, base_pk=C2.SIDE_PK,
        yes=lambda R: H.std_yes(R, 10, 5, 15 / 17 - 1e-9) and all(R[w]['precision'] >= 85 and R[w]['median_lead_stable_min'] >= 210 for w in H.TABLES))
for w in H.TABLES:
    print(w, " | ".join(H.ev_table(w)))
