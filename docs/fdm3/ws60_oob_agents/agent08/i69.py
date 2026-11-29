"""idea 69 (50-crossed rules): other lines only, the seam jump (HIS 1129): idea 57 with the ws30r direction read at its own seam."""
import h8, h8b, h8c, i55
N = 69
IDEA = 'other lines only, combo ws10r + ws30r, the seam jump: the idea-57 rule with the ws30r direction taken as its last post-seam direction (ws30r own 30-min seam, read 5-10 min after it, known at or before the ws10r known row t) instead of the span from the ws10r extremum row: a ws10r trough predicts over77 under the idea-55 state when that ws30r post-seam direction is UP; a peak when it is DOWN'
RULE = 'X50b on ws10r; ws30r states as in idea 55; seam_intent(ws30r) = sign of ws30r[rk] - ws30r[r1], r1 = the first row read after a ws30r seam, rk = the last row read <= 10 min after it (>= 5 min)'
COND = 'trough: idea-55 state == -1 and seam_intent(ws30r)[t] == +1; peak: state == +1 and seam_intent(ws30r)[t] == -1; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= idea-57 precision (0.944 / 0.933) on both tables AND events_predicted >= 12/17 on both AND held >= 6/7 on both'
def f(tb):
    s = i55.st(tb); si = h8b.seam_intent(tb, 'ws30r')
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1 and si[t] == 1) or (k == 'peak' and s[t] == 1 and si[t] == -1), ['ws10r'])
b = lambda tb: h8b.all_src(tb, ['ws10r'])
judge = h8c.judge_vs({'1min': 0.944, '3min': 0.933}, 12, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i69.py')
