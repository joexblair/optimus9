"""round 3: score the 5 voted ids and their nearest rivals from the FRESH round-3 dumps (agent07/r3/preds, each part
from its author's own code; C53 / C13 from the round-1 / round-2 dumps), one scorer (agent07/r1/score1.py: a call lasts
until the next 50-crossed ws60r-to-oob), both tables. Read only; writes agent07/r3/score3.json and prints markdown.
Columns:
  lead17   mean over all 17 events of the earliest-correct lead, a missed event counted as 0 (min)
  ceil     lead17 / the mean gap length over the 17 events (the longest lead any rule can have: a call on the first
           in-window row after the previous event)
  clean    gaps (one per event) with >= 1 call and every call in it correct; wgaps = gaps with >= 1 wrong call
  clean_lb Wilson 95% lower bound of clean / 17 (the event gap is the unit, not the row)
  base     uniform base (agent07/r2/new2.py: every Rule A extremum of the trigger lines, at ws60r level)
python3 -B score3.py"""
import json, os, sys
import numpy as np
sys.dont_write_bytecode = True
A7 = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07'
sys.path.insert(0, A7 + '/r2'); sys.path.insert(0, A7 + '/r1')
import score1 as S
import new2 as B   # base(); its main block does not run on import
R3 = A7 + '/r3/preds'
SETS = {'C54': ['C1', 'C16', 'C41c'], 'C65': ['C65'], 'C65u': ['A01NEW2', 'C41c'], 'C47': ['C47'], 'C56': ['C48c'],
        'C12': ['C12'], 'C55': ['C1', 'C41c'], 'C52': ['A01NEW2'], 'C53': ['r2:A03NEW1'], 'C13': ['r1:C13']}
B.TRIG['C65'] = B.TRIG['C65u'] = B.TRIG['NEW1']; TRIG = B.TRIG


def part(m, k):
    d, ev, idx, evi, evk = S.get(k)
    if m.startswith('r2:'):
        f = A7 + '/r2/preds/%s.json' % m[3:]
    elif m.startswith('r1:'):
        f = A7 + '/r1/preds/%s.json' % m[3:]
    else:
        f = os.path.join(R3, m + '.json')
    return [(idx[r[0]], r[1]) for r in json.load(open(f))[k]]


def preds(cid, k):
    return sorted(set(p for m in SETS[cid] for p in part(m, k)))


if __name__ == '__main__':
    ids = ['C54', 'C65', 'C65u', 'C47', 'C56', 'C12', 'C53', 'C55', 'C52', 'C13']
    out = {}
    print('| id | table | C/P | events | median lead | lead17 | ceil | run17 | clean / 17 | clean_lb | wgaps | base | days held | per day C/P |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for cid in ids:
        out[cid] = {}
        for k in ('1min', '3min'):
            d, ev, idx, evi, evk = S.get(k)
            first = int(np.flatnonzero(d['in_window'])[0])
            gaps = [(evi[j] - (evi[j - 1] if j else first)) * S.STEP[k] for j in range(len(evi))]
            P = preds(cid, k)
            r = S.score(k, P, sub=False)
            lf = r['per_event_lead_first']; called = r['per_event_called']
            lead17 = float(np.mean([lf.get(j, 0) for j in range(len(evi))]))
            run17 = float(np.mean([called.get(j, 0) for j in range(len(evi))]))
            rate, per = B.base(k, cid if cid in TRIG else 'C54', P)
            held = sum(1 for dd, (c, p) in r['per_day'].items() if p and c / p > rate)
            pdd = ' '.join('%d/%d' % tuple(r['per_day'][dd]) for dd in S.DAYS)
            print('| %s | %s | %d/%d | %d/17 | %s | %.1f | %.3f | %.1f | %d | %.3f | %d | %.3f | %d/7 | %s |' % (
                cid, k, r['C'], r['P'], r['ev'], r['lead_first'], lead17, lead17 / np.mean(gaps), run17, r['clean'],
                r['clean_lb'], r['dirty'], rate, held, pdd))
            out[cid][k] = dict(C=r['C'], P=r['P'], ev=r['ev'], lead=r['lead_first'], lead17=round(lead17, 1),
                               ceil=round(lead17 / np.mean(gaps), 3), run17=round(run17, 1), clean=r['clean'],
                               clean_lb=r['clean_lb'], wgaps=r['dirty'], base=rate, held=held, per_day=r['per_day'],
                               per_event=lf, gap17=round(float(np.mean(gaps)), 1))
    json.dump(out, open(A7 + '/r3/score3.json', 'w'), default=float, indent=0)
