"""idea 92 (50-crossed rules): ws10r XREF extrema (read against ws30r) under the ws60r spent structure."""
import h8, h8b, h8d
N = 92
IDEA = 'combo ws10r + ws30r + ws60r: the idea-45 rule (ws10r extrema under the ws60r spent structure: 0.938 / 0.929, 14/17 events, lead 527.5 / 526.5) with each ws10r extremum known at its cross of ws30r (XREF, idea 84) instead of its 50 cross, so it predicts earlier with the same precision'
RULE = 'XREF on ws10r vs ws30r (first cross of ws30r or of 50 after a 50 cross; 2 h min / max)'
COND = 'trough: ws60r[t] < 50 and lo[t] < 23; peak: ws60r[t] > 50 and hi[t] > 77 (lo / hi = ws60r running min / max since its last 50 cross); base = every ws10r XREF(ws30r) extremum at ws60r level'
YES_IF = 'precision >= 0.93 on both tables AND events_predicted >= 14/17 on both AND median lead > idea-45 lead (527.5 / 526.5 min) on both'
def f(tb):
    g = h8.get(tb); w = g['d']['ws60r']; lo, hi = h8.seg_ext(tb)
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and w[t] < 50 and lo[t] < 23) or (k == 'peak' and w[t] > 50 and hi[t] > 77), ['ws10r'], h8d.reg_xref(tb, 'ws10r', 'ws30r'))
b = lambda tb: h8b.all_src(tb, ['ws10r'], h8d.reg_xref(tb, 'ws10r', 'ws30r'))
judge = lambda r: r['1min'][0]['median_lead_min'] > 527.5 and r['3min'][0]['median_lead_min'] > 526.5 and all(r[tb][0]['precision'] >= 0.93 and r[tb][0]['events_predicted'] >= 14 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r', 'ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i92.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
