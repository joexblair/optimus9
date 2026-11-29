"""idea 77 (x-axis positioning, idea 39 left-over): idea 59, but a near-side prediction needs ws30r's running extreme
since its last cross of 50 to sit on a row BEFORE the row of the trigger extremum (ws30r topped / bottomed first, then
the faster line made its extremum). The far side is unchanged. Base = every ws3r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
tr = lambda w, d, j, e, ex: C2.far_tr(w, e['known']) or (C2.ctx41_tr(w, e['known']) and C2.run_ext_at(w)[e['known']] < e['at'])
pk = lambda w, d, j, e, ex: C2.far_pk(w, e['known']) or (C2.ctx41_pk(w, e['known']) and C2.run_ext_at(w)[e['known']] < e['at'])
R = C4.run3(77, 'x-axis positioning: a near-side prediction counts only when ws30r set its running extreme before the trigger extremum row; this lifts idea 59 to 95%+ at the same events.', tr, pk,
            'any of ws3r / ws10r / ws15r extremum known at T predicts when EITHER the idea 41 rule holds [' + C2.TXT41 + '] AND the row where ws30r last reached its running max (trough) / running min (peak) since its last cross of 50, as known at T, is before the row the trigger extremum sits on, OR the far-side rule holds [trough with ws30r[T] < 50, the last ws30r extremum known by T a trough < 23 known more than 2 h before T, not undercut since -> over77; mirror for a peak -> under23]; each lasts until the next ws60r-to-oob',
            'yes if precision >= 95% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 14 of 17 on both, AND median lead_first >= 340 min on both',
            __file__, C4.yes_std(95, 6, 14, 340))
C3.show()
