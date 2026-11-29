"""idea 73 (50-crossed rules): other lines only: idea 57 with the X50 extremum reading (lookback starts no earlier than the previous extremum)."""
import h8, h8b, h8c, i55
N = 73
IDEA = 'other lines only, combo ws10r + ws30r: the idea-57 rule with the other reading of "a new extremum for each peak and trough": ws10r extrema by rule X50 (the 2 h lookback starts no earlier than the previous extremum row) instead of X50b; the ws30r states stay as in idea 55 (X50b values)'
RULE = 'X50 on ws10r (known at its 50 cross; min / max over [max(t - 2 h, previous extremum row), t]); ws30r states as in idea 55'
COND = 'trough: idea-55 state == -1 and ws30r[t] > ws30r[loc]; peak: state == +1 and ws30r[t] < ws30r[loc]; base = every ws10r X50 extremum at ws60r level'
YES_IF = 'precision >= 0.92 on both tables AND events_predicted >= 12/17 on both AND held >= 6/7 on both (the idea-57 result within 0.02 precision, same events)'
def f(tb, rule='x50'):
    s = i55.st(tb); w = h8.get(tb)['d']['ws30r']
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1 and w[t] > w[e['loc']]) or (k == 'peak' and s[t] == 1 and w[t] < w[e['loc']]), ['ws10r'], rule)
b = lambda tb: h8b.all_src(tb, ['ws10r'], 'x50')
judge = h8c.judge_vs({'1min': 0.92, '3min': 0.92}, 12, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i73.py')
