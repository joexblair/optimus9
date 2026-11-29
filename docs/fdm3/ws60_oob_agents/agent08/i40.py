"""idea 40 (50-crossed rules): other lines only, combo ws10r + ws30r, with the ws10r extremum known at its seam."""
import h8, h8b
N = 40
IDEA = 'other lines only, combo ws10r + ws30r with the seam jump: the idea-38 rule, but each ws10r trough / peak is known at the first ws10r seam after its 50 cross whose 5-10 min post-seam direction turns (rule SEAM) instead of at its cross back over / under 50; this lengthens the idea-38 lead and keeps its precision'
RULE = 'SEAM on ws10r: after a cross under 50 the trough is known at the first ws10r seam read row (5-10 min after the seam) whose direction ws10r[rk] - ws10r[r1] > 0, value = the 2 h lookback min; one per cross; peaks mirrored. ws30r state = lag_oob(ws30r, 77, 23) as in idea 35'
COND = 'trough: lag_oob(ws30r)[t] == -1; peak: == +1; base = every SEAM extremum of ws10r at ws60r level'
YES_IF = 'precision >= idea-38 precision - 0.03 (0.776 / 0.781) on both tables AND events_predicted >= 12/17 on both AND median lead > 484.5 min on both'
def f(tb, srcs=('ws10r',)):
    s = h8b.lag_oob(tb, 'ws30r'); out = []
    for ln in srcs:
        for e in h8b.ext_seam(tb, ln):
            if (e['kind'] == 'trough' and s[e['t']] == -1) or (e['kind'] == 'peak' and s[e['t']] == 1):
                out.append((e['t'], h8.side_of(e['kind'])))
    return out
b = lambda tb, srcs=('ws10r',): [p for ln in srcs for p in h8.P(h8b.ext_seam(tb, ln))]
judge = lambda r: r['1min'][0]['precision'] >= 0.776 and r['3min'][0]['precision'] >= 0.781 and all(r[tb][0]['events_predicted'] >= 12 and (r[tb][0]['median_lead_min'] or 0) > 484.5 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i40.py')
