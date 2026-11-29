"""idea 9: a stronger ws30r side: ws10r trough with ws30r > 60 -> over77, ws10r peak with ws30r < 40 -> under23. Base = ws30r side at 50 (ideas 5+6)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H
H.both(9, 'ws10r extremums with ws30r further from 50 (trough with ws30r > 60, peak with ws30r < 40) predict better than at the 50 split.', 'ws10r',
       lambda w, d, j, e, ex: d['ws30r'][e['known']] > 60, lambda w, d, j, e, ex: d['ws30r'][e['known']] < 40,
       'ws10r trough known at T and ws30r[T] > 60 -> over77; ws10r peak known at T and ws30r[T] < 40 -> under23; each lasts until the next ws60r-to-oob',
       H.STD_YES2.format(b='ws10r troughs with ws30r>50 and peaks with ws30r<50').replace('+ 10 points', '+ 5 points'),
       __file__, lines=['ws10r', 'ws30r'], base_tr=lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50,
       base_pk=lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50, yes=lambda R: H.std_yes(R, 5, 5, 0.25))
