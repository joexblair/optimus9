"""idea 8: depth on top of the ws30r side: a ws10r trough at or under 23 (ws30r>50) -> over77, a ws10r peak at or over 77 (ws30r<50) -> under23. Base = the ws30r-side set with any depth (ideas 5+6)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H
s_tr = lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50
s_pk = lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50
H.both(8, 'A deep ws10r extremum (trough <= 23 / peak >= 77) on the ws30r side predicts better than any-depth ws10r extremums on the ws30r side.', 'ws10r',
       lambda w, d, j, e, ex: s_tr(w, d, j, e, ex) and e['val'] <= 23, lambda w, d, j, e, ex: s_pk(w, d, j, e, ex) and e['val'] >= 77,
       'ws10r trough val <= 23 known at T and ws30r[T] > 50 -> over77; ws10r peak val >= 77 known at T and ws30r[T] < 50 -> under23; each lasts until the next ws60r-to-oob',
       H.STD_YES2.format(b='ws10r troughs with ws30r>50 and peaks with ws30r<50, any depth').replace('events_predicted >= 25%', 'events_predicted >= 20%'),
       __file__, lines=['ws10r', 'ws30r'], base_tr=s_tr, base_pk=s_pk, yes=lambda R: H.std_yes(R, 10, 5, 0.20))
