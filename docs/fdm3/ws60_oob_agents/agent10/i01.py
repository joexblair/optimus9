"""idea 1: the extrema of the five lines (cross rule), no condition, against the row prior."""
import numpy as np
import h10 as H

N = 1
IDEA = 'every trough / peak of ws3r..ws30r, with no condition, predicts its ws60r-to-oob better than a random row'
RULE = ("cross rule: a stretch below 50 (cross under 50 to the next cross over 50) finds a trough; it is KNOWN at the "
        "cross over 50; its value = the min of the 2 h lookback ending there, after the previous extremum's row. "
        "Peak: mirror (stretch above 50, known at the cross under 50)")
COND = 'none: every known trough predicts over77, every known peak predicts under23 (5 lines pooled, same row+kind once)'
YES = ('on BOTH tables: precision >= the row prior + 0.10 (the row prior = every in-window row predicting both kinds), '
       'events_predicted >= 8, held on >= 5 of 7 days')


def gen(d):
    I, K = [], []
    for L in H.LINES5:
        e = H.extrema(d, L, 'cross')
        I.append(e['known']); K.append(e['kind'])
    return np.concatenate(I), np.concatenate(K)


def base(d):
    iw = np.flatnonzero(d['in_window'])
    return np.r_[iw, iw], np.r_[np.full(len(iw), H.OVER), np.full(len(iw), H.UNDER)]


if __name__ == '__main__':
    H.run(N, IDEA, list(H.LINES5), RULE, COND, YES, gen, base, 'agent10/i01.py')
    for k in ('1min', '3min'):
        d = H.load(k)
        print(k, ' | '.join('%s %s' % (L, H.score(d, *(lambda e: (e['known'], e['kind']))(H.extrema(d, L, 'cross')))['precision']) for L in H.LINES5))
