"""idea 37 (50-crossed rules): other lines only. The state from the mean of the five source lines (their joint depth)."""
import h8, h8b
N = 37
IDEA = 'other lines only: the joint depth of all five lines sets the state: any X50b trough of the five lines predicts over77 when the mean of ws3r ws5r ws10r ws15r ws30r last crossed back over 50 after going under 23 in that stretch; a peak predicts under23 when the mean last crossed back under 50 after going over 77'
RULE = 'X50b on each of the five lines; state = lag_oob(mean of the five lines, 77, 23), updated at the mean line 50 crosses from its min / max since its previous 50 cross'
COND = 'trough: lag_oob(mean5)[t] == -1; peak: lag_oob(mean5)[t] == +1'
YES_IF = 'precision >= idea-35 precision (0.729) on both tables AND events_predicted >= 10/17 on both AND held >= 6/7 on both'
def f(tb, srcs=h8.SRC, hi=77.0, lo=23.0):
    h8b.mean5(tb); s = h8b.lag_oob(tb, 'mean5', hi, lo)
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1) or (k == 'peak' and s[t] == 1), srcs)
b = lambda tb: h8b.all_src(tb)
judge = lambda r: all(r[tb][0]['precision'] >= 0.729 and r[tb][0]['events_predicted'] >= 10 and h8.held(*r[tb]) >= 6 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC), RULE, COND, YES_IF, f, b, judge, 'agent08/i37.py')
