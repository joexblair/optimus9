"""idea 72 (the first alarm, earlier gate): idea 66's stream (idea 59 + ws15r beyond the fence opening the near-side
gate) with only the first prediction of each kind per ws30r stretch kept (as idea 70). Base = every ws3r / ws10r / ws15r
extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3
pr = lambda w: C3.first_alarm(w, C3.stream(w, C3.L3, C3.gate66_tr, C3.gate66_pk))
R = H.run(72, 'The first alarm of the idea 66 stream (ws15r beyond the fence also opening the near-side gate) is 90%+ reliable at a longer lead than idea 70.', C3.L3 + ['ws30r'],
          'for each of ws3r, ws10r, ws15r: ' + H.rule_text('the line', 'trough', 'rise', 10) + ' | ' + H.rule_text('the line', 'peak', 'rise', 10),
          'the idea 66 prediction stream [any of ws3r / ws10r / ws15r' + C2.TXT47 + C3.TXT66 + ']' + C3.FA_TXT,
          'yes if precision >= 90% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 5 on both, events_predicted >= 14 of 17 on both, AND median lead_first >= 400 min on both',
          __file__, pr, C3.every_ex(C3.L3), lambda R: C2.lead_yes(R, 10, 5, 14, {'1min': 400, '3min': 400}) and all(R[w]['precision'] >= 90 for w in H.TABLES))
C3.show()
