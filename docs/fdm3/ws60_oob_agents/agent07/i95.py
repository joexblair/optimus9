"""idea 95: idea 90 plus every far-side prediction on its own (idea 82 did this on idea 80): far-side predictions
(2 h wait) of ws3r / ws10r / ws15r pass alone, the idea 90 two-line alarms are added. Base = every ws3r / ws10r /
ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
FT = lambda w, d, j, e, ex: C2.far_tr(w, e['known'])
FP = lambda w, d, j, e, ex: C2.far_pk(w, e['known'])
def post(w, tg):
    return sorted(set(C3.stream(w, C4.L3, FT, FP)) | set(C3.confirm_alarm(w, tg, 2)))
R = C4.run3(95, 'Idea 90 plus the far-side predictions alone stays at 97%+ on 15 events and lifts the median lead past 365.', C4.tr90, C4.pk90,
            'the union of (a) every far-side prediction of ws3r / ws10r / ws15r [trough known at T with ws30r[T] < 50, the last ws30r extremum known by T a trough < 23 known more than 2 h before T, not undercut since -> over77; mirror for a peak -> under23] and (b) the idea 90 alarms [' + C4.TXT90.format(lines='ws3r / ws10r / ws15r') + C4.AGREE_TXT + ']',
            'yes if precision >= 97% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 15 of 17 on both, AND median lead_first >= 365 min on both',
            __file__, C4.yes_std(97, 6, 15, 365), post=post)
C3.show()
