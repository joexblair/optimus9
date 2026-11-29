"""idea 4: the mirror of idea 3 - a ws15r peak known early (fall rule, -10 off the 2 h high) while ws30r is below 50 predicts an under23."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H
L, C = 'ws15r', 'ws30r'
def ex(w):
    d, _ = H.get(w); return H.extrema(d[L], H.nrows(w, 2), 'rise', X=10)
def pr(w):
    d, _ = H.get(w); c = d[C]
    return H.to_preds(ex(w), keep=lambda j, e: e['kind'] == 'peak' and c[e['known']] < 50)
H.run(4, 'A ws15r peak known at its 10-point fall, with ws30r below 50 at that row, predicts an under23.', [L, C],
      'cross over 50 starts a peak search; candidate = highest ws15r over the 2 h lookback (not before the row after the previous trough); known at the first row ws15r <= candidate - 10 (else at the cross back under 50); one peak per search',
      'ws15r peak known at row T and ws30r[T] < 50 -> predict under23 at T; lasts until the next ws60r-to-oob',
      'yes if precision >= base (all ws15r peaks, same rule) + 10 points on both tables, days_held >= 5 on both, events_predicted >= 15% of events on both',
      __file__, pr, lambda w: H.to_preds(ex(w), keep=lambda j, e: e['kind'] == 'peak'),
      lambda R: H.std_yes(R, 10, 5, 0.15))
