"""idea 73 (two lines agree): idea 59's stream, one prediction of each kind per ws30r stretch, made at the first row
where two different lines of ws3r / ws10r / ws15r have each given that kind in the stretch. Base = every ws3r / ws10r /
ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3
pr = lambda w: C3.confirm_alarm(w, C3.stream(w, C3.L3, C2.TR47, C2.PK47, tag=True), 2)
R = H.run(73, 'Two lines agree: the idea 59 alarm made only once a second line gives the same kind in the same ws30r stretch is 95%+ reliable.', C3.L3 + ['ws30r'],
          'for each of ws3r, ws10r, ws15r: ' + H.rule_text('the line', 'trough', 'rise', 10) + ' | ' + H.rule_text('the line', 'peak', 'rise', 10),
          'the idea 59 prediction stream [any of ws3r / ws10r / ws15r' + C2.TXT47 + '], then inside each ws30r stretch (between two ws30r crosses of 50) one prediction of each kind, at the known row of the first extremum that makes it two different lines giving that kind in the stretch; each lasts until the next ws60r-to-oob',
          'yes if precision >= 95% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 5 on both, events_predicted >= 13 of 17 on both, AND median lead_first >= 340 min on both',
          __file__, pr, C3.every_ex(C3.L3), lambda R: C2.lead_yes(R, 10, 5, 13, {'1min': 340, '3min': 340}) and all(R[w]['precision'] >= 95 for w in H.TABLES))
C3.show()
