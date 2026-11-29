"""round 3 (agent05): base at ws60r level for NEW1 / NEW2 = every close50 extremum of the trigger lines (my round-2
base) PLUS every turn-rule extremum of the turn part's lines (agent10's i52.base form), no condition, same kind,
D.base_at_level weighted by where each candidate's own calls sit.  python3 -B r3_base.py
"""
import json
import os
import sys

sys.dont_write_bytecode = True
HERE = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05'
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'); sys.path.insert(0, HERE)
import data as D  # noqa: E402
import h5  # noqa: E402
import h5n  # noqa: E402

PD = '/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad/a05/r3preds'


def load(name, w):
    return [(int(a), b) for a, b in json.loads(open(os.path.join(PD, name + '.out')).read().split('@@JSON@@', 1)[1])[w]['P']]


SETS = {
    'NEW1': (('C1', 'C16', 'C41c', 'A10i52'), ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'), 'A10turnbase:ws3r,ws5r,ws10r'),
    'NEW2': (('A01NEW2', 'C41c', 'A10i52dp:10:ws3r,ws10r,ws15r,ws30r'), ('ws3r', 'ws10r', 'ws15r', 'ws30r'),
             'A10turnbase:ws3r,ws10r,ws15r,ws30r'),
}
print('| id | table | base correct / predictions | above50 | below50 | base at level |')
print('|---|---|---|---|---|---|')
for cid, (mem, lines, tb) in SETS.items():
    for w in ('1min', '3min'):
        d = h5n.load(w)
        P = sorted(set(p for m in mem for p in load(m, w)))
        base = sorted(set([p for L in lines for p in h5.to_preds(h5.extrema(d, L))] + load(tb, w)))
        b = h5n.score(d, base); r = h5n.score(d, P)
        rate, per = D.base_at_level(d, b['_rows'], b['_ok'], r['_rows'])
        print('| %s | %s | %d/%d | %s | %s | %.3f |' % (cid, w, int(sum(b['_ok'])), len(b['_rows']),
                                                     per, '', rate))
