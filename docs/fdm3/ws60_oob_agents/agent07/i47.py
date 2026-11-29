"""idea 47: the near-side stream (idea 41) and the far-side stream (idea 46) together, one prediction stream.
Base = every extremum of the four-line union (no ws30r condition)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2
tr = lambda w, d, j, e, ex: C2.ctx41_tr(w, e['known']) or C2.far_tr(w, e['known'])
pk = lambda w, d, j, e, ex: C2.ctx41_pk(w, e['known']) or C2.far_pk(w, e['known'])
R = H.union(47, 'Near side (idea 41) OR far side (idea 46) in one stream keeps idea 41 precision and adds lead.', C2.LS4,
        tr, pk, C2.TXT4 + ' extremum known at T predicts when EITHER the idea 41 rule holds [' + C2.TXT41 + '] OR the idea 46 rule holds [trough with ws30r[T] < 50, the last ws30r extremum known by T a trough < 23 known more than 2 h before T, not undercut since -> over77; mirror for a peak -> under23]',
        'yes if precision >= 88.5% on both tables, precision >= base (every extremum of the four-line union) + 10, days_held >= 6 on both, events_predicted >= 15 of 17 on both, median lead_first >= 320 / 312 min, AND median lead_stable >= 240 min on both',
        __file__, lines=C2.LS4 + ['ws30r'],
        yes=lambda R: C2.lead_yes(R, 10, 6, 15, {'1min': 320, '3min': 312}) and all(R[w]['precision'] >= 88.5 and R[w]['median_lead_stable_min'] >= 240 for w in H.TABLES))
for w in H.TABLES:
    print(w, " | ".join(H.ev_table(w)))
