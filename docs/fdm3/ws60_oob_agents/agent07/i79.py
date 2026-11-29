"""idea 79 (structure wait on the far side): idea 59, but the far side's 2 h wait is replaced by the trigger line's own
count: the trigger trough must be the line's 2nd or later trough known after ws30r's deep trough (< 23) was known
(mirror for peaks). The near side is unchanged. Base = every ws3r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
def mk(kind):
    def f(w, d, j, e, ex):
        L = [x for x in C4.L3 if H.ex_of(w, x, 'rise', 10) is ex][0]
        near = C2.ctx41_tr(w, e['known']) if kind == 'trough' else C2.ctx41_pk(w, e['known'])
        return near or C4.far_struct(w, L, e, 2)
    return f
R = C4.run3(79, 'A structure wait (the trigger line\'s 2nd trough after the ws30r deep trough is known) replaces the far side\'s 2 h wait in idea 59 and gives a longer lead at 93%.', mk('trough'), mk('peak'),
            'any of ws3r / ws10r / ws15r extremum known at T predicts when EITHER the idea 41 rule holds [' + C2.TXT41 + '] OR [trough with ws30r[T] < 50, the last ws30r extremum known by T a trough < 23, not undercut since, AND this trough is the trigger line\'s 2nd or later trough known after the row that ws30r trough became known -> over77; mirror for a peak (ws30r[T] > 50, last ws30r extremum a peak > 77, not exceeded, 2nd or later peak of the line since) -> under23]; each lasts until the next ws60r-to-oob',
            'yes if precision >= 93% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 15 of 17 on both, AND median lead_first >= 380 min on both',
            __file__, C4.yes_std(93, 6, 15, 380))
C3.show()
