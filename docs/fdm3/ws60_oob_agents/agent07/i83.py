"""idea 83: the idea 66 stream, one alarm of each kind per ws30r stretch at the 2nd prediction of that kind in the
stretch, from any line (the same line may give both): a second prediction, not a second line. Base = every ws3r /
ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
R = C4.run3(83, 'A second prediction from any line (not a second line) as the confirmation on the idea 66 stream comes sooner than idea 80 and keeps 95%+.', C3.gate66_tr, C3.gate66_pk,
            'the idea 66 prediction stream [any of ws3r / ws10r / ws15r' + C2.TXT47 + C3.TXT66 + '], then inside each ws30r stretch (between two ws30r crosses of 50) one prediction of each kind, at the known row of the 2nd extremum giving that kind in the stretch (any of the three lines, the same line may give both); each lasts until the next ws60r-to-oob',
            'yes if precision >= 95% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 14 of 17 on both, AND median lead_first >= 370 min on both',
            __file__, C4.yes_std(95, 6, 14, 370), post=lambda w, tg: C4.nth_alarm(w, tg, 2))
C3.show()
