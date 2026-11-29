"""idea 64 (50-crossed rules): other lines only: ws30r one-row direction at the ws10r known row (vs idea 57's span from loc)."""
import h8, h8b, h8c, i55
N = 64
IDEA = 'other lines only, combo ws10r + ws30r: idea 57 with the ws30r direction read over the last row only (ws30r[t] > ws30r[t-1] for a ws10r trough known at t, < for a peak) instead of from the ws10r extremum row; under the idea-55 ws30r state'
RULE = 'X50b on ws10r; ws30r states as in idea 55'
COND = 'trough: idea-55 state == -1 and ws30r[t] > ws30r[t-1]; peak: state == +1 and ws30r[t] < ws30r[t-1]; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= idea-57 precision (0.944 / 0.933) on both tables AND events_predicted >= 12/17 on both AND held >= 6/7 on both'
def f(tb):
    s = i55.st(tb); w = h8.get(tb)['d']['ws30r']
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1 and w[t] > w[t - 1]) or (k == 'peak' and s[t] == 1 and w[t] < w[t - 1]), ['ws10r'])
b = lambda tb: h8b.all_src(tb, ['ws10r'])
judge = h8c.judge_vs({'1min': 0.944, '3min': 0.933}, 12, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i64.py')
