"""idea 11: higher trough / lower peak on ws10r: a ws10r trough above the previous ws10r trough -> over77; a ws10r peak below the previous ws10r peak -> under23. Base = every ws10r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H
def prev_same(ex, j):
    for i in range(j - 1, -1, -1):
        if ex[i]['kind'] == ex[j]['kind']:
            return ex[i]
    return None
H.both(11, 'A ws10r trough higher than the previous ws10r trough predicts an over77; a ws10r peak lower than the previous ws10r peak predicts an under23.', 'ws10r',
       lambda w, d, j, e, ex: prev_same(ex, j) is not None and e['val'] > prev_same(ex, j)['val'],
       lambda w, d, j, e, ex: prev_same(ex, j) is not None and e['val'] < prev_same(ex, j)['val'],
       'ws10r trough known at T with val > the previous ws10r trough val -> over77 at T; ws10r peak known at T with val < the previous ws10r peak val -> under23 at T; each lasts until the next ws60r-to-oob',
       H.STD_YES2.format(b='every ws10r trough and peak, same rule'), __file__)
