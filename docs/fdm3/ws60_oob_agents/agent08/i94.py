"""idea 94 (50-crossed rules): other lines only: idea 84 on deep ws10r extrema only (trough < 23, peak > 77)."""
import h8, h8b, h8d
N = 94
IDEA = 'other lines only, combo ws10r + ws30r, the depth of the predicting extremum: the idea-84 rule restricted to deep ws10r extrema (an XREF trough below 23, an XREF peak above 77)'
RULE = 'XREF on ws10r vs ws30r (2 h min / max, known at the first cross of ws30r or of 50); deep = trough val < 23, peak val > 77'
COND = 'trough: val < 23 and st55 == -1 and ws30r[t] > ws30r[loc]; peak: val > 77 and st55 == +1 and ws30r[t] < ws30r[loc]; base = every ws10r XREF(ws30r) extremum at ws60r level'
YES_IF = 'precision >= 0.94 on both tables AND events_predicted >= 11/17 on both AND median lead >= 500 min on both'
def f(tb):
    s = h8d.st55(tb); w = h8.get(tb)['d']['ws30r']
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and e['val'] < 23 and s[t] == -1 and w[t] > w[e['loc']]) or (k == 'peak' and e['val'] > 77 and s[t] == 1 and w[t] < w[e['loc']]), ['ws10r'], h8d.reg_xref(tb, 'ws10r', 'ws30r'))
b = lambda tb: h8b.all_src(tb, ['ws10r'], h8d.reg_xref(tb, 'ws10r', 'ws30r'))
judge = lambda r: all(r[tb][0]['precision'] >= 0.94 and r[tb][0]['events_predicted'] >= 11 and (r[tb][0]['median_lead_min'] or 0) >= 500 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i94.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
