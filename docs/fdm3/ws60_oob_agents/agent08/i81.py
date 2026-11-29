"""idea 81 (50-crossed rules): other lines only: the idea-68 majority state + ws30r level on the far side of 50 + direction."""
import h8, h8b, h8d
N = 81
IDEA = 'other lines only, combo ws10r + ws30r: the idea-68 rule (majority of the three ws30r states + the ws30r direction read) plus the idea-80 positioning (a ws10r trough only while ws30r is above 50 at its known row, a peak only while ws30r is below 50) removes the idea-68 wrong predictions and keeps 13+ events'
RULE = 'X50b on ws10r; ws30r states lag_oob(77, 23), rel_depth (X50b values), stretch_dur (majority 2 of 3)'
COND = 'trough: maj3 == -1 and ws30r[t] > 50 and ws30r[t] > ws30r[loc]; peak: maj3 == +1 and ws30r[t] < 50 and ws30r[t] < ws30r[loc]; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= 0.92 on both tables AND events_predicted >= 13/17 on both AND held >= 6/7 on both'
def f(tb):
    s = h8d.maj3(tb); w = h8.get(tb)['d']['ws30r']
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1 and w[t] > 50 and w[t] > w[e['loc']]) or (k == 'peak' and s[t] == 1 and w[t] < 50 and w[t] < w[e['loc']]), ['ws10r'])
b = lambda tb: h8b.all_src(tb, ['ws10r'])
judge = lambda r: all(r[tb][0]['precision'] >= 0.92 and r[tb][0]['events_predicted'] >= 13 and h8.held(*r[tb]) >= 6 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i81.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
