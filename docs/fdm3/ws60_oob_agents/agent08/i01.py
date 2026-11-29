"""idea 1: ws30r peaks / troughs by rule X50, no condition. (refactored to the h8.do form after the run; same yes_if)"""
import h8
N = 1
IDEA = 'every ws30r trough / peak (rule X50) predicts the next ws60r-to-oob: trough -> over77, peak -> under23'
LINES = ['ws30r']
RULE = 'X50: trough known at the row ws30r crosses over 50, value = min over the 2 h lookback (from no earlier than the previous extremum row); peak mirrored at a cross under 50'
COND = 'none'
YES_IF = 'precision >= 0.55 on both tables AND events_predicted >= 50% of events on both tables'
f = lambda tb: h8.P(h8.X(tb, 'ws30r'))
judge = lambda res: all(res[tb][0]['precision'] >= 0.55 and res[tb][0]['events_predicted'] >= 0.5 * res[tb][0]['events'] for tb in res)
if __name__ == '__main__':
    h8.do(N, IDEA, LINES, RULE, COND, YES_IF, f, f, judge, 'agent08/i01.py')
