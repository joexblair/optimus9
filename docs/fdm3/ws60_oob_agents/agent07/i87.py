"""idea 87: idea 80 (two lines agree) on a stream whose near gate also opens when ws10r OR ws15r is beyond the fence at T
(idea 66 opened it on ws15r only). Base = every ws3r / ws10r / ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3, cond4 as C4
tr, pk = C4.gate_lines(['ws10r', 'ws15r'])
R = C4.run3(87, 'ws10r beyond the fence also opens the near gate: with the two-line agreement it keeps 97%+ and the gate opens sooner, so the lead passes 370.', tr, pk,
            'the idea 66 prediction stream with the near gate (ws30r est. 2 h OR ws30r oob since its 50 cross) also opened when ws10r[T] OR ws15r[T] > 77 (trough -> over77) / < 23 (peak -> under23) [any of ws3r / ws10r / ws15r' + C2.TXT47 + ']' + C4.AGREE_TXT,
            'yes if precision >= 97% on both tables, precision >= base (every ws3r / ws10r / ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 14 of 17 on both, AND median lead_first >= 370 min on both',
            __file__, C4.yes_std(97, 6, 14, 370), post=lambda w, tg: C3.confirm_alarm(w, tg, 2))
C3.show()
