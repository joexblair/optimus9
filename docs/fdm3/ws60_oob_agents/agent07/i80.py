"""idea 80 (two lines agree on the ws15r-gate stream): the idea 73 agreement (one prediction of each kind per ws30r
stretch, at the row a second line gives the same kind) on idea 66's stream (idea 59 + ws15r beyond the fence opens the
near gate), which had the longest stable lead. Base = every ws3r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
R = C4.run3(80, 'Two lines agree on the idea 66 stream: the agreement keeps 95%+ and the ws15r gate lengthens the lead past idea 73.', C3.gate66_tr, C3.gate66_pk,
            'the idea 66 prediction stream [any of ws3r / ws10r / ws15r' + C2.TXT47 + C3.TXT66 + '], then inside each ws30r stretch (between two ws30r crosses of 50) one prediction of each kind, at the known row of the first extremum that makes it two different lines giving that kind in the stretch; each lasts until the next ws60r-to-oob',
            'yes if precision >= 95% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 14 of 17 on both, AND median lead_first >= 340 min on both',
            __file__, C4.yes_std(95, 6, 14, 340), post=lambda w, tg: C3.confirm_alarm(w, tg, 2))
C3.show()
