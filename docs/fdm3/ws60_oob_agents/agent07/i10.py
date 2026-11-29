"""idea 10: ws30r has no known peak since its last trough: ws10r trough with ws30r>50 and ws30r's last KNOWN extremum a trough -> over77; mirror for peaks. Base = ideas 5+6 set."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H
S = {}
def st(w):
    if w not in S:
        d, _ = H.get(w); S[w] = H.state_arrays(len(d['ws30r']), H.ex_of(w, 'ws30r', 'rise', 10))
    return S[w]
H.both(10, 'ws10r extremums on the ws30r side predict better when ws30r has not yet made its own known extremum of the same kind since crossing 50 (ws30r last known extremum is a trough for an over77, a peak for an under23).', 'ws10r',
       lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50 and st(w)['kind'][e['known']] == -1,
       lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50 and st(w)['kind'][e['known']] == 1,
       'ws10r trough known at T, ws30r[T] > 50 and the last ws30r extremum known at or before T (rise rule, 10 points, 2 h lookback) is a trough -> over77; mirror: ws10r peak, ws30r[T] < 50, last ws30r extremum a peak -> under23; each lasts until the next ws60r-to-oob',
       H.STD_YES2.format(b='ws10r troughs with ws30r>50 and peaks with ws30r<50').replace('+ 10 points', '+ 5 points'),
       __file__, lines=['ws10r', 'ws30r'], base_tr=lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50,
       base_pk=lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50, yes=lambda R: H.std_yes(R, 5, 5, 0.25))
