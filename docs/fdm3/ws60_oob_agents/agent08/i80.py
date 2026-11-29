"""idea 80 (50-crossed rules): other lines only: ws10r extremum on the far side of ws30r's 50 (ws30r level + direction)."""
import h8, h8b, h8d
N = 80
IDEA = 'other lines only, combo ws10r + ws30r, positioning of the lines with respect to each other, no state: a ws10r X50b trough predicts over77 when ws30r is above 50 at the row the trough is known AND ws30r rose from the trough row to the known row; a ws10r peak predicts under23 when ws30r is below 50 and fell'
RULE = 'X50b on ws10r (loc = the row the extremum sits on, t = its known row)'
COND = 'trough: ws30r[t] > 50 and ws30r[t] > ws30r[loc]; peak: ws30r[t] < 50 and ws30r[t] < ws30r[loc]; base = every ws10r X50b extremum at ws60r level. Row diagnostic before this entry: ws30r > 50 at a row matches a next over77 on 5602/9908 = 0.565 rows (1min)'
YES_IF = 'precision >= 0.75 on both tables AND events_predicted >= 10/17 on both AND held >= 5/7 on both'
def f(tb):
    w = h8.get(tb)['d']['ws30r']
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and w[t] > 50 and w[t] > w[e['loc']]) or (k == 'peak' and w[t] < 50 and w[t] < w[e['loc']]), ['ws10r'])
b = lambda tb: h8b.all_src(tb, ['ws10r'])
judge = lambda r: all(r[tb][0]['precision'] >= 0.75 and r[tb][0]['events_predicted'] >= 10 and h8.held(*r[tb]) >= 5 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i80.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
