"""idea 82 (50-crossed rules): idea 48 (ws3r + ws60r structure) with the X50 reading of the ws3r extrema."""
import h8, h8d
N = 82
IDEA = 'combo ws3r + ws60r: the idea-48 rule (ws3r extrema under the ws60r spent structure) with the X50 reading of a new extremum for each peak and trough (the lookback starts no earlier than the previous extremum, so every 50 cross makes one) predicts earlier than X50b'
RULE = 'X50 on ws3r: known at the 50 cross; min / max over [max(t - 2 h, previous extremum row), t]'
COND = 'trough: ws60r[t] < 50 and lo[t] < 23; peak: ws60r[t] > 50 and hi[t] > 77 (lo / hi = ws60r running min / max since its last 50 cross); base = every ws3r X50 extremum at ws60r level'
YES_IF = 'precision >= 0.95 on both tables AND events_predicted >= 15/17 on both AND median lead > idea-48 lead (536 / 519 min) on both'
def f(tb):
    g = h8.get(tb); w = g['d']['ws60r']; lo, hi = h8.seg_ext(tb); out = []
    for e in h8.X(tb, 'ws3r', 'x50'):
        t = e['t']
        if e['kind'] == 'trough' and w[t] < 50 and lo[t] < 23:
            out.append((t, 'over77'))
        if e['kind'] == 'peak' and w[t] > 50 and hi[t] > 77:
            out.append((t, 'under23'))
    return out
b = lambda tb: h8.P(h8.X(tb, 'ws3r', 'x50'))
judge = lambda r: r['1min'][0]['median_lead_min'] > 536 and r['3min'][0]['median_lead_min'] > 519 and all(r[tb][0]['precision'] >= 0.95 and r[tb][0]['events_predicted'] >= 15 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws3r', 'ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i82.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
