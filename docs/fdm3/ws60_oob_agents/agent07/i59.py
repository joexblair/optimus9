"""idea 59: the three-line union ws3r + ws10r + ws15r under the idea 47 conditions (ws5r, the weakest single line in
idea 51, left out of idea 47's union). Base = every extremum of ws3r, ws10r and ws15r."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3
L3 = ['ws3r', 'ws10r', 'ws15r']
R = H.union(59, 'The union of ws3r, ws10r and ws15r extremums under the idea 47 conditions keeps idea 56 precision and adds ws10r predictions.', L3,
        C2.TR47, C2.PK47, 'any of ws3r / ws10r / ws15r' + C2.TXT47,
        'yes if precision >= 93% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 15 of 17 on both, AND median lead_first >= 357 min on both',
        __file__, lines=L3 + ['ws30r'],
        yes=lambda R: C2.lead_yes(R, 10, 6, 15, {'1min': 357, '3min': 357}) and all(R[w]['precision'] >= 93 for w in H.TABLES))
C3.show()
