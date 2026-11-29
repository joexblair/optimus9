"""idea 22: the idea 21 conditions with ws15r as the extremum line. Base = ws15r extremums on an established ws30r side."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond21 as C
H.both(22, 'The idea 21 conditions (established ws30r side + shallow last far-side ws30r extremum) hold with ws15r as the extremum line.', 'ws15r',
       C.full_tr, C.full_pk, C.TXT.format(L='ws15r'),
       'yes if precision >= base (ws15r extremum on an established ws30r side) + 5 points on both tables, days_held >= 5 on both (a perfect day holds), events_predicted >= 15% of events on both',
       __file__, lines=['ws15r', 'ws30r'], base_tr=C.est_tr, base_pk=C.est_pk, yes=lambda R: H.std_yes(R, 5, 5, 0.15))
