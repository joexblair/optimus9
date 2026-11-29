"""idea 46 (long lead): predict while ws30r is still on the far side of 50: a trough of the four-line union with ws30r
< 50, ws30r's own trough < 23 known more than 2 h before and not undercut since -> over77; mirror for a peak.
Base = the four-line union with ws30r on the far side (trough with ws30r < 50 / peak with ws30r > 50)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2
tr = lambda w, d, j, e, ex: C2.far_tr(w, e['known'])
pk = lambda w, d, j, e, ex: C2.far_pk(w, e['known'])
btr = lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50
bpk = lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50
R = H.union(46, 'Long lead from the far side: a line trough while ws30r is still under 50, with ws30r own deep trough (< 23) known more than 2 h before and not undercut, predicts an over77 (mirror for peaks).', C2.LS4,
        tr, pk, C2.TXT4 + ' trough known at T, ws30r[T] < 50, the last ws30r extremum known by T is a trough < 23 known more than 2 h before T, ws30r running min since its last cross under 50 not below that trough -> over77; mirror: a peak with ws30r[T] > 50, the last ws30r extremum a peak > 77 known more than 2 h before T, not exceeded since -> under23 (ws30r extremums: rise rule, 10 points, 2 h lookback); each lasts until the next ws60r-to-oob',
        'yes if precision >= base (the four-line union with ws30r on the far side of 50) + 10 points on both tables, precision >= 75% on both, days_held >= 5 on both, events_predicted >= 8 of 17 on both, AND median lead_first >= 400 min on both',
        __file__, lines=C2.LS4 + ['ws30r'], base_tr=btr, base_pk=bpk,
        yes=lambda R: C2.lead_yes(R, 10, 5, 8, {'1min': 400, '3min': 400}) and all(R[w]['precision'] >= 75 for w in H.TABLES))
for w in H.TABLES:
    print(w, " | ".join(H.ev_table(w)))
