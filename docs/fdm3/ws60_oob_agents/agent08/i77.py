"""idea 77 (50-crossed rules): other lines only: idea 55 state + ws30r 2 h change as the direction read."""
import numpy as np
import h8, h8b, h8c, h8d
N = 77
IDEA = 'other lines only, combo ws10r + ws30r: the idea-55 ws30r state (lag_oob and relative depth agree) with the direction read taken over the 2 h lookback instead of from the trough row: a ws10r X50b trough predicts over77 when the state is -1 and ws30r[t] > ws30r[t - 2 h]; a peak mirrors it (ws30r[t] < ws30r[t - 2 h])'
RULE = 'X50b on ws10r; ws30r lag_oob(77, 23) and rel_depth (X50b values); 2 h = 120 rows (1min) / 40 rows (3min)'
COND = 'trough: st55[t] == -1 and ws30r[t] > ws30r[t-L]; peak: st55[t] == +1 and ws30r[t] < ws30r[t-L]; base = every ws10r X50b extremum at ws60r level. Row diagnostic before this entry: sign(ws30r[t] - ws30r[t-L]) matches the next event on 6296/9907 = 0.636 rows (1min), 2102/3303 = 0.636 (3min)'
YES_IF = 'precision >= idea-57 precision (0.944 / 0.933) on both tables AND events_predicted >= 12/17 on both AND median lead >= idea-57 lead (383.5 / 397.5 min) on both'
def f(tb):
    s = h8d.st55(tb); w = h8.get(tb)['d']['ws30r']; L = h8.get(tb)['L']
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1 and w[t] > w[max(0, t - L)]) or (k == 'peak' and s[t] == 1 and w[t] < w[max(0, t - L)]), ['ws10r'])
b = lambda tb: h8b.all_src(tb, ['ws10r'])
judge = lambda r: r['1min'][0]['precision'] >= 0.944 and r['3min'][0]['precision'] >= 0.933 and all(r[tb][0]['events_predicted'] >= 12 for tb in r) and r['1min'][0]['median_lead_min'] >= 383.5 and r['3min'][0]['median_lead_min'] >= 397.5
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i77.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
