"""idea 21 (50-crossed rules): the idea-12 ws60r gate plus the ARMED condition (the kind predicted can still count)."""
import h8
N = 21
IDEA = 'idea 12 with an added condition: a trough predicts only while an over77 can still count (ws60r under 50, or not over 77 since its last cross over 50); a peak only while an under23 can still count (mirror)'
RULE = 'X50b on each of the five lines'
COND = 'idea-12 gate (deep 8/92, band 65-77 / 23-35, 2 h change >= 20) AND armed: trough needs ws60r < 50 or hi <= 77; peak needs ws60r > 50 or lo >= 23 (lo / hi = ws60r running min / max since its last 50 cross)'
YES_IF = 'precision >= level base + 0.30 on both tables AND held >= 6/7 on both AND events_predicted >= 15/17 on both AND median lead >= 200 min on both'
def f(tb, srcs=h8.SRC, **kw):
    out = []
    for ln in srcs:
        for e in h8.X(tb, ln, 'x50b'):
            tr, pk = h8.gate12(tb, e['t'], arm=True, **kw)
            if e['kind'] == 'trough' and tr:
                out.append((e['t'], 'over77'))
            if e['kind'] == 'peak' and pk:
                out.append((e['t'], 'under23'))
    return out
b = lambda tb, srcs=h8.SRC: [p for ln in srcs for p in h8.P(h8.X(tb, ln, 'x50b'))]
judge = lambda r: h8.lift(r, 0.30, 6) and all(r[tb][0]['events_predicted'] >= 15 and (r[tb][0]['median_lead_min'] or 0) >= 200 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC) + ['ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i21.py')
    for tb in ('1min', '3min'):
        print(tb, ' | '.join('%s %s %s' % (a[5:16], k[:2], c) for a, k, c in h8.alt_table(tb, f(tb))))
