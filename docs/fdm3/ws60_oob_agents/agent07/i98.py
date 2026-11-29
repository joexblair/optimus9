"""idea 98: the first alarm (idea 70: the first prediction of each kind in each ws30r stretch, no second line) on the
idea 90 stream (ws15r gate + widened alternation). Base = every ws3r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
R = C4.run3(98, 'The first alarm per ws30r stretch on the idea 90 stream reaches 15+ events at a 380+ min lead and 93%.', C4.tr90, C4.pk90,
            C4.TXT90.format(lines='ws3r / ws10r / ws15r') + C3.FA_TXT,
            'yes if precision >= 93% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 15 of 17 on both, AND median lead_first >= 380 min on both',
            __file__, C4.yes_std(93, 6, 15, 380), post=lambda w, tg: C3.first_alarm(w, sorted(set((t, k) for t, k, _ in tg))))
C3.show()
