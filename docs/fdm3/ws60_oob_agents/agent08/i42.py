"""idea 42 (50-crossed rules): other lines only, combo ws10r + ws30r: idea 38 with only deep ws10r extrema."""
import h8, h8b
N = 42
IDEA = 'other lines only, combo ws10r + ws30r, the depth of the predicting extremum: the idea-38 rule restricted to deep ws10r extrema (trough 2 h min < 23, peak 2 h max > 77) raises the idea-38 precision'
RULE = 'X50b on ws10r (value = 2 h lookback min / max); ws30r state = lag_oob(ws30r, 77, 23) as in idea 35'
COND = 'trough: val < 23 and lag_oob(ws30r)[t] == -1; peak: val > 77 and lag_oob(ws30r)[t] == +1; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= idea-38 precision + 0.05 (0.856 / 0.861) on both tables AND events_predicted >= 10/17 on both AND held >= 6/7 on both'
def f(tb, lo=23.0, hi=77.0):
    s = h8b.lag_oob(tb, 'ws30r')
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and e['val'] < lo and s[t] == -1) or (k == 'peak' and e['val'] > hi and s[t] == 1), ['ws10r'])
b = lambda tb: h8b.all_src(tb, ['ws10r'])
judge = lambda r: r['1min'][0]['precision'] >= 0.856 and r['3min'][0]['precision'] >= 0.861 and all(r[tb][0]['events_predicted'] >= 10 and h8.held(*r[tb]) >= 6 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i42.py')
