"""idea 8: idea 7's far-half set + ws30r's latest known extremum is the same kind (a trough for over77)."""
import numpy as np
import h10 as H
from i02 import all_ex
from i06 import toward
from i07 import far

N = 8
IDEA = ('idea 7 (far half + ws60r moving >= 5 toward) plus: ws30r\'s latest known extremum is the same kind as the '
        'prediction (a trough for over77, a peak for under23)')
RULE = ('cross rule for every line (as idea 1); ws30r\'s latest known extremum = its last cross-rule extremum with '
        'known row <= t')
COND = 'idea 7 condition AND state(ws30r).kind[t] == prediction kind'
YES = ('on BOTH tables: precision >= base (idea 7 itself: far half + toward >= 5) + 0.10, events_predicted >= 8, '
       'held on >= 5 of 7 days')


def gen(d):
    i, k, v, _ = all_ex(d)
    s30 = H.state(d, H.extrema(d, 'ws30r', 'cross'))
    m = far(d, i, k) & (toward(d, i, k) >= 5) & (s30['kind'][i] == k)
    return i[m], k[m]


def base(d):
    i, k, v, _ = all_ex(d)
    m = far(d, i, k) & (toward(d, i, k) >= 5)
    return i[m], k[m]


if __name__ == '__main__':
    H.run(N, IDEA, ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], RULE, COND, YES, gen, base, 'agent10/i08.py')
    # steering: features of correct vs wrong in the idea-7 set
    for kk in ('1min', '3min'):
        d = H.load(kk)
        i, k, v, l = all_ex(d)
        m = far(d, i, k) & (toward(d, i, k) >= 5) & d['in_window'][i] & (d['nxt'][i] >= 0)
        i, k, v, l = i[m], k[m], v[m], l[m]
        ok = d['ev_k'][d['nxt'][i]] == k
        s60 = H.state(d, H.extrema(d, 'ws60r', 'cross'))
        feats = {}
        sg = np.where(k == H.OVER, 1, -1)
        for ln in H.LINES6:
            feats[ln + '_x'] = sg * (d[ln][i] - 50)                 # + = on the predicted side of 50
        feats['ws60r_lastext_depth'] = np.abs(s60['val'][i] - 50)
        feats['ws60r_lastext_same'] = (s60['kind'][i] == k).astype(float)
        feats['n_lines_pred_side'] = sum((sg * (d[ln][i] - 50) > 0).astype(int) for ln in H.LINES5)
        print(kk, 'n', len(i), 'ok', ok.sum(), ' | '.join('%s ok %.1f wrong %.1f' % (f, np.mean(x[ok]), np.mean(x[~ok])) for f, x in feats.items()))
