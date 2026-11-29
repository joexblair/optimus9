"""idea 78: the two-line union ws3r + ws10r under the idea 47 conditions (the one pair of the three idea 59 lines not
yet tested; ws15r left out). Base = every ws3r / ws10r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
L2 = ['ws3r', 'ws10r']
R = C4.run3(78, 'ws3r + ws10r under the idea 47 rule: without ws15r the union is more precise than idea 59 and keeps its events.', C2.TR47, C2.PK47,
            'any of ws3r / ws10r' + C2.TXT47 + '; each lasts until the next ws60r-to-oob',
            'yes if precision >= 93.5% on both tables, precision >= base (every ws3r / ws10r extremum) + 10, days_held >= 6 on both, events_predicted >= 15 of 17 on both, AND median lead_first >= 330 min on both',
            __file__, C4.yes_std(93.5, 6, 15, 330), Ls=L2)
C3.show()
