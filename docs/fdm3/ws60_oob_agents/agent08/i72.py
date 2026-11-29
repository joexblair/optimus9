"""idea 72 (50-crossed rules): other lines only: the idea-68 majority ws30r state on ws10r extrema WITHOUT the direction read."""
import h8, h8b, h8c, i68
N = 72
IDEA = 'other lines only, combo ws10r + ws30r: the majority (2 of 3) of the ws30r states (lag_oob, relative depth, duration) alone on ws10r X50b extrema, no direction read, keeps a long lead (idea 55 without the read: 520 / 519 min) with 13+ events'
RULE = 'X50b on ws10r; ws30r states lag_oob(77, 23), rel_depth, stretch_dur (majority)'
COND = 'trough: majority == -1; peak: majority == +1; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= 0.85 on both tables AND events_predicted >= 13/17 on both AND median lead >= 450 min on both AND held >= 6/7 on both'
f = lambda tb: h8c.preds_by_state(tb, i68.maj(tb), ['ws10r'])
b = lambda tb: h8b.all_src(tb, ['ws10r'])
judge = lambda r: all(r[tb][0]['precision'] >= 0.85 and r[tb][0]['events_predicted'] >= 13 and (r[tb][0]['median_lead_min'] or 0) >= 450 and h8.held(*r[tb]) >= 6 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i72.py')
