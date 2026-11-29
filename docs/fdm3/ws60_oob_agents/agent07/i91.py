"""idea 91 (the seam jump, HIS 1129): on the idea 90 stream, ws30r's post-jump direction stands in for the second line:
inside each ws30r stretch one alarm of each kind, at the first prediction where a second line has given that kind OR
ws30r's last post-jump direction (its own 30-min seam, 10 min) points to that kind. Base = every ws3r / ws10r / ws15r
extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
R = C4.run3(91, 'The ws30r post-jump direction (seam jump) confirms the first line\'s prediction as well as a second line does, so the alarm comes sooner at 97%+.', C4.tr90, C4.pk90,
            C4.TXT90.format(lines='ws3r / ws10r / ws15r') + ', then inside each ws30r stretch (between two ws30r crosses of 50) one prediction of each kind, at the known row of the first extremum where EITHER it makes two different lines giving that kind in the stretch OR ' + C3.PJ_TXT + ' is up (over77) / down (under23); each lasts until the next ws60r-to-oob',
            'yes if precision >= 97% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 15 of 17 on both, AND median lead_first >= 370 min on both',
            __file__, C4.yes_std(97, 6, 15, 370), post=lambda w, tg: C4.seam_or_second(w, tg))
C3.show()
