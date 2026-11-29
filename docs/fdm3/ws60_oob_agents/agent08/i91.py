"""idea 91 (50-crossed rules): ws3r + ws60r structure, vetoed by the ws30r state, joined with idea 84."""
import h8, h8b, h8d, i23
N = 91
IDEA = 'combo ws3r + ws10r + ws30r + ws60r: idea 48 (ws3r extrema under the ws60r spent structure) where the idea-55 ws30r state does not say the other side (a ws3r peak is dropped while st55 == -1, a trough while st55 == +1), joined with the idea-84 predictions (ws10r XREF extrema, st55 + direction read), predicts the 09-29 08:00 repeat and reaches 16/17 events'
RULE = 'X50b on ws3r; XREF on ws10r vs ws30r; ws60r lo / hi since its last 50 cross; ws30r lag_oob(77, 23) + rel_depth (X50b) agree'
COND = '(ws3r trough, ws60r < 50 and lo < 23 and st55 != +1) or (ws3r peak, ws60r > 50 and hi > 77 and st55 != -1) or (ws10r XREF trough, st55 == -1 and ws30r[t] > ws30r[loc]) or (ws10r XREF peak, st55 == +1 and ws30r[t] < ws30r[loc]); base = every ws3r X50b and ws10r XREF extremum at ws60r level'
YES_IF = 'events_predicted >= 16/17 on both tables AND precision >= 0.95 on both AND held >= 6/7 on both'
def f(tb):
    s = h8d.st55(tb); keep = []
    for t, side in i23.f(tb, ['ws3r']):
        if (side == 'under23' and s[t] != -1) or (side == 'over77' and s[t] != 1):
            keep.append((t, side))
    return keep + h8d.dir_preds(tb, s, rule=h8d.reg_xref(tb, 'ws10r', 'ws30r'))
b = lambda tb: h8b.all_src(tb, ['ws3r']) + h8b.all_src(tb, ['ws10r'], h8d.reg_xref(tb, 'ws10r', 'ws30r'))
judge = lambda r: all(r[tb][0]['events_predicted'] >= 16 and r[tb][0]['precision'] >= 0.95 and h8.held(*r[tb]) >= 6 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws3r', 'ws10r', 'ws30r', 'ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i91.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
