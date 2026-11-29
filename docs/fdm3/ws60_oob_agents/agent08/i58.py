"""idea 58 (50-crossed rules): other lines only, positioning ALONE: ws30r direction across the ws10r extremum, no ws30r state."""
import h8, h8b, h8c
N = 58
IDEA = 'other lines only, combo ws10r + ws30r, positioning alone: a ws10r X50b trough predicts over77 when ws30r is higher at the row the trough becomes known than at the row it sits on; a peak predicts under23 when ws30r is lower at the known row than at the peak row (no ws30r state)'
RULE = 'X50b on ws10r (loc = its row, t = the 50 cross where it is known)'
COND = 'trough: ws30r[t] > ws30r[loc]; peak: ws30r[t] < ws30r[loc]; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= level base + 0.20 on both tables AND held >= 6/7 on both AND events_predicted >= 10/17 on both'
def f(tb, srcs=('ws10r',), ref='ws30r'):
    w = h8.get(tb)['d'][ref]
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and w[t] > w[e['loc']]) or (k == 'peak' and w[t] < w[e['loc']]), list(srcs))
b = lambda tb, srcs=('ws10r',): h8b.all_src(tb, list(srcs))
judge = lambda r: h8.lift(r, 0.20, 6) and all(r[tb][0]['events_predicted'] >= 10 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i58.py')
