"""idea 28 (50-crossed rules): other lines only, combo ws30r + ws15r: the idea-27 gate plus ws15r's own last oob cross agreeing."""
import h8, h8b
N = 28
IDEA = 'other lines only, combo ws30r + ws15r: a ws30r X50b trough predicts over77 when BOTH ws30r and ws15r last crossed under 23 more recently than over 77; a ws30r peak predicts under23 when both last crossed over 77'
RULE = 'X50b on ws30r'
COND = 'trough: lastoob(ws30r)[t] == -1 and lastoob(ws15r)[t] == -1; peak: both == +1; base = every ws30r X50b extremum at ws60r level'
YES_IF = 'precision >= idea-27 precision + 0.05 (0.80) on both tables AND events_predicted >= 8/17 on both AND held >= 5/7 on both'
def f(tb):
    a = h8b.last_oob(tb, 'ws30r'); c = h8b.last_oob(tb, 'ws15r')
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and a[t] == -1 and c[t] == -1) or (k == 'peak' and a[t] == 1 and c[t] == 1), ['ws30r'])
b = lambda tb: h8b.all_src(tb, ['ws30r'])
judge = lambda r: all(r[tb][0]['precision'] is not None and r[tb][0]['precision'] >= 0.80 and r[tb][0]['events_predicted'] >= 8 and h8.held(*r[tb]) >= 5 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws15r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i28.py')
