"""idea 15: ws30r as the extremum line, ws15r as the side: ws30r trough (10-pt rise) with ws15r > 50 -> over77; ws30r peak (10-pt fall) with ws15r < 50 -> under23. Base = every ws30r extremum, same rule."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H
H.both(15, 'A ws30r trough with ws15r above 50 predicts an over77, and a ws30r peak with ws15r below 50 predicts an under23.', 'ws30r',
       lambda w, d, j, e, ex: d['ws15r'][e['known']] > 50, lambda w, d, j, e, ex: d['ws15r'][e['known']] < 50,
       'ws30r trough known at T and ws15r[T] > 50 -> over77; ws30r peak known at T and ws15r[T] < 50 -> under23; each lasts until the next ws60r-to-oob',
       H.STD_YES2.format(b='every ws30r trough and peak, same rule'), __file__, lines=['ws30r', 'ws15r'])
