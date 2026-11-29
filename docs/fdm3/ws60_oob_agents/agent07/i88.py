"""idea 88: idea 80 (two lines agree on the idea 66 stream) with the far side read on the RE-FOUND ws30r extremum
(idea 64: when ws30r goes beyond its known deep extremum inside the same search, a new one is tracked and known again
at + 10 points), so the far side survives a ws30r undercut / exceedance. Base = every ws3r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
def tr(w, d, j, e, ex):
    t = e['known']
    return C3.far_rf_tr(w, t) or ((C3.near_gate_tr(w, t) or d['ws15r'][t] > 77) and C2.alt_tr(w, t) and C2.near_tr(w, t))
def pk(w, d, j, e, ex):
    t = e['known']
    return C3.far_rf_pk(w, t) or ((C3.near_gate_pk(w, t) or d['ws15r'][t] < 23) and C2.alt_pk(w, t) and C2.near_pk(w, t))
R = C4.run3(88, 'The re-found ws30r far extremum under the two-line agreement: the agreement removes idea 64\'s wrong predictions and the far side survives the undercut, so the lead passes 370 at 97%+.', tr, pk,
            'the idea 66 prediction stream with the far side read on the re-found ws30r extremum [any of ws3r / ws10r / ws15r extremum known at T predicts when EITHER the far-side rule holds on ws30r\'s re-found extremums (rise rule, 10 points, 2 h lookback; inside one search a new trough is tracked when ws30r goes below the known one and is known again at + 10 points; trough with ws30r[T] < 50, last re-found ws30r extremum a trough < 23 known more than 2 h before T, not undercut since -> over77; mirror -> under23) OR the near rule [' + C2.TXT41 + C3.TXT66 + ']]' + C4.AGREE_TXT,
            'yes if precision >= 97% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 14 of 17 on both, AND median lead_first >= 370 min on both',
            __file__, C4.yes_std(97, 6, 14, 370), post=lambda w, tg: C3.confirm_alarm(w, tg, 2))
C3.show()
