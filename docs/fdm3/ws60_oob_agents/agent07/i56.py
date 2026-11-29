"""idea 56: the two-line union ws3r + ws15r under the idea 47 conditions (near side OR far side), a three-line combo
ws3r + ws15r + ws30r. Base = every extremum of ws3r and ws15r."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3
R = H.union(56, 'The union of ws3r and ws15r extremums under the idea 47 conditions keeps the ws3r event count and the ws15r lead.', ['ws3r', 'ws15r'],
        C2.TR47, C2.PK47, 'any of ws3r / ws15r' + C2.TXT47,
        'yes if precision >= 92% on both tables, precision >= base (every ws3r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 15 of 17 on both, AND median lead_first >= 330 min on both',
        __file__, lines=['ws3r', 'ws15r', 'ws30r'],
        yes=lambda R: C2.lead_yes(R, 10, 6, 15, {'1min': 330, '3min': 330}) and all(R[w]['precision'] >= 92 for w in H.TABLES))
C3.show()
