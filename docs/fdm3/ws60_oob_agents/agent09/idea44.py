import common as C, h9
E = {'n': 44, 'idea': 'positioning between lines on the y axis: in the idea-32 gate, a trough counts only when ws15r is BELOW ws30r at the known row (ws15r[k] < ws30r[k]); a peak only when ws15r is ABOVE ws30r',
     'lines': ['ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'as idea 32: stretch on ws10r and ws15r; ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'idea 32 (ws10r / ws15r trough known at k, ws30r[k] > 50, side age <= 240 min, 2h-lookback ws30r start trough <= 35) AND ws15r[k] < ws30r[k] -> over77; peaks mirror it (ws15r[k] > ws30r[k]) -> under23. Base: every ws10r and ws15r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.92 on both tables AND events_predicted >= 13 of 17 on both tables', 'script': 'agent09/idea44.py'}
def mk(sign):
    def f(d):
        g = C.gate30(d, 10 ** 9, 240, 35, ext_fn=lambda x, kind: h9.ext_lookback(x, kind, d['L2h']))
        a, w = d['ws15r'], d['ws30r']
        pos = lambda z, dd=None: ((a[z['k']] < w[z['k']]) if z['ext'] == 'trough' else (a[z['k']] > w[z['k']])) == sign
        return C.preds(C.ext2(d), C.both_and(g, pos), d)
    return f
b = lambda d: C.preds(C.ext2(d))
if __name__ == '__main__':
    C.go(E, mk(True), b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.92 and o[k][0]['events_predicted'] >= 13 for k in ('1min', '3min')))
    print('complement (ws15r on the other side of ws30r), for the learned line:')
    h9.run('c44', mk(False), b)
