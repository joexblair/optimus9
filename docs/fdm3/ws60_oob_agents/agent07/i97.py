"""idea 97: alarms that alternate in kind on the idea 90 stream: no ws30r stretch; after an over77 alarm the next must
be under23 and vice versa; the two agreeing lines are counted since the last alarm, so a far-side prediction of one line
and a near-side prediction of another can agree. Base = every ws3r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
R = C4.run3(97, 'Alternating two-line alarms (counted since the last alarm, across the ws30r stretches) come sooner than idea 90 and stay 97%+.', C4.tr90, C4.pk90,
            C4.TXT90.format(lines='ws3r / ws10r / ws15r') + C4.ALT_ALARM_TXT,
            'yes if precision >= 97% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 15 of 17 on both, AND median lead_first >= 370 min on both',
            __file__, C4.yes_std(97, 6, 15, 370), post=lambda w, tg: C4.alt_alarm(w, tg, 2))
C3.show()
