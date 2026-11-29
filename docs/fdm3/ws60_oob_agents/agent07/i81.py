"""idea 81: idea 80 (two lines agree on the ws15r-gate stream) with the far-side wait at 1 h in place of 2 h.
Base = every ws3r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
tr, pk = C4.g66(h=1)
R = C4.run3(81, 'Idea 80 with the far wait at 1 h: the two-line agreement absorbs the 1 h wait\'s wrong predictions and the lead grows past 380.', tr, pk,
            'the idea 66 prediction stream with the far-side wait at 1 h [any of ws3r / ws10r / ws15r extremum known at T predicts when EITHER the near rule holds [' + C2.TXT41 + C3.TXT66 + '] OR the far-side rule holds [trough with ws30r[T] < 50, the last ws30r extremum known by T a trough < 23 known more than 1 h before T, not undercut since -> over77; mirror for a peak -> under23]]' + C4.AGREE_TXT,
            'yes if precision >= 95% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 14 of 17 on both, AND median lead_first >= 380 min on both',
            __file__, C4.yes_std(95, 6, 14, 380), post=lambda w, tg: C3.confirm_alarm(w, tg, 2))
C3.show()
