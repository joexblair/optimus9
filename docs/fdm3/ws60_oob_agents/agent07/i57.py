"""idea 57: idea 56 (ws3r + ws15r under idea 47) with the far-side 2 h wait counted from the row where ws30r's deep
trough / peak SITS (the 2 h lookback reading: the extremum is the lowest value of the 2 h before T) instead of the row
where it is known. Base = every ws3r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3
tr = lambda w, d, j, e, ex: C2.ctx41_tr(w, e['known']) or C3.far_at_tr(w, e['known'])
pk = lambda w, d, j, e, ex: C2.ctx41_pk(w, e['known']) or C3.far_at_pk(w, e['known'])
R = H.union(57, 'Idea 56 with the far-side wait counted from the row where the ws30r deep extremum sits gains lead and keeps 92%.', C3.L2,
        tr, pk, 'any of ws3r / ws15r extremum known at T predicts when EITHER the idea 41 rule holds [' + C2.TXT41 + '] OR ' + C3.TXT_FARAT,
        'yes if precision >= 92% on both tables, precision >= base (every ws3r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 15 of 17 on both, AND median lead_first >= 380 min on both',
        __file__, lines=['ws3r', 'ws15r', 'ws30r'],
        yes=lambda R: C2.lead_yes(R, 10, 6, 15, {'1min': 380, '3min': 380}) and all(R[w]['precision'] >= 92 for w in H.TABLES))
C3.show()
