"""idea 26 (50-crossed rules): other lines only. ws30r's most recent oob cross sets which extremum kind may predict."""
import h8, h8b
N = 26
IDEA = 'other lines only: any X50b trough of the five source lines predicts over77 when ws30r last crossed under 23 more recently than over 77; a peak predicts under23 when ws30r last crossed over 77 more recently than under 23'
RULE = 'X50b on each of the five lines (known at the cross back over / under 50, value = 2 h lookback min / max)'
COND = 'trough: lastoob(ws30r)[t] == -1 (its latest cross of 77/23 was under 23); peak: lastoob(ws30r)[t] == +1'
YES_IF = 'precision >= level base + 0.15 on both tables AND held >= 5/7 on both'
def f(tb, srcs=h8.SRC, ref='ws30r'):
    lo = h8b.last_oob(tb, ref)
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and lo[t] == -1) or (k == 'peak' and lo[t] == 1), srcs)
b = lambda tb, srcs=h8.SRC: h8b.all_src(tb, srcs)
judge = lambda r: h8.lift(r, 0.15, 5)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC), RULE, COND, YES_IF, f, b, judge, 'agent08/i26.py')
