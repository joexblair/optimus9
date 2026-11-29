"""idea 29: idea 28 (last ws60r-to-oob the other kind), with ws30r as the confirmer inside the fence. Rows where
ws60r is beyond the far fence (trough ws60r < 23 / peak ws60r > 77) pass as in idea 26; rows where ws60r is inside
23..77 also need ws30r >= 65 (trough) / <= 35 (peak)."""
import numpy as np
import h10 as H
import h10x as X

N = 29
IDEA = ('a trough of ws3r/ws5r/ws10r predicts over77 when the last ws60r-to-oob was an under23 AND (ws60r is still '
        'under 23 OR ws30r >= 65); peak mirror: last was over77 AND (ws60r over 77 OR ws30r <= 35) -> under23')
LINES = ['ws3r', 'ws5r', 'ws10r', 'ws30r', 'ws60r']
RULE = ('fast-line extremum: cross rule (known at the cross back over / under 50, value from the 2 h lookback after '
        'the previous extremum). Last ws60r-to-oob = data.py events() at a row <= t')
COND = ('trough: last ws60r-to-oob is under23 AND (ws60r[t] < 23 OR (23 <= ws60r[t] <= 77 AND ws30r[t] >= 65)) -> '
        'over77; peak: last is over77 AND (ws60r[t] > 77 OR (23 <= ws60r[t] <= 77 AND ws30r[t] <= 35)) -> under23')
YES = ('on BOTH tables: precision >= base at level (every ws3r/ws5r/ws10r extremum) + 0.10 AND precision >= 0.98, '
       'events_predicted >= 15 of 17, held >= 5 of 7 days')


def gen(d):
    i, k, v = X.fast_ex(d)
    alt = d['last_ev'][i] == -k
    m = alt & (X.beyond(d, i, k) | (X.infence(d, i) & X.pos(d, i, k, lines=('ws30r',))))
    return i[m], k[m]


def base(d):
    i, k, v = X.fast_ex(d)
    return i, k


if __name__ == '__main__':
    X.go(N, IDEA, LINES, RULE, COND, YES, gen, base, X.lev_yes(0.10, 15, 5, prec=0.98))
