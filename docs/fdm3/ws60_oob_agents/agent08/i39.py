"""idea 39 (50-crossed rules): other lines only. Idea 35 with the ws30r state flipped at the seam (HIS 1129 seam jump)."""
import h8, h8b
N = 39
IDEA = 'other lines only, the seam jump: the ws30r state of idea 35 flips earlier, at the first ws30r seam whose 5-10 min post-seam direction turns (up after ws30r went under 23 since its cross under 50; down after it went over 77 since its cross over 50) instead of at its 50 cross; any X50b trough of the five lines then predicts over77 while the state is -1, a peak predicts under23 while it is +1'
RULE = 'X50b on each of the five lines; ws30r state = seam_state(ws30r, 77, 23): known at the row read 5-10 min after the ws30r seam (r1 = first row after the seam, rk = last row read <= 10 min after it, direction = ws30r[rk] - ws30r[r1]), one flip per 50-cross stretch'
COND = 'trough: seam_state(ws30r)[t] == -1; peak: == +1'
YES_IF = 'precision >= idea-35 precision (0.729) on both tables AND events_predicted >= 10/17 on both AND median lead >= idea-35 lead (542.5 / 543 min) on both'
def f(tb, srcs=h8.SRC, ref='ws30r'):
    s = h8b.seam_state(tb, ref)
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1) or (k == 'peak' and s[t] == 1), srcs)
b = lambda tb, srcs=h8.SRC: h8b.all_src(tb, srcs)
judge = lambda r: all(r[tb][0]['precision'] >= 0.729 and r[tb][0]['events_predicted'] >= 10 for tb in r) and r['1min'][0]['median_lead_min'] >= 542.5 and r['3min'][0]['median_lead_min'] >= 543
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC), RULE, COND, YES_IF, f, b, judge, 'agent08/i39.py')
