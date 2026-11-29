"""idea 26: beyond the far fence, alone. A fast-line trough known while ws60r < 23 -> over77; peak while ws60r > 77
-> under23. Base: every fast-line extremum, at the same ws60r level."""
import h10x as X

N = 26
IDEA = ('a trough of ws3r/ws5r/ws10r known while ws60r is under 23 predicts over77; a peak known while ws60r is over '
        '77 predicts under23 (no other condition)')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws60r']
RULE = ('cross rule: a stretch below 50 finds a trough, known at the cross back over 50, value = min of the 2 h '
        'lookback after the previous extremum; peak mirror')
COND = 'trough: ws60r[t] < 23 -> over77; peak: ws60r[t] > 77 -> under23 (t = known row)'
YES = ('on BOTH tables: precision >= base at level (every ws3r/ws5r/ws10r extremum, same kind, same ws60r level) + '
       '0.10, events_predicted >= 8 of 17, held >= 5 of 7 days')


def gen(d):
    i, k, v = X.fast_ex(d)
    m = X.beyond(d, i, k)
    return i[m], k[m]


def base(d):
    i, k, v = X.fast_ex(d)
    return i, k


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, X.lev_yes(0.10, 8, 5))
