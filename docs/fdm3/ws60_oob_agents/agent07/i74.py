"""idea 74 (two lines agree on the longer-lead stream): the idea 73 agreement (one alarm of each kind per ws30r stretch,
at the row a second line gives the same kind) on idea 67's stream (idea 59 with the far-side wait at 1 h).
Base = every ws3r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3
tr = lambda w, d, j, e, ex: C2.ctx41_tr(w, e['known']) or C2.far_tr(w, e['known'], h=1)
pk = lambda w, d, j, e, ex: C2.ctx41_pk(w, e['known']) or C2.far_pk(w, e['known'], h=1)
pr = lambda w: C3.confirm_alarm(w, C3.stream(w, C3.L3, tr, pk, tag=True), 2)
R = H.run(74, 'Two lines agree on the 1 h far-side stream (idea 67): the agreement keeps 95%+ and the 1 h wait lengthens the lead past idea 73.', C3.L3 + ['ws30r'],
          'for each of ws3r, ws10r, ws15r: ' + H.rule_text('the line', 'trough', 'rise', 10) + ' | ' + H.rule_text('the line', 'peak', 'rise', 10),
          'the idea 67 prediction stream [any of ws3r / ws10r / ws15r extremum known at T predicts when EITHER the idea 41 rule holds [' + C2.TXT41 + '] OR the far-side rule holds with a 1 h wait [trough with ws30r[T] < 50, the last ws30r extremum known by T a trough < 23 known more than 1 h before T, not undercut since -> over77; mirror for a peak -> under23]], then inside each ws30r stretch (between two ws30r crosses of 50) one prediction of each kind, at the known row of the first extremum that makes it two different lines giving that kind in the stretch; each lasts until the next ws60r-to-oob',
          'yes if precision >= 95% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 14 of 17 on both, AND median lead_first >= 320 min on both',
          __file__, pr, C3.every_ex(C3.L3), lambda R: C2.lead_yes(R, 10, 6, 14, {'1min': 320, '3min': 320}) and all(R[w]['precision'] >= 95 for w in H.TABLES))
C3.show()
