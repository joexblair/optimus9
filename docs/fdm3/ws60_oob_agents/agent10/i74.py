"""idea 74: HIS 1129 seam jump, both parts together: the ws60r step ON its latest 60-min seam AND its direction in the
5-10 minutes after that seam (idea 41's read) both point to the predicted side, over the whole fence."""
import numpy as np
import h10 as H
import h10x as X
import h10y as Y

N = 74
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..77 predicts over77 when ws60r\'s step on its latest '
        '60-min seam row was up AND ws60r rose inside the 5-10 minutes after its latest 60-min seam; peak mirror '
        '(step down AND fell) -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('cross rule on the trigger. Seam step = ws60r[s] - ws60r[s-1], s = latest row at or before t holding a 60-min '
        'seam. Post-seam direction = h10x.post_seam_dir(d, ws60r, 60, 5, 10): x[last row with minutes since seam <= '
        '10] - x[first row with minutes since seam >= 5] in the latest completed window, carried forward')
COND = 'trough: 23 <= ws60r[t] <= 77 AND seam step > 0 AND post-seam direction > 0 -> over77; peak: both < 0'
YES = ('on BOTH tables: precision >= idea 67 precision on that table + 0.05 (0.881 / 0.864), events_predicted >= 15 '
       'of 17, held >= 6 of 7 days')
P67 = {'1min': 0.8309, '3min': 0.8136}


def gen(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    st = Y.seam_step(d, 'ws60r', 60)[i]
    pd_ = X.post_seam_dir(d, 'ws60r', 60)[i]
    s = X.sg(k)
    m = X.infence(d, i) & (s * st > 0) & (s * pd_ > 0)
    return i[m], k[m]


def base(d):
    i, k, r, v, l = Y.ex_rows(d, X.FAST)
    m = X.infence(d, i)
    return i[m], k[m]


def yes(R):
    return all(R[k]['precision'] is not None and R[k]['precision'] >= P67[k] + 0.05 and R[k]['events_predicted'] >= 15
               and R[k]['days_held'] >= 6 for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
