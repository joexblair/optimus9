"""idea 5: idea 4 with the faster ws10r as the peak line: a ws10r peak (10-point fall) with ws30r < 50 predicts an under23."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H
H.single(5, 'A ws10r peak known at its 10-point fall, with ws30r below 50 at that row, predicts an under23.', 'ws10r', 'peak',
         lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50,
         'ws10r peak known at row T and ws30r[T] < 50 -> predict under23 at T; lasts until the next ws60r-to-oob',
         H.STD_YES.format(b='all ws10r peaks, same rule'), __file__, lines=['ws10r', 'ws30r'])
