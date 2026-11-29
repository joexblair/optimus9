"""idea 89 (50-crossed rules): other lines only: idea 84 plus the HIS 1129 seam jump of ws10r confirming its extremum."""
import h8, h8b, h8d
N = 89
IDEA = 'other lines only, combo ws10r + ws30r, the seam jump (HIS 1129): the idea-84 rule, and a ws10r trough predicts only when the last post-seam direction of ws10r known at its known row is up (the 5-10 min after a ws10r seam show the line rising); a peak only when that direction is down'
RULE = 'XREF on ws10r vs ws30r; seam_intent(ws10r) = sign of ws10r[rk] - ws10r[r1] at its last 10-min seam read known at or before t (r1 = first row after the seam, rk = last row <= 10 min after it, >= 5 min)'
COND = 'trough: st55 == -1 and ws30r[t] > ws30r[loc] and seam_intent(ws10r)[t] == +1; peak: st55 == +1 and ws30r[t] < ws30r[loc] and seam_intent(ws10r)[t] == -1; base = every ws10r XREF(ws30r) extremum at ws60r level'
YES_IF = 'precision >= 0.96 on both tables AND events_predicted >= 12/17 on both AND median lead >= 400 min on both'
def f(tb):
    s = h8d.st55(tb); w = h8.get(tb)['d']['ws30r']; si = h8b.seam_intent(tb, 'ws10r'); r = h8d.reg_xref(tb, 'ws10r', 'ws30r')
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1 and w[t] > w[e['loc']] and si[t] == 1) or (k == 'peak' and s[t] == 1 and w[t] < w[e['loc']] and si[t] == -1), ['ws10r'], r)
b = lambda tb: h8b.all_src(tb, ['ws10r'], h8d.reg_xref(tb, 'ws10r', 'ws30r'))
judge = lambda r: all(r[tb][0]['precision'] >= 0.96 and r[tb][0]['events_predicted'] >= 12 and (r[tb][0]['median_lead_min'] or 0) >= 400 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i89.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
