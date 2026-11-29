"""round 3 (agent05): add agent10's turn-rule fence part (C47's idea 52 half, agent10/i52.py) to C54 and to C65.

Why: on the per-event table C47 calls earlier than C54 on events 0, 9, 10, 12, 13, 14 (1min). C47's wrong calls are all
in its idea 57 half (gap 2), so its idea 52 half may add lead without a wrong.

yes_if (set before the run): a union is offered as a new candidate only when, on BOTH tables, it has 0 wrong calls,
17 / 17 events, its earliest-correct lead is >= its base id's (C54 or C65) on every one of the 17 events, and lead17
on the lower table is above its base id's.

python3 -B r3_union.py  (reads the round-3 builds in a05/r3preds; scorer + base = r2_score.evaluate)
"""
import json
import os
import sys

sys.dont_write_bytecode = True
HERE = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05'
sys.path.insert(0, HERE)
sys.argv = sys.argv[:1] + ['/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad/a05/r3preds']
import r2_score as R  # noqa: E402

L5, L4 = R.L5, R.L4
T3 = 'A10i52'                                    # agent10 i52.gen: turn rule on ws3r ws5r ws10r
T5 = 'A10i52L:ws3r,ws5r,ws10r,ws15r,ws30r'
TC = 'A10i52L:ws3r,ws10r'
TC4 = 'A10i52L:ws3r,ws10r,ws15r,ws30r'
C54 = ('C1', 'C16', 'C41c')
C65 = ('A01NEW2', 'C41c')
CANDS = {
    'C54': (C54, L5, None), 'C65': (C65, L4, None),
    'i52 (ws3r ws5r ws10r)': ((T3,), ('ws3r', 'ws5r', 'ws10r'), None),
    'turn, 5 lines': ((T5,), L5, None),
    'turn, ws3r ws10r': ((TC,), ('ws3r', 'ws10r'), None),
    'turn, ws3r ws10r ws15r ws30r': ((TC4,), L4, None),
    'U1 = C54 + i52': (C54 + (T3,), L5, 'C54'),
    'U2 = C54 + turn 5 lines': (C54 + (T5,), L5, 'C54'),
    'U3 = C65 + turn ws3r ws10r': (C65 + (TC,), L4, 'C65'),
    'U4 = C65 + turn ws3r ws10r ws15r ws30r': (C65 + (TC4,), L4, 'C65'),
}
R.CANDS.clear()
R.CANDS.update({k: (m, l, None) for k, (m, l, _) in CANDS.items()})

if __name__ == '__main__':
    res = R.main(list(CANDS))
    print()
    print('| union | base id | 0 wrong 1m / 3m | 17/17 1m / 3m | events with a longer lead 1m / 3m | events with a shorter lead 1m / 3m | lead17 lower table, union vs base | yes_if |')
    print('|---|---|---|---|---|---|---|---|')
    for cid, (_, _, b) in CANDS.items():
        if b is None:
            continue
        ok = True; cells = {}
        for w in ('1min', '3min'):
            u, z = res[w][cid], res[w][b]
            lo = sum(1 for j in u['per_ev'] if u['per_ev'][j] > z['per_ev'][j])
            sh = sum(1 for j in u['per_ev'] if u['per_ev'][j] < z['per_ev'][j])
            cells[w] = (u['C'] == u['P'], u['ev'] == 17, lo, sh)
            ok &= u['C'] == u['P'] and u['ev'] == 17 and sh == 0
        lw = min(('1min', '3min'), key=lambda w: res[w][cid]['lead17'])
        ok &= res[lw][cid]['lead17'] > res[lw][b]['lead17']
        print('| %s | %s | %s / %s | %s / %s | %d / %d | %d / %d | %.1f vs %.1f | %s |' % (
            cid, b, cells['1min'][0], cells['3min'][0], cells['1min'][1], cells['3min'][1], cells['1min'][2],
            cells['3min'][2], cells['1min'][3], cells['3min'][3], res[lw][cid]['lead17'], res[lw][b]['lead17'],
            'yes' if ok else 'no'))
    keep = {w: {c: {k: v for k, v in s.items() if k != 'Pset'} if c != '_ev' else s for c, s in r.items()}
            for w, r in res.items()}
    json.dump(keep, open(os.path.join(HERE, 'r3_union.json'), 'w'), indent=0, default=str)
