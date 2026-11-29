"""idea 50: the far-side stream (idea 46) with the wait after ws30r's own deep trough / peak at 1 h (half the lookback)
in place of 2 h. Base = the four-line union with ws30r on the far side of 50."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2
tr = lambda w, d, j, e, ex: C2.far_tr(w, e['known'], h=1)
pk = lambda w, d, j, e, ex: C2.far_pk(w, e['known'], h=1)
btr = lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50
bpk = lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50
R = H.union(50, 'The far-side stream (idea 46) with a 1 h wait after ws30r own deep extremum is known keeps its precision and predicts more events.', C2.LS4,
        tr, pk, C2.TXT4 + ' trough known at T, ws30r[T] < 50, the last ws30r extremum known by T is a trough < 23 known more than 1 h before T, ws30r running min since its last cross under 50 not below that trough -> over77; mirror for a peak (> 77, known more than 1 h before, not exceeded) -> under23 (ws30r extremums: rise rule, 10 points, 2 h lookback); each lasts until the next ws60r-to-oob',
        'yes if precision >= 90% on both tables, precision >= base (the four-line union with ws30r on the far side of 50) + 10, days_held >= 5 on both, events_predicted >= 7 of 17 on both, AND median lead_first >= 400 min on both',
        __file__, lines=C2.LS4 + ['ws30r'], base_tr=btr, base_pk=bpk,
        yes=lambda R: C2.lead_yes(R, 10, 5, 7, {'1min': 400, '3min': 400}) and all(R[w]['precision'] >= 90 for w in H.TABLES))
for w in H.TABLES:
    print(w, " | ".join(H.ev_table(w)))
