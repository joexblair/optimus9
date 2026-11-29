"""idea 96 (50-crossed rules): other lines only: idea 84 plus x-axis order: ws30r made its 2 h low before the ws10r trough."""
import numpy as np
import h8, h8b, h8d
N = 96
IDEA = 'other lines only, combo ws10r + ws30r, the positioning of the lines on the x axis with respect to each other: the idea-84 rule, and a ws10r trough predicts over77 only when the ws30r 2 h low (at the known row) sits on an earlier row than the ws10r trough (ws30r turned first); a peak only when the ws30r 2 h high sits before the ws10r peak'
RULE = 'XREF on ws10r vs ws30r (loc = the ws10r extremum row, t = its known row); ws30r 2 h low / high row = argmin / argmax of ws30r over [t - 2 h, t]'
COND = 'trough: st55 == -1 and ws30r[t] > ws30r[loc] and argmin(ws30r[t-L..t]) < loc; peak: st55 == +1 and ws30r[t] < ws30r[loc] and argmax(ws30r[t-L..t]) < loc; base = every ws10r XREF(ws30r) extremum at ws60r level'
YES_IF = 'precision >= 0.95 on both tables AND events_predicted >= 12/17 on both AND median lead >= 426 min on both'
def f(tb):
    g = h8.get(tb); s = h8d.st55(tb); w = g['d']['ws30r']; L = g['L']
    def c(t, k, e, ln):
        a = max(0, t - L); seg = w[a:t + 1]
        if k == 'trough':
            return s[t] == -1 and w[t] > w[e['loc']] and a + int(np.argmin(seg)) < e['loc']
        return s[t] == 1 and w[t] < w[e['loc']] and a + int(np.argmax(seg)) < e['loc']
    return h8b.src_preds(tb, c, ['ws10r'], h8d.reg_xref(tb, 'ws10r', 'ws30r'))
b = lambda tb: h8b.all_src(tb, ['ws10r'], h8d.reg_xref(tb, 'ws10r', 'ws30r'))
judge = lambda r: all(r[tb][0]['precision'] >= 0.95 and r[tb][0]['events_predicted'] >= 12 and (r[tb][0]['median_lead_min'] or 0) >= 426 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i96.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
