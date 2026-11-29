"""idea 68 (the seam grid as the far-side wait): the far-side stream with the 2 h wait replaced by the 60-min seam:
predictions open at the end of the 10-min post-jump window of the first hh:00 seam after ws30r's deep trough is known.
Base = the four-line union with ws30r on the far side of 50 (as ideas 46 / 50 / 53 / 54 / 61)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3
tr = lambda w, d, j, e, ex: C3.far_seam_tr(w, e['known'])
pk = lambda w, d, j, e, ex: C3.far_seam_pk(w, e['known'])
R = H.union(68, 'The far side with the wait read on the 60-min seam grid (the first hh:00 seam after ws30r deep trough is known, plus its 10-min post-jump window) keeps 95%+ and predicts more events than the 2 h wait.', C2.LS4,
        tr, pk, C2.TXT4 + ' ' + C3.FAR0_TXT + '; AND the read of T is at or after hh:10:00 of the first hh:00 seam after the read of the row where that ws30r trough / peak became known; each lasts until the next ws60r-to-oob',
        'yes if precision >= 95% on both tables, precision >= base (the four-line union with ws30r on the far side of 50) + 10, days_held >= 5 on both, events_predicted >= 6 of 17 on both, AND median lead_first >= 450 min on both',
        __file__, lines=C2.LS4 + ['ws30r'], base_tr=C3.FAR_BT, base_pk=C3.FAR_BP,
        yes=lambda R: C2.lead_yes(R, 10, 5, 6, {'1min': 450, '3min': 450}) and all(R[w]['precision'] >= 95 for w in H.TABLES))
C3.show()
