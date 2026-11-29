"""round 1: earliest-correct lead per event (0 when the event is missed) and its mean over the 17 events ('lead17'),
the reading agent01 / agent02 / agent03 / agent10 use, for the voted candidates and the unions with the calls of C41 and
C32 (the two candidates that never read ws60r). Also the same on calls made while 23 <= ws60r <= 77 only."""
import sys; sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09'); sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09/chat')
import numpy as np, h9, r1_score as S, r1_table as T, idea100
def per_event(d, P):
    ev = d['ev']; ei = np.array([e['i'] for e in ev]); ek = [e['kind'] for e in ev]; first = {}; wrong = {}
    for k, kind in sorted(set(P)):
        if not d['in_window'][k]: continue
        j = int(np.searchsorted(ei, k, side='right'))
        if j >= len(ei): continue
        if ek[j] != kind: wrong[j] = wrong.get(j, 0) + 1; continue
        first.setdefault(j, (d['ts_ms'][ei[j]] - d['ts_ms'][k]) / 60000.0)
    return [first.get(j, 0.0) for j in range(len(ev))], wrong
def get(name, k):
    if name.startswith('U:'):
        return sorted(set().union(*[set(get(x, k)) for x in name[2:].split('+')]))
    return S.load_cid(name)[k][0]
NAMES = ['A01NEW1', 'A01NEW2', 'C1', 'C11', 'C46', 'C47', 'C48', 'C12', 'C13', 'C41', 'C32', 'U:C41+C32', 'U:C1+C41+C32',
         'U:A01NEW1+C41+C32', 'U:A01NEW2+C41+C32', 'U:A01NEW1+C41', 'U:A01NEW1+C32']
if __name__ == '__main__':
    print('| id | table | C/P | events | gaps with a wrong | median lead | lead17 | lead17, calls with 23 <= ws60r <= 77 only |')
    print('|---|---|---|---|---|---|---|---|')
    PE = {}
    for nm in NAMES:
        for k in ('1min', '3min'):
            d = h9.load(k); P = get(nm, k); w = d['ws60r']
            ins = [(a, b) for a, b in P if 23 <= w[a] <= 77]
            L, wr = per_event(d, P); Li, _ = per_event(d, ins)
            r = h9.score(d, P); got = [x for x in L if x > 0]
            PE[(nm, k)] = (L, wr)
            print('| %s | %s | %d/%d | %d/17 | %d | %s | %.1f | %.1f |' % (nm.replace('U:', '').replace('+', ' OR '), k, r['correct'], r['predictions'], len(got), len(wr),
                  np.median(got) if got else None, np.mean(L), np.mean(Li)))
    d = h9.load('1min')
    print()
    print('| event (1min) | ' + ' | '.join(n.replace('U:', '').replace('+', ' OR ') for n in NAMES[:2] + NAMES[11:15]) + ' |')
    print('|---' * 7 + '|')
    d3 = h9.load('3min')
    for j, e in enumerate(d['ev']):
        cells = []
        for nm in NAMES[:2] + NAMES[11:15]:
            a, wa = PE[(nm, '1min')]; b, wb = PE[(nm, '3min')]
            cells.append('%g%s / %g%s' % (a[j], '(%dw)' % wa[j] if j in wa else '', b[j], '(%dw)' % wb[j] if j in wb else ''))
        print('| %s %s | %s |' % (e['ts_utc'], e['kind'], ' | '.join(cells)))
