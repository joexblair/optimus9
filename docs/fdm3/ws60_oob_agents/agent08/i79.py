"""idea 79 (50-crossed rules): other lines only: the ws30r trough higher than its previous trough (peak lower than the previous peak)."""
import h8, h8b, h8d
N = 79
IDEA = 'other lines only, ws30r alone, the depth of the last trough against the one before it: a ws30r X50b trough that is higher than the previous ws30r X50b trough predicts over77; a ws30r peak lower than the previous ws30r peak predicts under23. No threshold'
RULE = 'X50b on ws30r (2 h lookback min / max, known at the 50 cross); previous = the last X50b extremum of the same kind before it'
COND = 'trough: val > previous trough val; peak: val < previous peak val; base = every ws30r X50b extremum at ws60r level'
YES_IF = 'precision >= level base + 0.15 on both tables AND held >= 5/7 on both'
f = lambda tb: h8d.hl_preds(tb, 'ws30r')
b = lambda tb: h8b.all_src(tb, ['ws30r'])
judge = lambda r: h8.lift(r, 0.15, 5)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i79.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
