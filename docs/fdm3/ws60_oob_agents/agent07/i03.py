"""idea 3: a ws15r trough known early (rise rule, +10 off the 2 h low) while ws30r is above 50 predicts an over77."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H
L, C = 'ws15r', 'ws30r'
def ex(w):
    d, _ = H.get(w); return H.extrema(d[L], H.nrows(w, 2), 'rise', X=10)
def pr(w):
    d, _ = H.get(w); c = d[C]
    return H.to_preds(ex(w), keep=lambda j, e: e['kind'] == 'trough' and c[e['known']] > 50)
H.run(3, 'A ws15r trough known at its 10-point rise, with ws30r above 50 at that row, predicts an over77.', [L, C],
      'cross under 50 starts a trough search; candidate = lowest ws15r over the 2 h lookback (not before the row after the previous peak); known at the first row ws15r >= candidate + 10 (else at the cross back over 50); one trough per search',
      'ws15r trough known at row T and ws30r[T] > 50 -> predict over77 at T; lasts until the next ws60r-to-oob',
      'yes if precision >= base (all ws15r troughs, same rule) + 10 points on both tables, days_held >= 5 on both, events_predicted >= 15% of events on both',
      __file__, pr, lambda w: H.to_preds(ex(w), keep=lambda j, e: e['kind'] == 'trough'),
      lambda R: H.std_yes(R, 10, 5, 0.15))
