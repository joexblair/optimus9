"""idea 84: idea 80 (two lines agree on the idea 66 stream) with ws5r back in the line set (ws3r / ws5r / ws10r /
ws15r): the second line comes sooner. Base = every ws3r / ws5r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
R = C4.run3(84, 'Idea 80 with ws5r back in: the second line comes sooner and the lead grows past 370 at 95%+.', C3.gate66_tr, C3.gate66_pk,
            'the idea 66 prediction stream on four lines [any of ws3r / ws5r / ws10r / ws15r' + C2.TXT47 + C3.TXT66 + ']' + C4.AGREE_TXT,
            'yes if precision >= 95% on both tables, precision >= base (every ws3r / ws5r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 14 of 17 on both, AND median lead_first >= 370 min on both',
            __file__, C4.yes_std(95, 6, 14, 370), Ls=C2.LS4, post=lambda w, tg: C3.confirm_alarm(w, tg, 2))
C3.show()
