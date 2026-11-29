"""idea 78 (50-crossed rules): the ws3r + ws60r structure (idea 48) joined with the ws60r-free idea 57 (ws10r + ws30r)."""
import h8, h8b, h8d, i23
N = 78
IDEA = 'combo ws3r + ws10r + ws30r + ws60r: the union of idea 48 (ws3r X50b extrema under the ws60r spent structure, 15/17 events, misses the 09-29 08:00 same-kind repeat) and idea 57 (ws10r X50b extrema under the ws30r state + direction read, the only rule that predicted that repeat) predicts 16+ events with the idea-48 precision'
RULE = 'X50b on ws3r and ws10r; ws60r lo / hi since its last 50 cross; ws30r lag_oob(77, 23) + rel_depth agree; ws30r direction from the extremum row'
COND = 'a prediction from either rule: (ws3r trough, ws60r < 50 and lo < 23) or (ws3r peak, ws60r > 50 and hi > 77) or (ws10r trough, st55 == -1 and ws30r[t] > ws30r[loc]) or (ws10r peak, st55 == +1 and ws30r[t] < ws30r[loc]); base = every ws3r and ws10r X50b extremum at ws60r level'
YES_IF = 'events_predicted >= 16/17 on both tables AND precision >= 0.94 on both AND held >= 6/7 on both'
f = lambda tb: i23.f(tb, ['ws3r']) + h8d.dir_preds(tb, h8d.st55(tb))
b = lambda tb: h8b.all_src(tb, ['ws3r', 'ws10r'])
judge = lambda r: all(r[tb][0]['events_predicted'] >= 16 and r[tb][0]['precision'] >= 0.94 and h8.held(*r[tb]) >= 6 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws3r', 'ws10r', 'ws30r', 'ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i78.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
