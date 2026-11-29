"""idea 16: idea 5+6 with a later-known extremum (20-point rise / fall instead of 10). Base = every ws10r extremum at 20 points."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H
REF = {'1min': 67.5, '3min': 70.6}   # ideas 5+6 (10-point rule) precision
H.both(16, 'ws10r extremums known at a 20-point move off the 2 h extremum, on the ws30r side, predict better than at a 10-point move.', 'ws10r',
       lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50, lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50,
       'ws10r trough known at T (20-point rise) and ws30r[T] > 50 -> over77; ws10r peak known at T (20-point fall) and ws30r[T] < 50 -> under23; each lasts until the next ws60r-to-oob',
       'yes if precision >= ideas 5+6 precision + 5 points (>= 72.5% on 1min, >= 75.6% on 3min), days_held >= 5 vs its own base on both, events_predicted >= 25% on both',
       __file__, lines=['ws10r', 'ws30r'], X=20,
       yes=lambda R: all(R[w]['precision'] >= REF[w] + 5 for w in H.TABLES) and H.std_yes(R, -100, 5, 0.25))
