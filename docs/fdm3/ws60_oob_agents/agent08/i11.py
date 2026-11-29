"""idea 11: the deep gate reads ws60r's current trough / peak since its last 50 cross (not a 2 h window)."""
import h8, numpy as np
N = 11
IDEA = "any X50b extremum of the five lines predicts from the depth of ws60r's current extremum since its last 50 cross: deep side (ws60r trough since its cross under 50 <= 8 -> source troughs predict over77; ws60r peak since its cross over 50 >= 92 -> source peaks predict under23), else the band gate"
RULE = 'X50b on each of the five lines; ws60r lo = running min since ws60r last crossed under 50 (while it stays under), hi = running max since it last crossed over 50'
COND = 'trough: (lo <= 8) or (65 <= ws60r < 77 and not hi >= 92); peak: (hi >= 92) or (23 < ws60r <= 35 and not lo <= 8)'
YES_IF = 'precision >= base + 0.20 on both tables AND held >= 5/7 days on both AND alt_predicted >= 12/16 on both AND alt median lead >= 150 min on both'
def f(tb):
    g = h8.get(tb); w = g['d']['ws60r']; lo, hi = h8.seg_ext(tb); out = []
    for ln in h8.SRC:
        for e in h8.X(tb, ln, 'x50b'):
            t = e['t']; dl = lo[t] <= 8; dh = hi[t] >= 92
            if e['kind'] == 'trough' and (dl or (65 <= w[t] < 77 and not dh)):
                out.append((t, 'over77'))
            if e['kind'] == 'peak' and (dh or (23 < w[t] <= 35 and not dl)):
                out.append((t, 'under23'))
    return out
b = lambda tb: [p for ln in h8.SRC for p in h8.P(h8.X(tb, ln, 'x50b'))]
judge = lambda r: h8.lift(r, 0.20, 5) and all(r[tb][0]['alt_predicted'] >= 12 and (r[tb][0]['alt_median_lead_min'] or 0) >= 150 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC) + ['ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i11.py')
