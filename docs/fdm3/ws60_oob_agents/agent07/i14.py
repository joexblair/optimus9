"""idea 14 (x-axis positioning): the ws10r extremum sits AFTER ws30r's last cross of 50 on the side: trough row after ws30r's last cross over 50 (ws30r>50 at the known row) -> over77; peak row after ws30r's last cross under 50 (ws30r<50) -> under23. Base = ideas 5+6."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H
C = {}
def lc(w):
    if w not in C:
        d, _ = H.get(w); C[w] = H.last_cross(d['ws30r'])
    return C[w]
H.both(14, 'ws10r extremums on the ws30r side predict better when the extremum sits after ws30r crossed 50 (ws30r crossed first, then ws10r made its extremum).', 'ws10r',
       lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50 and e['at'] > lc(w)[0][e['known']],
       lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50 and e['at'] > lc(w)[1][e['known']],
       'ws10r trough known at T, ws30r[T] > 50 and the trough row > the row of ws30r\'s last cross over 50 -> over77; ws10r peak known at T, ws30r[T] < 50 and the peak row > the row of ws30r\'s last cross under 50 -> under23; each lasts until the next ws60r-to-oob',
       H.STD_YES2.format(b='ws10r troughs with ws30r>50 and peaks with ws30r<50').replace('+ 10 points', '+ 5 points').replace('25%', '20%'),
       __file__, lines=['ws10r', 'ws30r'], base_tr=lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50,
       base_pk=lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50, yes=lambda R: H.std_yes(R, 5, 5, 0.20))
