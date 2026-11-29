"""idea 57 (50-crossed rules): other lines only, positioning (HIS note): ws30r moves with ws10r across the ws10r extremum."""
import h8, h8b, h8c, i55
N = 57
IDEA = 'other lines only, combo ws10r + ws30r, the position of ws30r relative to the ws10r extremum: the idea-55 rule, and a ws10r trough predicts over77 only when ws30r is higher at the row the trough becomes known than at the row the trough sits on (ws30r rose with ws10r); a peak only when ws30r fell from the peak row to the known row'
RULE = 'X50b on ws10r (loc = the row the extremum sits on, t = the 50 cross row it is known); ws30r states as in idea 55'
COND = 'trough: idea-55 state == -1 and ws30r[t] > ws30r[loc]; peak: state == +1 and ws30r[t] < ws30r[loc]; base = every ws10r X50b extremum at ws60r level. A per-line breakdown of the idea-55 state, run before this entry: ws3r 64/84, ws5r 58/78, ws10r 45/52, ws15r 26/34, ws30r 31/38 (1min)'
YES_IF = 'precision >= idea-55 precision (0.865 / 0.902) on both tables AND events_predicted >= 11/17 on both AND held >= 6/7 on both'
def f(tb):
    s = i55.st(tb); w = h8.get(tb)['d']['ws30r']
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1 and w[t] > w[e['loc']]) or (k == 'peak' and s[t] == 1 and w[t] < w[e['loc']]), ['ws10r'])
b = lambda tb: h8b.all_src(tb, ['ws10r'])
judge = h8c.judge_vs({'1min': 0.865, '3min': 0.902}, 11, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i57.py')
