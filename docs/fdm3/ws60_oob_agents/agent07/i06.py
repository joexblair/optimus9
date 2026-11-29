"""idea 6: the mirror of idea 5: a ws10r trough (10-point rise) with ws30r > 50 predicts an over77."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H
H.single(6, 'A ws10r trough known at its 10-point rise, with ws30r above 50 at that row, predicts an over77.', 'ws10r', 'trough',
         lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50,
         'ws10r trough known at row T and ws30r[T] > 50 -> predict over77 at T; lasts until the next ws60r-to-oob',
         H.STD_YES.format(b='all ws10r troughs, same rule'), __file__, lines=['ws10r', 'ws30r'])
