"""idea 12: ws10r extremum with BOTH ws15r and ws30r on the side (trough: both > 50; peak: both < 50). Base = ws30r side only (ideas 5+6)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H
H.both(12, 'ws10r extremums with both ws15r and ws30r on the side (above 50 for a trough, below 50 for a peak) predict better than with ws30r alone.', 'ws10r',
       lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50 and d['ws15r'][e['known']] > 50,
       lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50 and d['ws15r'][e['known']] < 50,
       'ws10r trough known at T with ws15r[T] > 50 and ws30r[T] > 50 -> over77; ws10r peak known at T with ws15r[T] < 50 and ws30r[T] < 50 -> under23; each lasts until the next ws60r-to-oob',
       H.STD_YES2.format(b='ws10r troughs with ws30r>50 and peaks with ws30r<50').replace('+ 10 points', '+ 5 points'),
       __file__, lines=['ws10r', 'ws15r', 'ws30r'], base_tr=lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50,
       base_pk=lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50, yes=lambda R: H.std_yes(R, 5, 5, 0.25))
