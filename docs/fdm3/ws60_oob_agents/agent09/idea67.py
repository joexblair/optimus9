import common as C, h9, s3, idea62
E = {'n': 67, 'idea': 'idea 63 with the ws3r and ws10r extrema known EARLIER, by a 10-point rebound from the running extreme inside their stretch (instead of at the cross back over / under 50); the ws10r agreement reads the last rebound-known ws10r extremum',
     'lines': ['ws3r', 'ws10r', 'ws30r'],
     'extremum_rule': 'ws3r and ws10r: inside each below-50 stretch the trough = running min, KNOWN at the first row that is >= 10 points above that running min (or at the cross back over 50 if no such row); one trough per stretch; peaks mirror it. ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'ws30r[k] > 50, ws30r side age at k in (60, 240] min, 2h-lookback ws30r start trough <= 35, AND (a ws10r trough known at k, OR a ws3r trough known at k with the last rebound-known ws10r extremum a trough) -> over77; peaks mirror it -> under23. Base: every ws3r and ws10r rebound-known trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.90 on both tables AND events_predicted >= 16 of 17 on both tables AND median lead > 236 min (1min) / 235.5 min (3min) (idea 63)', 'script': 'agent09/idea67.py'}
def f(d):
    fn = lambda x, kind: h9.ext_rebound(x, kind, 10)
    g = C.both_and(s3.g47(d), idea62.gmin(d)); X10 = h9.both(fn, d['ws10r'])
    def agree(z, dd=None):
        if z['line'] == 'ws10r':
            return True
        q = h9.last_ext_before(X10, z['k'])
        return q is not None and q['ext'] == z['ext']
    return C.preds(C.ext2(d, fn, ('ws3r', 'ws10r')), C.both_and(g, agree), d)
b = lambda d: C.preds(C.ext2(d, lambda x, kind: h9.ext_rebound(x, kind, 10), ('ws3r', 'ws10r')))
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.90 and o[k][0]['events_predicted'] >= 16 for k in ('1min', '3min')) and o['1min'][0]['median_lead_min'] > 236 and o['3min'][0]['median_lead_min'] > 235.5)
    s3.show_ev('i67', f)
