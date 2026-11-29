"""idea 35 (50-crossed rules): other lines only. Idea 31 with the ws30r depth read over its whole stretch since the last 50 cross."""
import h8, h8b
N = 35
IDEA = 'other lines only: idea 31, but the ws30r state reads the depth over the whole stretch since its last 50 cross (not only the 2 h lookback): any X50b trough of the five lines predicts over77 when ws30r last crossed back over 50 after going under 23 (and has not since crossed back under 50 after going over 77); a peak mirrors it'
RULE = 'X50b on each of the five lines (2 h lookback); the ws30r state is updated at its 50 crosses from its min / max since the previous 50 cross (the 2 h lookback read as a minimum length)'
COND = 'trough: lag_oob(ws30r)[t] == -1; peak: lag_oob(ws30r)[t] == +1'
YES_IF = 'precision >= idea-31 precision (0.698 / 0.692) on both tables AND events_predicted >= 10/17 on both AND held >= 6/7 on both'
def f(tb, srcs=h8.SRC, ref='ws30r', hi=77.0, lo=23.0):
    s = h8b.lag_oob(tb, ref, hi, lo)
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1) or (k == 'peak' and s[t] == 1), srcs)
b = lambda tb, srcs=h8.SRC: h8b.all_src(tb, srcs)
judge = lambda r: r['1min'][0]['precision'] >= 0.698 and r['3min'][0]['precision'] >= 0.692 and all(r[tb][0]['events_predicted'] >= 10 and h8.held(*r[tb]) >= 6 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC), RULE, COND, YES_IF, f, b, judge, 'agent08/i35.py')
