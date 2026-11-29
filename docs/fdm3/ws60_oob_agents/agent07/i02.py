"""idea 2: a SHALLOW ws30r trough (lowest value > 23, never under 23) predicts an over77; base = every ws30r trough."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H
L = 'ws30r'
def ex(w):
    d, _ = H.get(w); return H.extrema(d[L], H.nrows(w, 2), 'close')
H.run(2, 'A shallow ws30r trough (its lowest value stays above 23) predicts an over77.', [L],
      'cross under 50 starts a trough search; trough = lowest ws30r over the 2 h lookback (not before the row after the previous peak); known at the row ws30r crosses back over 50',
      'ws30r trough with val > 23 -> predict over77 at its known row; lasts until the next ws60r-to-oob',
      'yes if precision >= base (all ws30r troughs) + 10 points on both tables, days_held >= 5 on both, events_predicted >= 15% of events on both',
      __file__, lambda w: H.to_preds(ex(w), keep=lambda j, e: e['kind'] == 'trough' and e['val'] > 23),
      lambda w: H.to_preds(ex(w), keep=lambda j, e: e['kind'] == 'trough'),
      lambda R: H.std_yes(R, 10, 5, 0.15))
