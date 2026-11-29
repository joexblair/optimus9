"""round 1 (agent05): the merged candidate NEW1 = C16 OR C41 OR C1, every call of each, both tables.

  C16 (agent04 idea 33): an extremum (Rule A) of any of ws3r, ws5r, ws10r, ws15r, ws30r known while ws60r < 23 ->
       over77; known while ws60r > 77 -> under23.  (ws60r's own state, read at the five lines' extrema)
  C41 (agent09 entry 100): the lines-only rule on ws3r, ws10r, ws15r, ws30r (no ws60r read).
  C1  (agent01 idea 95): the ws3r fence part plus the band part (ws10r, ws15r, ws30r last extrema the same kind, ws60r's
       last 60-min seam jump agreeing, the called kind armed).
Each prediction lasts until the next ws60r-to-oob. Predictions come from each author's own builder (r1_extract.py).

Base: every close50 extremum of ws3r, ws5r, ws10r, ws15r, ws30r with no condition, taken at ws60r's level
(D.base_at_level, weighted by where NEW1's own predictions sit). A day holds when its precision beats that base.

python3 r1_new.py [preds_dir]
"""
import json
import os
import subprocess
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
    '/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad/a05/preds'
PARTS = ('C16', 'C41', 'C1')


def preds_of(cid, w):
    p = os.path.join(PD, cid + '.json')
    if not os.path.exists(p):
        os.makedirs(PD, exist_ok=True)
        out = subprocess.run([sys.executable, os.path.join(HERE, 'r1_extract.py'), cid], capture_output=True,
                             text=True).stdout
        open(p, 'w').write(out.split('@@JSON@@', 1)[1])
    return [tuple(x) for x in json.load(open(p))[w]['P']]


def main(parts=PARTS, name='NEW1'):
    out = {}
    for w in ('1min', '3min'):
        d = h5n.load(w)
        P = sorted(set(x for c in parts for x in preds_of(c, w)))
        s = RS.score(d, P)
        base = [p for L in h5.LINES5 for p in h5.to_preds(h5.extrema(d, L))]
        b = h5n.score(d, base)
        rows = [k for k, kd in P if k >= d['w0'] and d['nxt'][k] >= 0]
        r = h5n.score(d, P)
        rate, per = D.base_at_level(d, b['_rows'], b['_ok'], r['_rows'])
        held = sum(1 for c, p in r['per_day'].values() if p and c / p > rate)
        out[w] = {'events': len(d['ev']), 'events_predicted': s['ev'], 'predictions': s['P'], 'correct': s['C'],
                  'median_lead_min': s['lead'], 'run17': s['run17'], 'lead17': s['lead17'], 'days_held': held,
                  'base_precision': round(float(rate), 3), 'base_at_level': {'above50': per[1], 'below50': per[0]},
                  'per_day': r['per_day'], 'wrong_gaps': s['wrong_gaps'], 'ctl': s['ctl'], 'off': s['off'],
                  'rows_check': len(rows)}
        print(name, w, json.dumps({k: v for k, v in out[w].items() if k != 'per_day'}))
        print('   days', ' '.join('%s:%d/%d' % (k, c, p) for k, (c, p) in r['per_day'].items()))
    json.dump(out, open(os.path.join(HERE, 'r1_%s.json' % name), 'w'), indent=1)
    return out


if __name__ == '__main__':
    main()
    main(('C16', 'C41'), 'NEW1_two_part')
