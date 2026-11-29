"""idea 23 (50-crossed rules): ONLY the spent / armed structure, no fitted threshold (no 8/92, no band, no 20)."""
import h8
N = 23
IDEA = 'a source trough predicts over77 while ws60r is under 50 and the under23 is spent (ws60r went under 23 since its last cross under 50, so under23 cannot count until ws60r crosses over 50); a source peak mirrors it. No other threshold'
RULE = 'X50b on each of the five lines'
COND = 'trough: ws60r[t] < 50 and lo[t] < 23 (lo = ws60r running min since its last cross under 50); peak: ws60r[t] > 50 and hi[t] > 77'
YES_IF = 'precision >= level base + 0.30 on both tables AND held >= 6/7 on both AND events_predicted >= 15/17 on both AND median lead >= 200 min on both (the idea-21 bar)'
def f(tb, srcs=h8.SRC):
    g = h8.get(tb); w = g['d']['ws60r']; lo, hi = h8.seg_ext(tb); out = []
    for ln in srcs:
        for e in h8.X(tb, ln, 'x50b'):
            t = e['t']
            if e['kind'] == 'trough' and w[t] < 50 and lo[t] < 23:
                out.append((t, 'over77'))
            if e['kind'] == 'peak' and w[t] > 50 and hi[t] > 77:
                out.append((t, 'under23'))
    return out
b = lambda tb, srcs=h8.SRC: [p for ln in srcs for p in h8.P(h8.X(tb, ln, 'x50b'))]
judge = lambda r: h8.lift(r, 0.30, 6) and all(r[tb][0]['events_predicted'] >= 15 and (r[tb][0]['median_lead_min'] or 0) >= 200 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC) + ['ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i23.py')
