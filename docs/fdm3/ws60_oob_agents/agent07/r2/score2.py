"""round 2: score every candidate (round-1 dumps in agent07/r1/preds, round-2 dumps in agent07/r2/preds, all made by the
authors' own code) with ONE scorer (agent07/r1/score1.py: a prediction lasts until the next 50-crossed ws60r-to-oob),
both tables. Read only; writes agent07/r2/score2.json.
Extra columns:
  lead17   mean over all 17 events of the earliest-correct lead, a missed event counted as 0 (min)
  run17    mean over all 17 events of the lead from the first row of the LAST unbroken run of correct predictions
           before the event (0 when the last prediction before it is wrong or there is none) (min)
  wgaps    gaps (one per event) holding at least one wrong prediction
python3 score2.py [CID ...]"""
import json, os, sys
import numpy as np
sys.dont_write_bytecode = True
R1 = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r1'
HERE = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r2'
sys.path.insert(0, R1)
import score1 as S  # noqa: E402

SETS = {
    'C51': ['A01NEW1'], 'C63': ['A10V3'], 'C52': ['A01NEW2'], 'C64': ['A10V4'], 'C53': ['A03NEW1'],
    'C54': ['C1', 'C16', 'C41c'], 'C55': ['C1', 'C41c'], 'C56': ['C48c_a04'], 'C59': ['C48c_a08'],
    'C57': ['C16', 'C41', 'C1'], 'C58': ['C32', 'C41'], 'C62': ['C41', 'C32'],
    'C60': ['A01NEW1', 'C41'], 'C61': ['A01NEW2', 'C41'],
}


def load(cid, k):
    d, ev, idx, evi, evk = S.get(k)
    p2 = os.path.join(HERE, 'preds', cid + '.json')
    if os.path.exists(p2):
        raw = json.load(open(p2))[k]
        return [(idx[r[0]], r[1]) for r in raw]
    return S.load_preds(cid, k)


def preds(cid, k):
    P = []
    for m in SETS.get(cid, [cid]):
        P += load(m, k)
    return sorted(set((int(a), b) for a, b in [(p[0], p[1]) for p in P]))


def extra(k, P):
    d, ev, idx, evi, evk = S.get(k)
    r = S.score(k, P, sub=False)
    lf = r['per_event_lead_first']; called = r['per_event_called']
    r['lead17'] = round(float(np.mean([lf.get(j, 0) for j in range(len(evi))])), 1)
    r['run17'] = round(float(np.mean([called.get(j, 0) for j in range(len(evi))])), 1)
    return r


if __name__ == '__main__':
    ids = sys.argv[1:] or list(SETS)
    out = {}
    print('| id | table | C/P | events | median lead (earliest correct) | lead17 | run17 | gaps with a wrong | days with a wrong |')
    print('|---|---|---|---|---|---|---|---|---|')
    for cid in ids:
        out[cid] = {}
        for k in ('1min', '3min'):
            r = extra(k, preds(cid, k)); out[cid][k] = r
            print('| %s | %s | %d/%d | %d/17 | %s | %s | %s | %d | %d |' % (cid, k, r['C'], r['P'], r['ev'], r['lead_first'],
                  r['lead17'], r['run17'], r['dirty'], r['days_wrong']))
    json.dump(out, open(os.path.join(HERE, 'score2.json'), 'w'), default=lambda o: o.item() if hasattr(o, 'item') else str(o))
