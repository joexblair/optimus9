"""idea 24: the idea 21 conditions on the union of ws3r, ws5r, ws10r and ws15r extremums. Base = the same union on an established ws30r side."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond21 as C
Ls = ['ws3r', 'ws5r', 'ws10r', 'ws15r']
H.union(24, 'The idea 21 conditions applied to every ws3r, ws5r, ws10r and ws15r extremum keep their precision and predict more events earlier.', Ls,
        C.full_tr, C.full_pk, C.TXT.format(L='any of ws3r / ws5r / ws10r / ws15r'),
        'yes if precision >= base (the same four-line union on an established ws30r side) + 10 points on both tables, days_held >= 5 on both (a perfect day holds), events_predicted >= 20% of events on both',
        __file__, lines=Ls + ['ws30r'], base_tr=C.est_tr, base_pk=C.est_pk, yes=lambda R: H.std_yes(R, 10, 5, 0.20))
