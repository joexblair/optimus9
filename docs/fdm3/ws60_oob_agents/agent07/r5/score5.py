"""round 5: score the ids I vote for and their rivals from the FRESH round-5 dumps (agent07/r5/preds, each part from
its author's own code; C13 / C14 from my round-1 dumps), one scorer (agent07/r1/score1.py: a call lasts until the next
50-crossed ws60r-to-oob), both tables. Read only; writes agent07/r5/score5.json and prints markdown.
  lead17  mean over the 17 events of the earliest-correct lead, a missed event counted as 0 (min)
  run17   the same from the first row of the unbroken run of correct calls that ends at the event (min)
  wgaps   gaps (one per event) holding >= 1 wrong call
  base    every Rule A extremum of the trigger lines (agent07/r2/new2.py rule_a) PLUS every turn-rule extremum of the
          turn part's lines (r5/preds/BT*), same kind, no condition, at ws60r level (D.base_at_level)
python3 -B score5.py [dp]   (dp: the turn part's dp, default 10)"""
import json, os, sys
import numpy as np
sys.dont_write_bytecode = True
A7 = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07'
sys.path.insert(0, A7 + '/r2'); sys.path.insert(0, A7 + '/r1')
import score1 as S
import new2 as B
R5 = A7 + '/r5/preds'
L5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'); L4 = ('ws3r', 'ws10r', 'ws15r', 'ws30r')
# id: (parts, Rule A trigger lines, turn part)
SETS = {'C54': (['C1', 'C16', 'C41c'], L5, None), 'C65': (['C65'], L4, None),
        'C78': (['C1', 'C16', 'C41c'], L5, 'T52'), 'C80': (['C1', 'C16', 'C41c'], L5, 'T5'),
        'C79': (['C65'], L4, 'T4'), 'C47': (['C47'], ('ws3r', 'ws5r', 'ws10r'), None),
        'C56': (['C48c'], ('ws3r',), None), 'C81': (['C48c'], ('ws3r',), 'T1'),
        'C12': (['C12'], ('ws3r',), None), 'C82': (['C12'], ('ws3r',), 'T3a'), 'C89': (['C12'], ('ws3r',), 'T1'),
        'C13': (['r1:C13'], ('ws3r',), None), 'C13+T3b': (['r1:C13'], ('ws3r',), 'T3b'),
        'C14': (['r1:C14'], ('ws3r',), None), 'C14+T1': (['r1:C14'], ('ws3r',), 'T1')}
ORDER = ['C54', 'C78', 'C80', 'C65', 'C79', 'C47', 'C56', 'C81', 'C12', 'C89', 'C82', 'C13', 'C13+T3b', 'C14', 'C14+T1']


def part(m, k):
    d, ev, idx, evi, evk = S.get(k)
    f = A7 + '/r1/preds/%s.json' % m[3:] if m.startswith('r1:') else os.path.join(R5, m + '.json')
    return [(idx[r[0]], r[1]) for r in json.load(open(f))[k]]


def preds(cid, k, dp=10.0):
    parts, _, t = SETS[cid]
    ms = list(parts) + ([t if dp == 10.0 else '%s@%g' % (t, dp)] if t else [])
    return sorted(set(p for m in ms for p in part(m, k)))


def base(k, cid, P):
    d, ev, idx, evi, evk = S.get(k)
    parts, trig, t = SETS[cid]
    LB = 120 // S.STEP[k]
    Bs = set(p for L in trig for p in B.rule_a(d, L, LB))
    if t:
        Bs |= set(part('B' + t, k))
    rows, ok = [], []
    for i, kd in sorted(Bs):
        if not d['in_window'][i]:
            continue
        j = int(np.searchsorted(evi, i, side='right'))
        if j >= len(evi):
            continue
        rows.append(i); ok.append(evk[j] == kd)
    prow = [i for i, kd in P if d['in_window'][i] and np.searchsorted(evi, i, side='right') < len(evi)]
    return B.D.base_at_level(d, rows, ok, prow)


def run(cid, k, dp=10.0, with_base=True):
    d, ev, idx, evi, evk = S.get(k)
    P = preds(cid, k, dp)
    r = S.score(k, P, sub=False)
    lf = r['per_event_lead_first']; called = r['per_event_called']
    out = dict(C=r['C'], P=r['P'], ev=r['ev'], lead=r['lead_first'], wgaps=r['dirty'], clean=r['clean'],
               lead17=round(float(np.mean([lf.get(j, 0) for j in range(len(evi))])), 1),
               run17=round(float(np.mean([called.get(j, 0) for j in range(len(evi))])), 1),
               per_day=r['per_day'], per_event=[lf.get(j, 0) for j in range(len(evi))],
               per_event_called=[called.get(j, 0) for j in range(len(evi))])
    if with_base:
        rate, per = base(k, cid, P)
        out['base'] = round(float(rate), 3)
        out['held'] = sum(1 for dd, (c, p) in r['per_day'].items() if p and c / p > rate)
    return out


if __name__ == '__main__':
    dp = float(sys.argv[1]) if len(sys.argv) > 1 else 10.0
    out = {}
    print('| id | table | C/P | events | median lead | lead17 | run17 | gaps with a wrong | base at level | days held | per day C/P (09-28 .. 10-04) |')
    print('|---|---|---|---|---|---|---|---|---|---|---|')
    for cid in ORDER:
        out[cid] = {}
        for k in ('1min', '3min'):
            x = run(cid, k, dp); out[cid][k] = x
            pdd = ' '.join('%d/%d' % tuple(x['per_day'][dd]) for dd in S.DAYS)
            print('| %s | %s | %d/%d | %d / 17 | %s | %.1f | %.1f | %d | %.3f | %d / 7 | %s |' % (
                cid, k, x['C'], x['P'], x['ev'], x['lead'], x['lead17'], x['run17'], x['wgaps'], x['base'], x['held'], pdd))
    json.dump(out, open(A7 + '/r5/score5%s.json' % ('' if dp == 10.0 else '_dp%g' % dp), 'w'), default=float, indent=0)
