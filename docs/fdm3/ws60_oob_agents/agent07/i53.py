"""idea 53 (the seam jump on the far side): the far-side stream with the 2 h wait replaced by ws30r's post-jump
direction pointing back toward 50 (rising under 50 for an over77, falling over 50 for an under23).
Base = the four-line union with ws30r on the far side of 50 (as ideas 46 / 50)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3
pj = lambda w, t: C3.post_jump(w, 'ws30r', 10)[1][t]
tr = lambda w, d, j, e, ex: C3.far0_tr(w, e['known']) and pj(w, e['known']) == 1
pk = lambda w, d, j, e, ex: C3.far0_pk(w, e['known']) and pj(w, e['known']) == -1
R = H.union(53, 'The far side with the seam intent in place of the wait: ws30r deep trough known and not undercut, ws30r post-jump direction up, a line trough predicts an over77 (mirror for peaks).', C2.LS4,
        tr, pk, C2.TXT4 + ' ' + C3.FAR0_TXT + '; AND ' + C3.PJ_TXT + ' is > 0 (over77) / < 0 (under23); each lasts until the next ws60r-to-oob',
        'yes if precision >= 85% on both tables, precision >= base (the four-line union with ws30r on the far side of 50) + 10, days_held >= 5 on both, events_predicted >= 8 of 17 on both, AND median lead_first >= 400 min on both',
        __file__, lines=C2.LS4 + ['ws30r'], base_tr=C3.FAR_BT, base_pk=C3.FAR_BP,
        yes=lambda R: C2.lead_yes(R, 10, 5, 8, {'1min': 400, '3min': 400}) and all(R[w]['precision'] >= 85 for w in H.TABLES))
C3.show()
