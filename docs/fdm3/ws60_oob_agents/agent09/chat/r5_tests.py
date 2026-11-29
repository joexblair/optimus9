"""round 5 tests, one scorer (r5_score.one), full tables, builds in r5_full/ (author code).
  A  dp sweep 5..20 for the slot picks and their rivals
  B  per event: earliest-correct lead (min) where the slot rivals differ
  C  one reading of the turn part's line set for every slot: OWN = the turn part on every non-ws60r line of the id,
     FAST = the turn part on agent10's ws3r ws5r ws10r that the id holds (C78's reading). events longer / shorter.
  D  per day C/P of the picks
Writes r5_tests.json."""
import io, json, sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09/chat')
_o = sys.stdout; sys.stdout = io.StringIO()
import r5_score as S
import h9
sys.stdout = _o
S.LINES.update({'C65|T2f': 'ws3r ws10r ws15r ws30r ws60r', 'C47|T52': 'ws3r ws5r ws10r ws60r'})
for _dp in ('5', '7.5', '12.5', '15', '20'):
    S.LINES['C65|T2fdp' + _dp] = 'ws3r ws10r ws15r ws30r ws60r'
K = ('1min', '3min')
CACHE = {}


def one(c, k):
    if (c, k) not in CACHE:
        CACHE[(c, k)] = S.one(c, k)
    return CACHE[(c, k)]


OUT = {}
# A
print('## A. dp sweep (turn-rule dp; 10 = the author\'s value)\n')
print('| id | dp | 1min C/P | 3min C/P | events 1m / 3m | wrong gaps 1m / 3m | lead17 1m / 3m |')
print('|---|---|---|---|---|---|---|')
FORMS = [('C80', 'C1|C16|C41c|T5%s'), ('C78', 'C1|C16|C41c|T52%s'), ('C79', 'C65|T4%s'), ('C81', 'C48c|T3%s'),
         ('C82', 'C12|T3q%s'), ('C89', 'C12|T3%s')]
OUT['A'] = {}
for name, f in FORMS:
    for dp in ('5', '7.5', '10', '12.5', '15', '20'):
        c = f % ('' if dp == '10' else 'dp' + dp)
        a, b = one(c, '1min'), one(c, '3min')
        OUT['A'][name + '@' + dp] = {k: {x: one(c, k)[x] for x in ('c', 'p', 'ev', 'wrong_gaps', 'lead17')} for k in K}
        print('| %s | %s | %d/%d | %d/%d | %d / %d | %d / %d | %.1f / %.1f |' % (name, dp, a['c'], a['p'], b['c'], b['p'], a['ev'], b['ev'],
              a['wrong_gaps'], b['wrong_gaps'], a['lead17'], b['lead17']))
# A2: pairwise per dp
print('\n| pair | dp | events A longer / equal / shorter, 1m ; 3m | lead17 lower table A / B |')
print('|---|---|---|---|')
for A, B in (('C80', 'C78'), ('C82', 'C89'), ('C82', 'C12'), ('C81', 'C48c')):
    for dp in ('5', '7.5', '10', '12.5', '15', '20'):
        fa = dict(FORMS).get(A); fb = dict(FORMS).get(B)
        ca = fa % ('' if dp == '10' else 'dp' + dp); cb = (fb % ('' if dp == '10' else 'dp' + dp)) if fb else B
        cells = []
        for k in K:
            la, lb = one(ca, k)['L'], one(cb, k)['L']
            cells.append('%d / %d / %d' % (sum(x > y + 1e-9 for x, y in zip(la, lb)), sum(abs(x - y) < 1e-9 for x, y in zip(la, lb)),
                                           sum(x < y - 1e-9 for x, y in zip(la, lb))))
        print('| %s vs %s | %s | %s ; %s | %.1f / %.1f |' % (A, B, dp, cells[0], cells[1], one(ca, '3min')['lead17'], one(cb, '3min')['lead17']))
# B
d1 = h9.load('1min')
print('\n## B. per event, earliest-correct lead (min), 1min / 3min, events where any pair differs\n')
IDS = ['C78', 'C80', 'C48c', 'C81', 'C12', 'C89', 'C82']
print('| # | event (1min row) | kind | ' + ' | '.join(IDS) + ' |')
print('|' + '---|' * (3 + len(IDS)))
for j, e in enumerate(d1['ev']):
    v = {c: (one(c, '1min')['L'][j], one(c, '3min')['L'][j]) for c in IDS}
    pairs = (('C78', 'C80'), ('C48c', 'C81'), ('C12', 'C89'), ('C89', 'C82'))
    if any(v[a] != v[b] for a, b in pairs):
        print('| %d | %s | %s | %s |' % (j, d1['ts_utc'][e['i']], e['kind'], ' | '.join('%g / %g' % v[c] for c in IDS)))
# C
print('\n## C. one reading for every slot\n')
SLOTS = [('all six', 'C1|C16|C41c|T5', 'C1|C16|C41c|T52'), ('ws3r ws10r ws15r ws30r ws60r', 'C65|T4', 'C65|T2f'),
         ('ws3r ws5r ws10r ws60r', 'C47|T52', 'C47'), ('ws3r ws60r', 'C48c|T3', 'C48c|T3'), ('ws3r ws15r ws30r ws60r', 'C12|T3q', 'C12|T3')]
print('| slot | OWN | FAST | OWN C/P 1m ; 3m | FAST C/P 1m ; 3m | wrong gaps OWN / FAST | lead17 OWN 1m / 3m | lead17 FAST 1m / 3m | OWN longer / shorter, 1m ; 3m |')
print('|---|---|---|---|---|---|---|---|---|')
OUT['C'] = []
for sl, o, f in SLOTS:
    cells = []
    for k in K:
        la, lb = one(o, k)['L'], one(f, k)['L']
        cells.append('%d / %d' % (sum(x > y + 1e-9 for x, y in zip(la, lb)), sum(x < y - 1e-9 for x, y in zip(la, lb))))
    a1, a3, b1, b3 = one(o, '1min'), one(o, '3min'), one(f, '1min'), one(f, '3min')
    print('| %s | %s | %s | %d/%d ; %d/%d | %d/%d ; %d/%d | %d+%d / %d+%d | %.1f / %.1f | %.1f / %.1f | %s ; %s |' % (
        sl, o.replace('|', ' OR '), f.replace('|', ' OR '), a1['c'], a1['p'], a3['c'], a3['p'], b1['c'], b1['p'], b3['c'], b3['p'],
        a1['wrong_gaps'], a3['wrong_gaps'], b1['wrong_gaps'], b3['wrong_gaps'], a1['lead17'], a3['lead17'], b1['lead17'], b3['lead17'], cells[0], cells[1]))
# C2: FAST reading at every dp in slot 2, and is C47|T52 == C47
for k in K:
    print(k, 'C47|T52 rows == C47 rows:', set(S.preds('C47|T52', k)) == set(S.preds('C47', k)), len(set(S.preds('C47|T52', k)) - set(S.preds('C47', k))))
# D
print('\n## D. per day C/P\n')
days = ['09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04']
print('| id | table | ' + ' | '.join(days) + ' |')
print('|' + '---|' * (2 + len(days)))
for c in ('C80', 'C79', 'C47', 'C81', 'C82'):
    for k in K:
        pdy = one(c, k)['per_day']
        print('| %s | %s | %s |' % (c, k, ' | '.join('%d/%d' % tuple(pdy[x]) if isinstance(pdy[x], (list, tuple)) else str(pdy[x]) for x in days)))
json.dump(OUT, open('/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09/chat/r5_tests.json', 'w'), indent=1, default=str)
