"""idea 41 (50-crossed rules): other lines only, combo ws10r + ws15r + ws30r: idea 38 plus ws15r's last extremum agreeing."""
import h8, h8b
N = 41
IDEA = 'other lines only, combo ws10r + ws15r + ws30r: the idea-38 rule plus the last known X50b extremum of ws15r being the same kind (a ws10r trough predicts over77 only while ws15r last known extremum is a trough and the ws30r state is -1; peaks mirrored) raises the idea-38 precision'
RULE = 'X50b on ws10r and ws15r; ws30r state = lag_oob(ws30r, 77, 23) as in idea 35'
COND = 'trough: lag_oob(ws30r)[t] == -1 and lastext(ws15r).kind[t] == trough; peak: lag_oob(ws30r)[t] == +1 and lastext(ws15r).kind[t] == peak; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= idea-38 precision + 0.05 (0.856 / 0.861) on both tables AND events_predicted >= 10/17 on both AND held >= 6/7 on both'
def f(tb):
    s = h8b.lag_oob(tb, 'ws30r'); k15 = h8b.lastext(tb, 'ws15r')[0]
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1 and k15[t] == -1) or (k == 'peak' and s[t] == 1 and k15[t] == 1), ['ws10r'])
b = lambda tb: h8b.all_src(tb, ['ws10r'])
judge = lambda r: r['1min'][0]['precision'] >= 0.856 and r['3min'][0]['precision'] >= 0.861 and all(r[tb][0]['events_predicted'] >= 10 and h8.held(*r[tb]) >= 6 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws15r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i41.py')
