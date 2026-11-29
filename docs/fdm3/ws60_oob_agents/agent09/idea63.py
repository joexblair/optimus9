import common as C, h9, s3, idea62
E = {'n': 63, 'idea': 'idea 62 (ws30r side age 60..240 min) plus ws3r extrema that agree with ws10r (idea 61 rule): a ws3r extremum also predicts when the last ws10r stretch extremum known at or before k is the same kind',
     'lines': ['ws3r', 'ws10r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r and ws10r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'ws30r[k] > 50, ws30r side age at k in (60, 240] min, 2h-lookback ws30r start trough <= 35, AND (a ws10r trough known at k, OR a ws3r trough known at k with the last ws10r stretch extremum a trough) -> over77; peaks mirror it -> under23. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.90 on both tables AND events_predicted >= 15 of 17 on both tables AND median lead > 221 min (1min) / 222 min (3min) (idea 62)', 'script': 'agent09/idea63.py'}
def f(d):
    g = C.both_and(s3.g47(d), idea62.gmin(d)); X10 = h9.both(h9.ext_stretch, d['ws10r'])
    def agree(z, dd=None):
        if z['line'] == 'ws10r':
            return True
        q = h9.last_ext_before(X10, z['k'])
        return q is not None and q['ext'] == z['ext']
    return C.preds(C.ext2(d, None, ('ws3r', 'ws10r')), C.both_and(g, agree), d)
b = lambda d: C.preds(C.ext2(d, None, ('ws3r', 'ws10r')))
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.90 and o[k][0]['events_predicted'] >= 15 for k in ('1min', '3min')) and o['1min'][0]['median_lead_min'] > 221 and o['3min'][0]['median_lead_min'] > 222)
    s3.show_ev('i63', f)
