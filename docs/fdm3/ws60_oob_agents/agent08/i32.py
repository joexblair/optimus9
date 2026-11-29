"""idea 32 (50-crossed rules): other lines only. Idea 31 with ws15r as the reference line instead of ws30r."""
import h8, h8b, i31
N = 32
IDEA = 'other lines only: idea 31 with ws15r as the reference: any X50b trough of the five lines predicts over77 when ws15r last known deep extremum was a trough under 23; a peak predicts under23 when it was a peak over 77'
RULE = 'X50b on each of the five lines; the ws15r state from ws15r X50b extrema with value < 23 / > 77'
COND = 'trough: last_deep(ws15r)[t] == -1; peak: last_deep(ws15r)[t] == +1'
YES_IF = 'precision >= idea-31 precision (0.698 / 0.692) on both tables AND events_predicted >= 9/17 on both'
judge = lambda r: r['1min'][0]['precision'] >= 0.698 and r['3min'][0]['precision'] >= 0.692 and all(r[tb][0]['events_predicted'] >= 9 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC), RULE, COND, YES_IF, lambda tb: i31.f(tb, ref='ws15r'), i31.b, judge, 'agent08/i32.py')
