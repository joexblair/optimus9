"""idea 20: an ESTABLISHED ws30r side (the complement of idea 19): ws10r trough, ws30r>50 and ws30r crossed over 50 within the 2 h lookback -> over77; ws10r peak, ws30r<50 and ws30r crossed under 50 within the 2 h lookback -> under23. Base = ideas 5+6."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H
C = {}
def lc(w):
    if w not in C:
        d, _ = H.get(w); C[w] = H.last_cross(d['ws30r'])
    return C[w]
H.both(20, 'ws10r extremums on the ws30r side predict better when ws30r crossed 50 MORE than 2 h before (ws30r has held its side for the whole 2 h lookback).', 'ws10r',
       lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50 and e['known'] - lc(w)[0][e['known']] > H.nrows(w, 2),
       lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50 and e['known'] - lc(w)[1][e['known']] > H.nrows(w, 2),
       'ws10r trough known at T, ws30r[T] > 50 and ws30r\'s last cross over 50 before T - 2 h -> over77; ws10r peak known at T, ws30r[T] < 50 and ws30r\'s last cross under 50 before T - 2 h -> under23; each lasts until the next ws60r-to-oob',
       H.STD_YES2.format(b='ws10r troughs with ws30r>50 and peaks with ws30r<50').replace('+ 10 points', '+ 5 points').replace('25%', '20%'),
       __file__, lines=['ws10r', 'ws30r'], base_tr=lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50,
       base_pk=lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50, yes=lambda R: H.std_yes(R, 5, 5, 0.20))
