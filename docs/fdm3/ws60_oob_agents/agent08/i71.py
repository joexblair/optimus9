"""idea 71 (50-crossed rules): other lines only: idea 68 (majority state) with ws15r AND ws30r both moving with ws10r."""
import h8, h8b, h8c, i68
N = 71
IDEA = 'other lines only, combo ws10r + ws15r + ws30r: the idea-68 rule (majority of the three ws30r states) where BOTH slower lines move with ws10r across its extremum: a ws10r trough predicts over77 when ws15r and ws30r are each higher at the known row than at the trough row; a peak when both are lower'
RULE = 'X50b on ws10r; ws30r states lag_oob(77, 23), rel_depth, stretch_dur (majority)'
COND = 'trough: majority == -1 and ws30r[t] > ws30r[loc] and ws15r[t] > ws15r[loc]; peak: majority == +1 and both lower; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= 0.90 on both tables AND events_predicted >= 13/17 on both AND held >= 6/7 on both'
def f(tb):
    s = i68.maj(tb); d = h8.get(tb)['d']; v = d['ws30r']; u = d['ws15r']
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1 and v[t] > v[e['loc']] and u[t] > u[e['loc']]) or (k == 'peak' and s[t] == 1 and v[t] < v[e['loc']] and u[t] < u[e['loc']]), ['ws10r'])
b = lambda tb: h8b.all_src(tb, ['ws10r'])
judge = h8c.judge_vs({'1min': 0.90, '3min': 0.90}, 13, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws15r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i71.py')
