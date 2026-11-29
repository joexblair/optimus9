"""idea 41: HIS 1129 seam jump on ws60r. A fast-line trough known while ws60r is in 23..50 predicts over77 when
ws60r's direction in the 5-10 minutes after its latest 60-min seam was up (peak mirror: ws60r in 50..77, down)."""
import numpy as np
import h10 as H
import h10x as X

N = 41
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when ws60r rose inside the 5-10 '
        'minutes after its latest 60-min seam (HIS 1129 seam jump); peak mirror: ws60r in 50..77 and it fell there')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('fast-line extremum: cross rule (known at the cross back over / under 50, value from the 2 h lookback after '
        'the previous extremum). ws60r post-seam direction: ws60r at the last row <= 10 min after its hh:00:00 seam '
        'minus ws60r at the first row >= 5 min after it (1-min: hh:09 - hh:05; 3-min: hh:09 - hh:06), known at that '
        'last row, carried to later rows until the next hour')
COND = ('trough: 23 <= ws60r[t] < 50 AND latest ws60r post-seam direction > 0 -> over77; peak: 50 < ws60r[t] <= 77 '
        'AND latest post-seam direction < 0 -> under23')
YES = ('on BOTH tables: precision >= base at level (every ws3r/ws5r/ws10r extremum on the far half) + 0.10, '
       'events_predicted >= 8 of 17, held >= 5 of 7 days, AND precision >= idea 7 (ws60r 30-min move >= 5 on the far '
       'half) on that table: 0.895 (1-min) / 0.908 (3-min)')
P7 = {'1min': 0.8953, '3min': 0.9077}


def psd(d, i, k, line='ws60r', tf=60):
    v = X.post_seam_dir(d, line, tf)[i]
    return ((k == H.OVER) & (v > 0)) | ((k == H.UNDER) & (v < 0))


def gen(d):
    i, k, v = X.fast_ex(d)
    m = X.far(d, i, k) & psd(d, i, k)
    return i[m], k[m]


def base(d):
    i, k, v = X.fast_ex(d)
    m = X.far(d, i, k)
    return i[m], k[m]


def yes(R):
    return X.lev_yes(0.10, 8, 5)(R) and all(R[k]['precision'] >= P7[k] for k in ('1min', '3min'))


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes)
