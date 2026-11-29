import common as C, h9, s3
E = {'n': 59, 'idea': 'mutual agreement of ws10r and ws15r under the idea-47 gate: a ws10r extremum counts when the last ws15r stretch extremum is the same kind (idea 57), AND a ws15r extremum counts when the last ws10r stretch extremum is the same kind',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'a ws10r (or ws15r) trough known at k, ws30r[k] > 50, ws30r side age <= 240 min, 2h-lookback ws30r start trough <= 35, AND the last stretch extremum of the other line (ws15r / ws10r) known at or before k is a trough -> over77; peaks mirror it -> under23. Base: every ws10r and ws15r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.93 on both tables AND events_predicted >= 13 of 17 on both tables', 'script': 'agent09/idea59.py'}
def f(d):
    g = s3.g47(d); X = {ln: h9.both(h9.ext_stretch, d[ln]) for ln in ('ws10r', 'ws15r')}
    other = {'ws10r': 'ws15r', 'ws15r': 'ws10r'}
    def agree(z, dd=None):
        q = h9.last_ext_before(X[other[z['line']]], z['k'])
        return q is not None and q['ext'] == z['ext']
    return C.preds(C.ext2(d), C.both_and(g, agree), d)
b = lambda d: C.preds(C.ext2(d))
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.93 and o[k][0]['events_predicted'] >= 13 for k in ('1min', '3min')))
    s3.show_ev('i59', f)
