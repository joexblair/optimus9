"""idea 89 (x-axis positioning, individually): idea 59 with the near side's alternation (ws30r's last oob row before its
50 cross was on the far side) replaced by a time read: ws30r spent more than 2 h on the other side of 50 before its last
cross of 50. 10-01 06:00 is lost in every rule because ws30r's 09-30 20:02 trough was 24.9 (not < 23) after 3 h 7 min
under 50. Base = every ws3r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
tr = lambda w, d, j, e, ex: C2.far_tr(w, e['known']) or C4.near_lp_tr(w, e['known'])
pk = lambda w, d, j, e, ex: C2.far_pk(w, e['known']) or C4.near_lp_pk(w, e['known'])
R = C4.run3(89, 'x-axis: a long previous ws30r stretch (> 2 h on the other side of 50) in place of the alternation keeps idea 59 precision and adds 10-01 06:00.', tr, pk,
            'any of ws3r / ws10r / ws15r extremum known at T predicts when EITHER [trough: ws30r[T] > 50, (ws30r last crossed over 50 before T - 2 h OR ws30r running max since that cross > 77), ' + C4.LP_TXT + ', ws30r[T] within 10 points of its running max since that cross -> over77; mirror for a peak -> under23] OR the far-side rule [trough with ws30r[T] < 50, the last ws30r extremum known by T a trough < 23 known more than 2 h before T, not undercut since -> over77; mirror -> under23]; each lasts until the next ws60r-to-oob',
            'yes if precision >= 93% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 16 of 17 on both, AND median lead_first >= 357 min on both',
            __file__, C4.yes_std(93, 6, 16, 357))
C3.show()
