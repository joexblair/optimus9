"""idea 46 (50-crossed rules): combo ws10r + ws30r + ws60r: idea 45 plus the idea-35 ws30r state agreeing."""
import h8, h8b
N = 46
IDEA = 'combo ws10r + ws30r + ws60r: the idea-45 rule (ws10r extrema, idea-23 ws60r structure) plus the idea-35 ws30r state agreeing (trough also needs lag_oob(ws30r) == -1, peak +1) removes the 09-28 wrong predictions and keeps the events'
RULE = 'X50b on ws10r; ws60r structure as in idea 23; ws30r state = lag_oob(ws30r, 77, 23)'
COND = 'trough: ws60r[t] < 50 and lo[t] < 23 and lag_oob(ws30r)[t] == -1; peak: ws60r[t] > 50 and hi[t] > 77 and lag_oob(ws30r)[t] == +1; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= 0.97 on both tables AND events_predicted >= 13/17 on both AND held >= 6/7 on both'
def f(tb, srcs=('ws10r',)):
    g = h8.get(tb); w = g['d']['ws60r']; lo, hi = h8.seg_ext(tb); s = h8b.lag_oob(tb, 'ws30r')
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and w[t] < 50 and lo[t] < 23 and s[t] == -1) or (k == 'peak' and w[t] > 50 and hi[t] > 77 and s[t] == 1), list(srcs))
b = lambda tb, srcs=('ws10r',): h8b.all_src(tb, list(srcs))
judge = lambda r: all(r[tb][0]['precision'] >= 0.97 and r[tb][0]['events_predicted'] >= 13 and h8.held(*r[tb]) >= 6 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r', 'ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i46.py')
