"""idea 18: ws15r has turned with ws10r: ws10r trough, ws30r>50 and ws15r's last KNOWN extremum is a trough -> over77; ws10r peak, ws30r<50 and ws15r's last known extremum is a peak -> under23. Base = ideas 5+6."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H
S = {}
def st(w):
    if w not in S:
        d, _ = H.get(w); S[w] = H.state_arrays(len(d['ws15r']), H.ex_of(w, 'ws15r', 'rise', 10))
    return S[w]
H.both(18, 'ws10r extremums on the ws30r side predict better when ws15r\'s last known extremum is the same kind (ws15r has also made its trough / peak).', 'ws10r',
       lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50 and st(w)['kind'][e['known']] == -1,
       lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50 and st(w)['kind'][e['known']] == 1,
       'ws10r trough known at T, ws30r[T] > 50 and the last ws15r extremum known at or before T is a trough -> over77; ws10r peak known at T, ws30r[T] < 50 and the last ws15r extremum known by T is a peak -> under23 (ws15r extremums: rise rule, 10 points, 2 h lookback); each lasts until the next ws60r-to-oob',
       H.STD_YES2.format(b='ws10r troughs with ws30r>50 and peaks with ws30r<50').replace('+ 10 points', '+ 5 points').replace('25%', '20%'),
       __file__, lines=['ws10r', 'ws15r', 'ws30r'], base_tr=lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50,
       base_pk=lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50, yes=lambda R: H.std_yes(R, 5, 5, 0.20))
