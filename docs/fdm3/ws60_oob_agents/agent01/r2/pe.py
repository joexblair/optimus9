"""round 2: per-event earliest-correct lead (min), 1min / 3min, for the slot candidates; 'w' = a wrong call in that gap.
python3 -B pe.py"""
import sys, json, contextlib, io
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent01/r2')
with contextlib.redirect_stdout(io.StringIO()):
    import score2 as S, new2 as N2
C = ['C54', 'NEW1', 'C55', 'C52', 'C51', 'C53', 'C47', 'C56', 'C12']
R = {}
for c in C:
    R[c] = {}
    for k in ('1min', '3min'):
        P = sorted(set(N2.NEW[c](dict(S.dget(k), k=k)))) if c in N2.NEW else None
        R[c][k] = S.score(c, k, P)
e1 = list(R['C54']['1min']['per_event']); e3 = list(R['C54']['3min']['per_event'])
print('| # | event (1min row) | ' + ' | '.join(C) + ' |'); print('|---' * (len(C) + 2) + '|')
for q, (a, b) in enumerate(zip(e1, e3)):
    cells = []
    for c in C:
        x, y = R[c]['1min'], R[c]['3min']
        f = lambda s, e: ('%d' % s['per_event'][e]) + ('w' if e in s['wgap_events'] else '')
        cells.append('%s / %s' % (f(x, a), f(y, b)))
    print('| %d | %s | %s |' % (q, a, ' | '.join(cells)))
print('| | mean17 | ' + ' | '.join('%s / %s' % (R[c]['1min']['mean17'], R[c]['3min']['mean17']) for c in C) + ' |')
dom = {c: all(R['NEW1'][k]['per_event'][e] >= R[c][k]['per_event'][e] for k in ('1min', '3min') for e in R[c][k]['per_event']) for c in ('C55', 'C52')}
print('NEW1 >= on every event, both tables:', dom)
dom = {c: [e for k in ('1min', '3min') for e in R[c][k]['per_event'] if R['C54'][k]['per_event'][e] != R[c][k]['per_event'][e]] for c in ('C51', 'C53')}
print('events where C54 differs:', dom)
