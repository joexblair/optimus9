"""idea 54 (line position in place of the wait): the far-side stream with the 2 h wait replaced by ws30r being back
inside the 23..77 fence on the far side: ws30r[T] in 23..50 after its deep trough (mirror 50..77 after its high peak).
Base = the four-line union with ws30r on the far side of 50 (as ideas 46 / 50 / 53)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3
tr = lambda w, d, j, e, ex: C3.far0_tr(w, e['known']) and d['ws30r'][e['known']] > 23
pk = lambda w, d, j, e, ex: C3.far0_pk(w, e['known']) and d['ws30r'][e['known']] < 77
R = H.union(54, 'The far side with ws30r back inside the fence in place of the wait: ws30r deep trough known, ws30r now in 23..50, a line trough predicts an over77 (mirror for peaks).', C2.LS4,
        tr, pk, C2.TXT4 + ' ' + C3.FAR0_TXT + '; AND ws30r[T] > 23 (over77) / ws30r[T] < 77 (under23); each lasts until the next ws60r-to-oob',
        'yes if precision >= 85% on both tables, precision >= base (the four-line union with ws30r on the far side of 50) + 10, days_held >= 5 on both, events_predicted >= 8 of 17 on both, AND median lead_first >= 400 min on both',
        __file__, lines=C2.LS4 + ['ws30r'], base_tr=C3.FAR_BT, base_pk=C3.FAR_BP,
        yes=lambda R: C2.lead_yes(R, 10, 5, 8, {'1min': 400, '3min': 400}) and all(R[w]['precision'] >= 85 for w in H.TABLES))
C3.show()
