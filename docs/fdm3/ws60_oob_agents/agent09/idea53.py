import common as C, h9, s3
E = {'n': 53, 'idea': 'depth of the ws10r extremum itself, read through the 2h lookback, under the idea-47 gate: keep only SHALLOW ws10r extrema (2h-lookback ws10r trough >= 35 / peak <= 65)',
     'lines': ['ws10r', 'ws30r'],
     'extremum_rule': 'ws10r: at each cross back over 50 the trough = min of ws10r over the 2h lookback up to the cross, known at the cross; peak mirrors it at each cross back under 50. ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'idea-47 gate (ws30r[k] > 50, side age <= 240 min, 2h-lookback ws30r start trough <= 35) AND the ws10r 2h-lookback trough known at k >= 35 -> over77; peaks mirror it (ws10r peak <= 65, ws30r start peak >= 65) -> under23. Base: every ws10r 2h-lookback trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.93 on both tables AND events_predicted >= 13 of 17 on both tables', 'script': 'agent09/idea53.py'}
def mk(shallow):
    def f(d):
        g = s3.g47(d)
        keep = lambda z, dd=None: g(z) and (((z['v'] >= 35) if z['ext'] == 'trough' else (z['v'] <= 65)) == shallow)
        return C.preds(C.ext2(d, s3.L2(d), ('ws10r',)), keep, d)
    return f
b = lambda d: C.preds(C.ext2(d, s3.L2(d), ('ws10r',)))
if __name__ == '__main__':
    C.go(E, mk(True), b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.93 and o[k][0]['events_predicted'] >= 13 for k in ('1min', '3min')))
    s3.show_ev('i53', mk(True))
    print('complement (deep ws10r), steering only:')
    h9.run('c53', mk(False), b)
