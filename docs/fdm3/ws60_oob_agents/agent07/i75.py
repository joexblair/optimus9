"""idea 75 (two lines agree, four lines): the idea 73 agreement on the four-line union of idea 47 (ws3r / ws5r / ws10r /
ws15r): with ws5r back in, the second line comes sooner. Base = every ws3r / ws5r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3
pr = lambda w: C3.confirm_alarm(w, C3.stream(w, C2.LS4, C2.TR47, C2.PK47, tag=True), 2)
R = H.run(75, 'Two lines agree on the four-line union (ws5r back in): the second line comes sooner, so the lead grows past idea 73 at 95%+.', C2.LS4 + ['ws30r'],
          'for each of ws3r, ws5r, ws10r, ws15r: ' + H.rule_text('the line', 'trough', 'rise', 10) + ' | ' + H.rule_text('the line', 'peak', 'rise', 10),
          'the idea 47 prediction stream [' + C2.TXT4 + C2.TXT47 + '], then inside each ws30r stretch (between two ws30r crosses of 50) one prediction of each kind, at the known row of the first extremum that makes it two different lines giving that kind in the stretch; each lasts until the next ws60r-to-oob',
          'yes if precision >= 95% on both tables, precision >= base (every ws3r / ws5r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 14 of 17 on both, AND median lead_first >= 300 min on both',
          __file__, pr, C3.every_ex(C2.LS4), lambda R: C2.lead_yes(R, 10, 6, 14, {'1min': 300, '3min': 300}) and all(R[w]['precision'] >= 95 for w in H.TABLES))
C3.show()
