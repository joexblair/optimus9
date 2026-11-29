"""round 4, test T: does the turn-rule fence part (agent10 idea 52's rule, my own build MYTL in get4.py) add lead to the
OTHER vote slots too, inside each slot's own line set?

Pairs (base id -> base id + turn-rule fence part on the slot's trigger lines):
  C56 (ws3r ws60r)              -> C56 + turn on ws3r
  C12 (ws3r ws15r ws30r ws60r)  -> C12 + turn on ws3r ws15r ws30r
  C54 (all six)                 -> C78 (+ turn on ws3r ws5r ws10r, agent05) and C54 + turn on all five lines
  C65 (ws3r ws10r ws15r ws30r ws60r) -> C79 (+ turn on ws3r ws10r ws15r ws30r, agent05)
C47 already holds the turn part on its lines (its idea 52 half), so it has no pair.

yes_if, set before the run: a union is offered as a new candidate only when, on BOTH tables, it has no more gaps with a
wrong call than its base id, 17 / 17 events, no event with a shorter earliest-correct lead than its base id, and a higher
mean17 on the lower of the two tables.

python3 -B test4.py
"""
import contextlib
import io
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent01/r4')
with contextlib.redirect_stdout(io.StringIO()):
    import score4 as S

PAIRS = [
    ('C56', 'C56+MYTL:ws3r'),
    ('C12', 'C12+MYTL:ws3r,ws15r,ws30r'),
    ('C54', 'C1+C16+C41c+A10i52'),
    ('C54', 'C1+C16+C41c+MYTL:ws3r,ws5r,ws10r,ws15r,ws30r'),
    ('C65', 'C52+C41c+A10T4'),
]
PARTS = ['MYTL:ws3r', 'MYTL:ws3r,ws15r,ws30r', 'A10i52', 'MYTL:ws3r,ws5r,ws10r,ws15r,ws30r', 'A10T4']

if __name__ == '__main__':
    print('turn-rule fence part alone')
    print('| part | table | C/P | events | median lead | gaps with a wrong | mean17 |')
    print('|---|---|---|---|---|---|---|')
    for p in PARTS:
        for k in ('1min', '3min'):
            x = S.score(p, k)
            print('| %s | %s | %d/%d | %d / 17 | %s | %d | %s |' % (p, k, x['C'], x['P'], x['ev'], x['lead'], x['wgaps'], x['mean17']))
    print()
    print('| base id | union | table | C/P | events | median lead | gaps with a wrong | mean17 (base id) | events longer / shorter | yes_if |')
    print('|---|---|---|---|---|---|---|---|---|---|')
    for b, u in PAIRS:
        R = {k: (S.score(b, k), S.score(u, k)) for k in ('1min', '3min')}
        ok = True
        cells = {}
        for k, (xb, xu) in R.items():
            lo = sum(1 for e in xu['per_event'] if xu['per_event'][e] > xb['per_event'][e] + 1e-9)
            sh = sum(1 for e in xu['per_event'] if xu['per_event'][e] < xb['per_event'][e] - 1e-9)
            cells[k] = (lo, sh)
            ok &= xu['wgaps'] <= xb['wgaps'] and xu['ev'] == 17 and sh == 0
        low = min(('1min', '3min'), key=lambda k: R[k][1]['mean17'])
        ok &= R[low][1]['mean17'] > R[low][0]['mean17']
        for k, (xb, xu) in R.items():
            print('| %s | %s | %s | %d/%d | %d / 17 | %s | %d | %s (%s) | %d / %d | %s |' % (
                b, u, k, xu['C'], xu['P'], xu['ev'], xu['lead'], xu['wgaps'], xu['mean17'], xb['mean17'],
                cells[k][0], cells[k][1], 'yes' if ok else 'no'))
