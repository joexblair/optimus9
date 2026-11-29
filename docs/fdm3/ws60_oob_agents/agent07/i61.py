"""idea 61: the far-side stream with the wait read as an established far side: ws30r crossed under 50 more than 2 h
before T (in place of: its deep trough known more than 2 h before T). Base = the four-line union with ws30r on the far
side of 50 (as ideas 46 / 50 / 53 / 54)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond21 as C, cond3 as C3
tr = lambda w, d, j, e, ex: C3.far0_tr(w, e['known']) and C.est_pk_t(w, e['known'])
pk = lambda w, d, j, e, ex: C3.far0_pk(w, e['known']) and C.est_tr_t(w, e['known'])
R = H.union(61, 'The far side with an established far side (ws30r crossed under 50 more than 2 h before) in place of the 2 h wait after its deep trough is known.', C2.LS4,
        tr, pk, C2.TXT4 + ' ' + C3.FAR0_TXT + '; AND ws30r last crossed under 50 more than 2 h before T (over77) / over 50 more than 2 h before T (under23); each lasts until the next ws60r-to-oob',
        'yes if precision >= 85% on both tables, precision >= base (the four-line union with ws30r on the far side of 50) + 10, days_held >= 5 on both, events_predicted >= 8 of 17 on both, AND median lead_first >= 400 min on both',
        __file__, lines=C2.LS4 + ['ws30r'], base_tr=C3.FAR_BT, base_pk=C3.FAR_BP,
        yes=lambda R: C2.lead_yes(R, 10, 5, 8, {'1min': 400, '3min': 400}) and all(R[w]['precision'] >= 85 for w in H.TABLES))
C3.show()
