"""idea 30: positioning on the x axis - the troughs line up. A fast-line trough predicts over77 when ws10r, ws15r and
ws30r's latest known extrema are troughs too and the four trough rows sit within 60 min of each other, with ws60r on
its far half (23..50). Peak mirror."""
import numpy as np
import h10 as H
import h10x as X

N = 30
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is in 23..50 predicts over77 when the latest known extrema of '
        'ws10r, ws15r and ws30r are troughs and all four trough rows (the trigger and those three) lie within 60 min '
        'of each other on the x axis; peak mirror with ws60r in 50..77')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
RULE = ('cross rule for every line: a stretch below 50 finds a trough, known at the cross back over 50, its row = the '
        'argmin of the 2 h lookback after the previous extremum. The latest known extremum of a line at row t = the '
        'last one with known row <= t')
COND = ('trough: 23 <= ws60r[t] < 50 AND latest extremum of ws10r, ws15r, ws30r at t are troughs AND max - min of the '
        'four trough rows <= 60 min -> over77; peak mirror: 50 < ws60r[t] <= 77, all peaks, rows within 60 min')
YES = ('on BOTH tables: precision >= base at level (every ws3r/ws5r/ws10r extremum known with ws60r on that far half) '
       '+ 0.10, events_predicted >= 8 of 17, held >= 5 of 7 days')

ST = {}


def states(d):
    if d['k'] not in ST:
        ST[d['k']] = {ln: H.state(d, H.extrema(d, ln)) for ln in ('ws10r', 'ws15r', 'ws30r')}
    return ST[d['k']]


def trig(d):
    """fast-line extrema with their own extremum row."""
    I, K, R = [], [], []
    for ln in X.FAST:
        e = H.extrema(d, ln)
        I.append(e['known']); K.append(e['kind']); R.append(e['row'])
    return np.concatenate(I), np.concatenate(K), np.concatenate(R)


def aligned(d, i, k, r, span_min=60, lines=('ws10r', 'ws15r', 'ws30r')):
    S = states(d)
    m = np.ones(len(i), bool)
    lo, hi = r.copy(), r.copy()
    for ln in lines:
        m &= S[ln]['kind'][i] == k
        lo = np.minimum(lo, S[ln]['row'][i]); hi = np.maximum(hi, S[ln]['row'][i])
    return m & ((hi - lo) * d['step'] <= span_min)


def gen(d):
    i, k, r = trig(d)
    m = X.far(d, i, k) & aligned(d, i, k, r)
    return i[m], k[m]


def base(d):
    i, k, r = trig(d)
    m = X.far(d, i, k)
    return i[m], k[m]


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, X.lev_yes(0.10, 8, 5))
