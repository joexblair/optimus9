"""idea 60: ws30r alone (its own peaks and troughs as the predicting extremum): a ws30r trough < 23 that has stood
2 h after it is known (ws30r not below it in between) predicts over77 at that row; mirror: a ws30r peak > 77 that has
stood 2 h predicts under23. One prediction per extremum. Base = every ws30r extremum at its known row."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import numpy as np, helper as H, cond2 as C2, cond3 as C3


def pr(w):
    d, _ = H.get(w); x = d['ws30r']; out = []; W = H.nrows(w, 2)
    for e in H.ex_of(w, 'ws30r', 'rise', 10):
        K = e['known']; t = K + W + 1
        if t >= len(x):
            continue
        seg = x[K:t + 1]
        if e['kind'] == 'trough' and e['val'] < 23 and seg.min() >= e['val']:
            out.append((t, 'over77'))
        elif e['kind'] == 'peak' and e['val'] > 77 and seg.max() <= e['val']:
            out.append((t, 'under23'))
    return out


bs = lambda w: H.to_preds(H.ex_of(w, 'ws30r', 'rise', 10))
R = H.run(60, 'ws30r alone: a deep ws30r trough (< 23) that stands 2 h after it is known predicts an over77 (mirror for a high peak).', ['ws30r'],
          H.rule_text('ws30r', 'trough', 'rise', 10) + ' | ' + H.rule_text('ws30r', 'peak', 'rise', 10),
          'a ws30r trough with val < 23, known at K: if ws30r stays >= the trough value on every row K .. K + 2 h + 1 row, predict over77 at row K + 2 h + 1 row; mirror for a ws30r peak > 77 (ws30r <= the peak value) -> under23; each lasts until the next ws60r-to-oob',
          'yes if precision >= 85% on both tables, precision >= base (every ws30r extremum at its known row) + 10, days_held >= 5 on both, events_predicted >= 8 of 17 on both, AND median lead_first >= 400 min on both',
          __file__, pr, bs, lambda R: C2.lead_yes(R, 10, 5, 8, {'1min': 400, '3min': 400}) and all(R[w]['precision'] >= 85 for w in H.TABLES))
C3.show()
