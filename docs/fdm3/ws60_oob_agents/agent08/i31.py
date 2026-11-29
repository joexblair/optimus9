"""idea 31 (50-crossed rules): other lines only. The ws30r state lagged to its own known extrema (idea 26 fix)."""
import h8, h8b
N = 31
IDEA = 'other lines only: any X50b trough of the five source lines predicts over77 when ws30r last KNOWN deep extremum (X50b, known at its 50 cross) was a trough under 23; a peak predicts under23 when it was a peak over 77 (the idea-26 state, but it changes only when the ws30r extremum is known)'
RULE = 'X50b on each of the five lines; the ws30r state from ws30r X50b extrema with value < 23 / > 77'
COND = 'trough: last_deep(ws30r)[t] == -1; peak: last_deep(ws30r)[t] == +1; base = every X50b extremum of the five lines at ws60r level'
YES_IF = 'precision >= level base + 0.15 on both tables AND held >= 5/7 on both AND events_predicted >= 8/17 on both'
def f(tb, srcs=h8.SRC, ref='ws30r'):
    s = h8b.last_deep(tb, ref)
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1) or (k == 'peak' and s[t] == 1), srcs)
b = lambda tb, srcs=h8.SRC: h8b.all_src(tb, srcs)
judge = lambda r: h8.lift(r, 0.15, 5) and all(r[tb][0]['events_predicted'] >= 8 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC), RULE, COND, YES_IF, f, b, judge, 'agent08/i31.py')
