"""round 3 (agent05): re-score the vote set from the round-3 builds (fresh copy of the tree, a05/tree3), beside the
authors' numbers, plus the same-rule checks (C65 vs my C52 + C41c build, C56 vs C59).

python3 -B r3_score.py   -> table on stdout, r3_score.json
Scorer and base are r2_score.evaluate (r1_score.score + D.base_at_level on every close50 extremum of the trigger lines).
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
CANDS = {
    'C54': (('C1', 'C16', 'C41c'), L5, (282, 282, 17, 536, 217, 217, 17, 534)),
    'C65': (('C65a01',), L4, (282, 282, 17, 536, 203, 203, 17, 534)),
    'C65 (my build: C52 + C41c)': (('A01NEW2', 'C41c'), L4, (282, 282, 17, 536, 203, 203, 17, 534)),
    'C47': (('C47',), ('ws3r', 'ws5r', 'ws10r'), (380, 384, 17, 477, 266, 268, 17, 468)),
    'C56': (('C48c4',), ('ws3r',), (212, 216, 17, 477, 161, 165, 17, 462)),
    'C59': (('C48c8',), ('ws3r',), (212, 216, 17, 477, 161, 165, 17, 462)),
    'C12': (('C12',), ('ws3r',), (203, 204, 17, 486, 153, 155, 17, 486)),
    'C13': (('C13',), ('ws3r',), (196, 197, 17, 477, 150, 152, 17, 462)),
    'C53': (('C53',), L5, (314, 314, 17, 477, 230, 230, 17, 465)),
    'C55': (('C1', 'C41c'), L4, (183, 183, 17, 536, 133, 133, 17, 534)),
    'C52': (('A01NEW2',), L4, (266, 266, 17, 477, 191, 191, 17, 465)),
    'C11': (('C11',), L5, (399, 400, 17, 486, 276, 276, 17, 486)),
}
R.CANDS.clear()
R.CANDS.update(CANDS)

if __name__ == '__main__':
    res = R.main(list(CANDS))
    for w in ('1min', '3min'):
        a = set(map(tuple, res[w]['C65']['Pset'])); b = set(map(tuple, res[w]['C65 (my build: C52 + C41c)']['Pset']))
        c = set(map(tuple, res[w]['C56']['Pset'])); e = set(map(tuple, res[w]['C59']['Pset']))
        print('%s: C65 vs my C52+C41c: %d / %d calls, same set %s | C56 vs C59: %d / %d, same set %s' % (
            w, len(a), len(b), a == b, len(c), len(e), c == e))
    print()
    days = sorted(res['1min']['C54']['per_day_h5'])
    print('| id | table | ' + ' | '.join(days) + ' |')
    print('|' + '---|' * (len(days) + 2))
    for cid in ('C54', 'C65', 'C47', 'C56', 'C12'):
        for w in ('1min', '3min'):
            pd = res[w][cid]['per_day_h5']
            print('| %s | %s | ' % (cid, w) + ' | '.join('%d/%d' % tuple(pd[x]) for x in days) + ' |')
    keep = {w: {c: {k: v for k, v in s.items() if k != 'Pset'} if c != '_ev' else s for c, s in r.items()}
            for w, r in res.items()}
    json.dump(keep, open(os.path.join(HERE, 'r3_score.json'), 'w'), indent=0, default=str)
