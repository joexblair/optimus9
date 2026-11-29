"""idea 100 (x-axis positioning with respect to the other lines): idea 96's stream (no near gate, widened alternation)
with the two-line agreement made only when the two lines' extremums sit within 30 min (one ws30r bar) of each other on
the x axis. Base = every ws3r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
tr = lambda w, d, j, e, ex: C2.far_tr(w, e['known']) or ((C2.alt_tr(w, e['known']) or C4.long_prev(w, e['known'])) and C2.near_tr(w, e['known']))
pk = lambda w, d, j, e, ex: C2.far_pk(w, e['known']) or ((C2.alt_pk(w, e['known']) or C4.long_prev(w, e['known'])) and C2.near_pk(w, e['known']))
def pr(w):
    return C4.confirm_aligned(w, C4.stream_at(w, C4.L3, tr, pk), 30)
ext = 'for each of ws3r, ws10r, ws15r: ' + H.rule_text('the line', 'trough', 'rise', 10) + ' | ' + H.rule_text('the line', 'peak', 'rise', 10)
R = H.run(100, 'x-axis alignment across lines: with no near gate, two lines agreeing only when their extremums sit within 30 min of each other removes idea 96\'s wrong alarms and keeps 16 events.', C4.L3 + ['ws30r'], ext,
          'any of ws3r / ws10r / ws15r extremum known at T predicts when EITHER [trough: ws30r[T] > 50, (ws30r most recent row < 23 or > 77 before its last cross over 50 was < 23 OR ' + C4.LP_TXT + '), ws30r[T] within 10 points of its running max since that cross -> over77; mirror for a peak -> under23] OR the far-side rule [trough with ws30r[T] < 50, the last ws30r extremum known by T a trough < 23 known more than 2 h before T, not undercut since -> over77; mirror -> under23], then inside each ws30r stretch (between two ws30r crosses of 50) one prediction of each kind, at the known row of the first extremum whose row sits within 30 min of the row of a same-kind extremum of a DIFFERENT line already given in the stretch; each lasts until the next ws60r-to-oob',
          'yes if precision >= 97% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 16 of 17 on both, AND median lead_first >= 357 min on both',
          __file__, pr, C3.every_ex(C4.L3), C4.yes_std(97, 6, 16, 357))
C3.show()
