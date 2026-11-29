"""idea 1: every ws15r trough (close rule, 2 h lookback) predicts an over77; base = every in-window row predicts over77."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H
L = 'ws15r'
def preds(w):
    d, _ = H.get(w)
    ex = H.extrema(d[L], H.nrows(w, 2), 'close')
    return H.to_preds(ex, keep=lambda j, e: e['kind'] == 'trough')
H.run(1, 'Every ws15r trough predicts an over77 (no depth condition).', [L],
      'cross under 50 starts a trough search; trough = lowest ws15r over the 2 h lookback (not before the row after the previous peak); known at the row ws15r crosses back over 50',
      'each ws15r trough -> predict over77 at its known row; lasts until the next ws60r-to-oob',
      'yes if precision >= base (every row predicts over77) + 10 points on both tables and days_held >= 5 on both',
      __file__, preds, lambda w: H.row_base(w, ('over77',)),
      lambda R: H.std_yes(R, 10, 5, 0.0))
