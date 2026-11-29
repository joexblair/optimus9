"""idea 94: the idea 90 rule (two lines agree, the alternation widened by a long previous ws30r stretch) on the pair
ws10r + ws15r only, so the two agreeing lines are always these two. Base = every ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
LS = ['ws10r', 'ws15r']
R = C4.run3(94, 'The idea 90 rule on the pair ws10r + ws15r (both lines must give the kind in the ws30r stretch) is 97%+ reliable at 13+ events and a 300+ min lead.', C4.tr90, C4.pk90,
            C4.TXT90.format(lines='ws10r / ws15r') + ', then inside each ws30r stretch (between two ws30r crosses of 50) one prediction of each kind, at the known row of the first extremum that makes it both ws10r and ws15r giving that kind in the stretch; each lasts until the next ws60r-to-oob',
            'yes if precision >= 97% on both tables, precision >= base (every ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 13 of 17 on both, AND median lead_first >= 300 min on both',
            __file__, C4.yes_std(97, 6, 13, 300), Ls=LS, post=lambda w, tg: C3.confirm_alarm(w, tg, 2))
C3.show()
