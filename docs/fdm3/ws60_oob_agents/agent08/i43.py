"""idea 43 (50-crossed rules): the seam jump on ws60r: source extrema read against ws60r's last post-seam direction."""
import h8, h8b
N = 43
IDEA = 'the seam jump on ws60r: any X50b trough of the five source lines predicts over77 when ws60r last post-seam direction (its 60-min seam, read 5-10 min after it) was up; a peak predicts under23 when it was down'
RULE = 'X50b on each of the five lines; ws60r intent = sign(ws60r[rk] - ws60r[r1]) at its last hh:00 seam (r1 = first row read after the seam, rk = last row read <= 10 min after it), known at rk'
COND = 'trough: seam_intent(ws60r)[t] == +1; peak: seam_intent(ws60r)[t] == -1'
YES_IF = 'precision >= level base + 0.15 on both tables AND held >= 5/7 on both'
def f(tb, srcs=h8.SRC):
    s = h8b.seam_intent(tb, 'ws60r')
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == 1) or (k == 'peak' and s[t] == -1), srcs)
b = lambda tb, srcs=h8.SRC: h8b.all_src(tb, srcs)
judge = lambda r: h8.lift(r, 0.15, 5)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC) + ['ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i43.py')
