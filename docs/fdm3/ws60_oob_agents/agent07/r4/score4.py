"""round 4: score the 5 ids voted in round 3 (C54 C65 C47 C56 C12), agent05's C78 / C79, agent05's U2 (C54 + turn rule
on all five lines) and the nearest rivals (C53, C13), from the FRESH round-4 dumps (agent07/r4/preds, each part from its
author's own code; C13 from the round-1 dump), one scorer (agent07/r1/score1.py: a call lasts until the next 50-crossed
ws60r-to-oob), both tables. Read only; writes agent07/r4/score4.json and prints markdown.
Columns:
  lead17   mean over all 17 events of the earliest-correct lead, a missed event counted as 0 (min)
  run17    mean over all 17 events of the called lead (from the first row of the unbroken run of correct calls that
           ends at the event; 0 when the last call before the event is wrong or there is none) (min)
  clean    gaps (one per event) with >= 1 call and every call in it correct; wgaps = gaps with >= 1 wrong call
  base     uniform base (agent07/r2/new2.py: every Rule A extremum of the trigger lines, at ws60r level)
python3 -B score4.py"""
import json, os, sys
import numpy as np
sys.dont_write_bytecode = True
A7 = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07'
sys.path.insert(0, A7 + '/r2'); sys.path.insert(0, A7 + '/r1')
import score1 as S
import new2 as B   # base(); its main block does not run on import
R4 = A7 + '/r4/preds'
SETS = {'C54': ['C1', 'C16', 'C41c'], 'C65': ['C65'], 'C78': ['C1', 'C16', 'C41c', 'T52'], 'C79': ['C65', 'T4'],
        'U2': ['C1', 'C16', 'C41c', 'T5'], 'C47': ['C47'], 'C56': ['C48c'], 'C12': ['C12'], 'C53': ['A03NEW1'],
        'C13': ['r1:C13'], 'T52': ['T52'], 'T4': ['T4']}
L5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'); L4 = ('ws3r', 'ws10r', 'ws15r', 'ws30r')
B.TRIG.update({'C65': L4, 'C78': L5, 'C79': L4, 'U2': L5, 'T52': ('ws3r', 'ws5r', 'ws10r'), 'T4': L4})
TRIG = B.TRIG


def part(m, k):
    d, ev, idx, evi, evk = S.get(k)
    f = A7 + '/r1/preds/%s.json' % m[3:] if m.startswith('r1:') else os.path.join(R4, m + '.json')
    return [(idx[r[0]], r[1]) for r in json.load(open(f))[k]]


def preds(cid, k):
    return sorted(set(p for m in SETS[cid] for p in part(m, k)))


def run(cid, k):
    d, ev, idx, evi, evk = S.get(k)
    P = preds(cid, k)
    r = S.score(k, P, sub=False)
    lf = r['per_event_lead_first']; called = r['per_event_called']
    lead17 = float(np.mean([lf.get(j, 0) for j in range(len(evi))]))
    run17 = float(np.mean([called.get(j, 0) for j in range(len(evi))]))
    rate, per = B.base(k, cid, P)
    held = sum(1 for dd, (c, p) in r['per_day'].items() if p and c / p > rate)
    return dict(C=r['C'], P=r['P'], ev=r['ev'], lead=r['lead_first'], lead17=round(lead17, 1), run17=round(run17, 1),
                clean=r['clean'], wgaps=r['dirty'], base=round(rate, 3), held=held, per_day=r['per_day'],
                per_event=lf, per_event_called=called)


if __name__ == '__main__':
    ids = ['C54', 'C78', 'U2', 'C65', 'C79', 'C47', 'C56', 'C12', 'C53', 'C13', 'T52', 'T4']
    out = {}
    print('| id | table | C/P | events | median lead | lead17 | run17 | clean / 17 | gaps with a wrong | base at level | days held | per day C/P |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for cid in ids:
        out[cid] = {}
        for k in ('1min', '3min'):
            x = run(cid, k); out[cid][k] = x
            pdd = ' '.join('%d/%d' % tuple(x['per_day'][dd]) for dd in S.DAYS)
            print('| %s | %s | %d/%d | %d/17 | %s | %.1f | %.1f | %d | %d | %.3f | %d/7 | %s |' % (
                cid, k, x['C'], x['P'], x['ev'], x['lead'], x['lead17'], x['run17'], x['clean'], x['wgaps'], x['base'],
                x['held'], pdd))
    json.dump(out, open(A7 + '/r4/score4.json', 'w'), default=float, indent=0)
