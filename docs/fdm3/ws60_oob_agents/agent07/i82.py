"""idea 82: idea 80 plus every far-side prediction on its own (the far side needs no second line): far-side predictions
(2 h wait) of ws3r / ws10r / ws15r pass alone; the idea 80 alarms (two lines agree on the idea 66 stream) are added.
Base = every ws3r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
FT = lambda w, d, j, e, ex: C2.far_tr(w, e['known'])
FP = lambda w, d, j, e, ex: C2.far_pk(w, e['known'])
def post(w, tg):
    far = C3.stream(w, C4.L3, FT, FP)
    return sorted(set(far) | set(C3.confirm_alarm(w, tg, 2)))
R = C4.run3(82, 'The far side needs no second line: idea 80 plus every far-side prediction alone keeps 97%+ and takes the far-side lead back (10-03 02:01: 680 vs 270).', C3.gate66_tr, C3.gate66_pk,
            'the union of (a) every far-side prediction of ws3r / ws10r / ws15r [trough known at T with ws30r[T] < 50, the last ws30r extremum known by T a trough < 23 known more than 2 h before T, not undercut since -> over77; mirror for a peak -> under23] and (b) the idea 80 alarms [the idea 66 stream (any of ws3r / ws10r / ws15r' + C2.TXT47 + C3.TXT66 + ')' + C4.AGREE_TXT + ']',
            'yes if precision >= 97% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 14 of 17 on both, AND median lead_first >= 380 min on both',
            __file__, C4.yes_std(97, 6, 14, 380), post=post)
C3.show()
