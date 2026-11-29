"""idea 71 (the depth of multiple lines' last trough): the 1 h far-side stream (idea 50) kept only when ws10r's and
ws15r's last troughs known by T are deep too (< 23) for an over77 (mirror: their last peaks > 77 for an under23).
Base = the four-line union with ws30r on the far side of 50 (as ideas 46 / 50)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3
def tr(w, d, j, e, ex):
    t = e['known']
    return C2.far_tr(w, t, h=1) and C3.last_kn(w, 'trough', 'ws10r')[0][t] < 23 and C3.last_kn(w, 'trough', 'ws15r')[0][t] < 23
def pk(w, d, j, e, ex):
    t = e['known']
    return C2.far_pk(w, t, h=1) and C3.last_kn(w, 'peak', 'ws10r')[0][t] > 77 and C3.last_kn(w, 'peak', 'ws15r')[0][t] > 77
R = H.union(71, 'The depth of multiple lines: the 1 h far side with ws10r and ws15r last troughs also deep (< 23) recovers the 2 h precision.', C2.LS4,
        tr, pk, C2.TXT4 + ' trough known at T, ws30r[T] < 50, the last ws30r extremum known by T a trough < 23 known more than 1 h before T, not undercut since, AND the last ws10r trough and the last ws15r trough known by T (rise rule, 10 points, 2 h lookback) both < 23 -> over77; mirror for a peak (the last ws10r and ws15r peaks both > 77) -> under23; each lasts until the next ws60r-to-oob',
        'yes if precision >= 95% on both tables, precision >= base (the four-line union with ws30r on the far side of 50) + 10, days_held >= 5 on both, events_predicted >= 6 of 17 on both, AND median lead_first >= 450 min on both',
        __file__, lines=C2.LS4 + ['ws30r'], base_tr=C3.FAR_BT, base_pk=C3.FAR_BP,
        yes=lambda R: C2.lead_yes(R, 10, 5, 6, {'1min': 450, '3min': 450}) and all(R[w]['precision'] >= 95 for w in H.TABLES))
C3.show()
