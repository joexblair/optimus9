"""idea 7: ws5r extremum on the ws30r side: ws5r trough (10-pt rise) with ws30r>50 -> over77; ws5r peak (10-pt fall) with ws30r<50 -> under23."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H
H.both(7, 'A ws5r trough with ws30r above 50 predicts an over77, and a ws5r peak with ws30r below 50 predicts an under23.', 'ws5r',
       lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50, lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50,
       'ws5r trough known at T and ws30r[T] > 50 -> over77 at T; ws5r peak known at T and ws30r[T] < 50 -> under23 at T; each lasts until the next ws60r-to-oob',
       H.STD_YES2.format(b='every ws5r trough and peak, same rule'), __file__, lines=['ws5r', 'ws30r'])
