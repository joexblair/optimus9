"""round 2 (agent05): score the candidates (and unions of their members) with one scorer, beside each author's numbers.

python3 r2_score.py [preds_dir]     (preds_dir holds <name>.out from r2_build.py)

Scorer = r1_score.score: a call lasts until the next 50-crossed ws60r-to-oob and is correct when that event is its kind.
  C/P, ev (events with a correct call), lead = median earliest-correct lead (the brief's lead, as the authors report it)
  run17  = mean over all 17 events of the lead from the first row of the LAST unbroken run of correct calls before the
           event (0 when the event's last call is wrong or it has none) - the reliable lead
  lead17 = mean over all 17 events of the earliest-correct lead (0 when missed)
  wrong gaps = the events whose gap holds a wrong call (0 = window open -> 2026-09-28 03:00:00, 2 = the gap before
           2026-09-29 08:00:00)
Base (mine, the same for every candidate): every close50 extremum of the candidate's trigger lines, no condition, taken
at ws60r's level (D.base_at_level, weighted by where the candidate's own calls sit). A day holds when its precision is
above that base.
"""
import json
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05'
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
sys.path.insert(0, HERE)
import data as D  # noqa: E402
import h5  # noqa: E402
import h5n  # noqa: E402
import r1_score as RS  # noqa: E402

PD = sys.argv[1] if len(sys.argv) > 1 else \
    '/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad/a05/r2preds'
L5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')
L4 = ('ws3r', 'ws10r', 'ws15r', 'ws30r')

# id -> (members, trigger lines, author's numbers: 1min C, P, ev, lead ; 3min C, P, ev, lead)
CANDS = {
    'C1': (('C1',), L4, (158, 158, 17, 477, 116, 116, 17, 462)),
    'C11': (('C11',), L5, (399, 400, 17, 486, 276, 276, 17, 486)),
    'C12': (('C12',), ('ws3r',), (203, 204, 17, 486, 153, 155, 17, 486)),
    'C13': (('C13',), ('ws3r',), (196, 197, 17, 477, 150, 152, 17, 462)),
    'C16': (('C16',), L5, (149, 149, 15, 536, 131, 131, 15, 534)),
    'C41': (('C41',), ('ws3r', 'ws10r'), (64, 64, 16, 295, 44, 44, 15, 309)),
    'C47': (('C47',), ('ws3r', 'ws5r', 'ws10r'), (380, 384, 17, 477, 266, 268, 17, 468)),
    'C51': (('A01NEW1',), L5, (338, 338, 17, 477, 240, 240, 17, 465)),
    'C52': (('A01NEW2',), L4, (266, 266, 17, 477, 191, 191, 17, 465)),
    'C53': (('C53',), L5, (314, 314, 17, 477, 230, 230, 17, 465)),
    'C54': (('C1', 'C16', 'C41c'), L5, (282, 282, 17, 536, 217, 217, 17, 534)),
    'C55': (('C1', 'C41c'), L4, (183, 183, 17, 536, 133, 133, 17, 534)),
    'C56': (('C48c4',), ('ws3r',), (212, 216, 17, 477, 161, 165, 17, 462)),
    'C57': (('C16', 'C41', 'C1'), L5, (282, 282, 17, 536, 218, 218, 17, 534)),
    'C58': (('C32', 'C41'), L4, (100, 100, 16, 378, 76, 76, 16, 379.5)),
    'C59': (('C48c8',), ('ws3r',), (212, 216, 17, 477, 161, 165, 17, 462)),
    'C60': (('A01NEW1', 'C41'), L5, (354, 354, 17, 536, 253, 253, 17, 534)),
    'C61': (('A01NEW2', 'C41'), L4, (282, 282, 17, 536, 204, 204, 17, 534)),
    'C62': (('C41', 'C32'), L4, (100, 100, 16, 378, 76, 76, 16, 379.5)),
    'C63': (('A01NEW1',), L5, (338, 338, 17, 477, 240, 240, 17, 465)),
    'C64': (('A01NEW2',), L4, (266, 266, 17, 477, 191, 191, 17, 465)),
    # causal forms of the unions that hold the whole-window C41 (no id yet)
    'C60c': (('A01NEW1', 'C41c'), L5, None),
    'C61c': (('A01NEW2', 'C41c'), L4, None),
    'C62c': (('C41c', 'C32'), L4, None),
}


def load_out(name, w):
    s = open(os.path.join(PD, name + '.out')).read()
    return json.loads(s.split('@@JSON@@', 1)[1])[w]


def evaluate(d, w, members, lines):
    P = set()
    for m in members:
        z = load_out(m, w)
        assert z['ts0'] == int(d['ts_ms'][0]) and z['n'] == len(d['ts_ms']), (m, w)
        P |= set((int(a), b) for a, b in z['P'])
    P = sorted(P)
    s = RS.score(d, P)
    base = [p for L in lines for p in h5.to_preds(h5.extrema(d, L))]
    b = h5n.score(d, base)
    r = h5n.score(d, P)
    rate, per = D.base_at_level(d, b['_rows'], b['_ok'], r['_rows'])
    held = sum(1 for c, p in r['per_day'].values() if p and c / p > rate)
    s.update(held=held, base=round(float(rate), 3), per_day_h5=r['per_day'], Pset=P)
    return s


def main(ids=None):
    ids = ids or list(CANDS)
    res = {}
    for w in ('1min', '3min'):
        d = h5n.load(w)
        res[w] = {'_ev': [(int(i), k, str(d['ts_utc'][i])) for i, k in d['ev']]}
        for cid in ids:
            mem, lines, _ = CANDS[cid]
            res[w][cid] = evaluate(d, w, mem, lines)
    print('| id | members | 1min C/P | 3min C/P | ev 1m / 3m | lead 1m / 3m | run17 1m / 3m | lead17 1m / 3m | wrong gaps 1m ; 3m | held 1m / 3m | base 1m / 3m | author C/P, ev, lead equal |')
    print('|' + '---|' * 12)
    for cid in ids:
        mem, lines, a = CANDS[cid]
        s1, s3 = res['1min'][cid], res['3min'][cid]
        if a is None:
            eq = '(no id)'
        else:
            eq = 'yes' if (s1['C'], s1['P'], s1['ev'], s1['lead'], s3['C'], s3['P'], s3['ev'], s3['lead']) == \
                tuple(float(x) if i in (3, 7) else x for i, x in enumerate(a)) else 'NO: author %s' % (a,)
        print('| %s | %s | %d/%d | %d/%d | %d / %d | %g / %g | %.1f / %.1f | %.1f / %.1f | %s ; %s | %d / %d | %.3f / %.3f | %s |' % (
            cid, ' + '.join(mem), s1['C'], s1['P'], s3['C'], s3['P'], s1['ev'], s3['ev'], s1['lead'], s3['lead'],
            s1['run17'], s3['run17'], s1['lead17'], s3['lead17'], ' '.join(map(str, s1['wrong_gaps'])) or '-',
            ' '.join(map(str, s3['wrong_gaps'])) or '-', s1['held'], s3['held'], s1['base'], s3['base'], eq))
    return res


if __name__ == '__main__':
    res = main()
    keep = {w: {c: {k: v for k, v in s.items() if k not in ('Pset',)} if c != '_ev' else s
                for c, s in r.items()} for w, r in res.items()}
    json.dump(keep, open(os.path.join(HERE, 'r2_score.json'), 'w'), indent=0, default=str)
