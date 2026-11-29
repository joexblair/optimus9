"""idea 63 (50-crossed rules): other lines only, positioning in x (HIS note): ws30r turns inside the ws10r swing."""
import numpy as np
import h8, h8b, h8c, i55
N = 63
IDEA = 'other lines only, combo ws10r + ws30r, x-axis positioning: under the idea-55 ws30r state, a ws10r X50b trough predicts over77 when ws30r made its own low INSIDE the ws10r swing, i.e. the ws30r min over [the previous ws10r peak row, the trough known row t] sits strictly between the two ends (ws30r fell then rose while ws10r went down and back up); a peak mirrors it with the ws30r max'
RULE = 'X50b on ws10r; p = the row of the previous ws10r X50b peak (trough for a peak), t = the known row; ws30r states as in idea 55'
COND = 'trough: idea-55 state == -1 and p < argmin(ws30r[p..t]) < t; peak: state == +1 and p < argmax(ws30r[p..t]) < t; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= idea-57 precision (0.944 / 0.933) on both tables AND events_predicted >= 12/17 on both AND held >= 6/7 on both'
def inside(tb, ref='ws30r', src='ws10r'):
    w = h8.get(tb)['d'][ref]; ex = h8.X(tb, src, 'x50b'); ok = {}
    prev = {'trough': None, 'peak': None}
    for e in ex:
        other = 'peak' if e['kind'] == 'trough' else 'trough'
        p = prev[other]
        if p is not None and e['t'] - p >= 2:
            seg = w[p:e['t'] + 1]
            j = int(np.argmin(seg)) if e['kind'] == 'trough' else int(np.argmax(seg))
            ok[(e['t'], e['kind'])] = 0 < j < len(seg) - 1
        prev[e['kind']] = e['loc']
    return ok
def f(tb, ref='ws30r'):
    s = i55.st(tb); ok = inside(tb, ref)
    return h8b.src_preds(tb, lambda t, k, e, ln: ok.get((t, k), False) and ((k == 'trough' and s[t] == -1) or (k == 'peak' and s[t] == 1)), ['ws10r'])
b = lambda tb: h8b.all_src(tb, ['ws10r'])
judge = h8c.judge_vs({'1min': 0.944, '3min': 0.933}, 12, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i63.py')
