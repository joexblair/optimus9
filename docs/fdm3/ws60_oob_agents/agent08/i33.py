"""idea 33 (50-crossed rules): other lines only. Idea 31 with a deeper ws30r fence: trough < 15 / peak > 85."""
import h8, h8b
N = 33
IDEA = 'other lines only: idea 31 with the ws30r state set only by deeper ws30r extrema (trough < 15, peak > 85) raises precision over idea 31 without losing events'
RULE = 'X50b on each of the five lines; the ws30r state from ws30r X50b extrema with value < 15 / > 85'
COND = 'trough: last_deep(ws30r, 85, 15)[t] == -1; peak: == +1'
YES_IF = 'precision >= idea-31 precision + 0.03 (0.728 / 0.722) on both tables AND events_predicted >= 9/17 on both'
def f(tb, srcs=h8.SRC):
    s = h8b.last_deep(tb, 'ws30r', 85.0, 15.0)
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1) or (k == 'peak' and s[t] == 1), srcs)
b = lambda tb: h8b.all_src(tb)
judge = lambda r: r['1min'][0]['precision'] >= 0.728 and r['3min'][0]['precision'] >= 0.722 and all(r[tb][0]['events_predicted'] >= 9 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC), RULE, COND, YES_IF, f, b, judge, 'agent08/i33.py')
