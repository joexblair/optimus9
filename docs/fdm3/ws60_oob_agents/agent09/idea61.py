import common as C, h9, s3
E = {'n': 61, 'idea': 'idea 47 plus ws3r extrema that agree with ws10r: under the idea-47 gate, a ws3r extremum also predicts when the last ws10r stretch extremum known at or before k is the same kind (ws3r turns earlier than the next ws10r extremum)',
     'lines': ['ws3r', 'ws10r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r and ws10r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'idea-47 gate (ws30r[k] > 50, side age <= 240 min, 2h-lookback ws30r start trough <= 35) AND (a ws10r trough known at k, OR a ws3r trough known at k with the last ws10r stretch extremum a trough) -> over77; peaks mirror it -> under23. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.88 on both tables AND events_predicted >= 14 of 17 on both tables AND median lead > 275 min on both tables (idea 47: 275 / 274.5)', 'script': 'agent09/idea61.py'}
def f(d):
    g = s3.g47(d); X10 = h9.both(h9.ext_stretch, d['ws10r'])
    def agree(z, dd=None):
        if z['line'] == 'ws10r':
            return True
        q = h9.last_ext_before(X10, z['k'])
        return q is not None and q['ext'] == z['ext']
    return C.preds(C.ext2(d, None, ('ws3r', 'ws10r')), C.both_and(g, agree), d)
b = lambda d: C.preds(C.ext2(d, None, ('ws3r', 'ws10r')))
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.88 and o[k][0]['events_predicted'] >= 14 and o[k][0]['median_lead_min'] > 275 for k in ('1min', '3min')))
    s3.show_ev('i61', f)
