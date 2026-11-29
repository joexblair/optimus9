"""idea 76: idea 59 plus a second far side that is deeper and waits less: a ws30r trough < 15 (peak > 85) known more
than 1 h before T. Base = every ws3r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
tr = lambda w, d, j, e, ex: C2.TR47(w, d, j, e, ex) or C4.far_g_tr(w, e['known'], 15, 1)
pk = lambda w, d, j, e, ex: C2.PK47(w, d, j, e, ex) or C4.far_g_pk(w, e['known'], 85, 1)
R = C4.run3(76, 'A deeper ws30r far extremum (trough < 15 / peak > 85) needs only a 1 h wait: added to idea 59 it lengthens the lead and keeps 93%.', tr, pk,
            'any of ws3r / ws10r / ws15r' + C2.TXT47 + ' OR a second far-side rule [trough with ws30r[T] < 50, the last ws30r extremum known by T a trough < 15 known more than 1 h before T, not undercut since -> over77; mirror: ws30r[T] > 50, last ws30r extremum a peak > 85 known more than 1 h before T, not exceeded -> under23]; each lasts until the next ws60r-to-oob',
            'yes if precision >= 93% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 15 of 17 on both, AND median lead_first >= 380 min on both',
            __file__, C4.yes_std(93, 6, 15, 380))
C3.show()
