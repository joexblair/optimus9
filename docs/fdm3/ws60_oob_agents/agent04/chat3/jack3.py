"""Chat round 3 (agent04): test J3 - does the agreed top 5 survive when one event, or one day, is left out?
Pool: every causal candidate captured from its author's builder (chat1/chat2/chat3 preds). C41, C48 and the unions that
hold C41 read rows after T, so they are left out; their causal forms (C41c, C56 = C48c, C54, C58c, C60c, C65) are in.
Vote rule (the one most agents use): one candidate per line set; order by
  1. events predicted on the lower table (desc);
  2. gaps with a wrong call, 1min + 3min (asc);
  3. lead17 on the lower table (desc): mean lead over the events in the fold, a miss = 0. Two conventions:
     'called' (from the first row of the unbroken correct run that ends at the event) and 'earliest' (earliest correct).
Folds: none (the full week); 17 leave-one-event-out (event j and every call pointing at it are dropped); 7
leave-one-day-out (the events whose row is on that day, and every call pointing at them, are dropped).
The bar, set before the run: the top 5 holds when the 5 ids AND their order equal the full-week top 5 in the fold.
Run: python3 -B jack3.py  -> prints the tables, writes chat3/jack3.json"""
import json
import os
import sys
from collections import Counter

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'chat1'))
import score as S  # noqa: E402
# LINES copied from chat1/rank.py (importing rank runs ctrl2's prints)
LINES = {
 'C1': 'ws3r ws10r ws15r ws30r ws60r', 'C2': 'ws3r ws10r ws15r ws30r ws60r', 'C3': 'ws3r ws10r ws15r ws30r ws60r',
 'C4': 'ws3r ws60r', 'C5': 'ws3r ws10r ws15r ws30r ws60r', 'C6': 'ws3r ws15r ws30r ws60r', 'C7': 'ws3r ws15r ws30r ws60r',
 'C8': 'ws3r ws15r ws30r ws60r', 'C9': 'ws3r ws60r', 'C10': 'ws3r ws15r ws30r ws60r',
 'C11': 'ws3r ws5r ws10r ws15r ws30r ws60r', 'C12': 'ws3r ws15r ws30r ws60r', 'C13': 'ws3r ws30r ws60r', 'C14': 'ws3r ws60r',
 'C15': 'ws5r ws15r ws30r ws60r', 'C16': 'ws3r ws5r ws10r ws15r ws30r ws60r', 'C17': 'ws3r ws5r ws30r ws60r',
 'C18': 'ws3r ws30r ws60r', 'C19': 'ws3r ws5r ws60r', 'C20': 'ws5r ws30r ws60r', 'C21': 'ws3r ws5r ws10r ws15r ws30r',
 'C22': 'ws30r', 'C23': 'ws3r ws5r ws10r ws15r ws30r', 'C24': 'ws3r ws5r ws10r ws15r ws30r', 'C25': 'ws3r ws5r ws10r ws15r ws30r',
 'C26': 'ws10r ws60r', 'C27': 'ws10r ws30r ws60r', 'C28': 'ws10r ws30r ws60r', 'C29': 'ws10r ws15r ws30r ws60r',
 'C30': 'ws10r ws30r ws60r', 'C31': 'ws3r ws10r ws15r ws30r', 'C32': 'ws3r ws10r ws15r ws30r', 'C33': 'ws3r ws10r ws30r',
 'C34': 'ws15r ws30r', 'C35': 'ws3r ws5r ws10r ws15r ws30r', 'C36': 'ws3r ws60r', 'C37': 'ws10r ws30r ws60r',
 'C38': 'ws3r ws5r ws10r ws15r ws30r ws60r', 'C39': 'ws5r ws60r', 'C40': 'ws3r ws10r ws30r ws60r',
 'C41': 'ws3r ws10r ws15r ws30r', 'C42': 'ws3r ws10r ws30r', 'C43': 'ws3r ws5r ws10r ws15r ws30r', 'C44': 'ws10r ws30r',
 'C45': 'ws10r ws15r ws30r', 'C46': 'ws3r ws5r ws10r ws15r ws30r ws60r', 'C47': 'ws3r ws5r ws10r ws60r',
 'C48': 'ws3r ws60r', 'C41c': 'ws3r ws10r ws15r ws30r', 'C48c': 'ws3r ws60r', 'C49': 'ws3r ws5r ws10r ws30r ws60r', 'C50': 'ws5r ws60r'}

P = [os.path.join(HERE, 'preds'), os.path.join(HERE, '..', 'chat2', 'preds'), os.path.join(HERE, '..', 'chat1', 'preds')]
L5 = 'ws3r ws10r ws15r ws30r ws60r'
L6 = 'ws3r ws5r ws10r ws15r ws30r ws60r'
LINES.update({'C51': L6, 'C52': L5, 'C53': L6, 'C54': L6, 'C55': L5, 'C56': 'ws3r ws60r', 'C65': L5,
              'C58c': 'ws3r ws10r ws15r ws30r', 'C60c': L6})
NONCAUSAL = {'C41', 'C48', 'C48c'}          # C48c is the same rows as C56; C56 carries the id
POOL = [c for c in LINES if c not in NONCAUSAL]
STEP = {'1min': 1, '3min': 3}


def g(cid):
    for p in P:
        f = os.path.join(p, cid + '.json')
        if os.path.exists(f):
            return json.load(open(f))
    raise SystemExit(cid)


def per_event(k, Pr):
    """event j -> (earliest-correct lead, called lead, has a wrong call)"""
    d, ev, evi, evk, idx = S.get(k)
    byj = {}
    for r, kind, ok, j in S.resolve(k, Pr):
        byj.setdefault(j, []).append((r, ok))
    out = {}
    for j, L in byj.items():
        first = next((r for r, ok in L if ok), None)
        run = None
        for r, ok in L:
            if ok and run is None:
                run = r
            elif not ok:
                run = None
        e = None if first is None else (evi[j] - first) * STEP[k]
        c = None if run is None else (evi[j] - run) * STEP[k]
        out[j] = (e, c, any(not ok for r, ok in L))
    return out


def folds(k):
    d, ev, evi, evk, idx = S.get(k)
    F = [('full week', set())]
    F += [('without event %s' % d['ts_utc'][evi[j]][:16], {j}) for j in range(len(evi))]
    for day in S.DAYS:
        F.append(('without day %s' % day, {j for j in range(len(evi)) if d['ts_utc'][evi[j]][5:10] == day}))
    return F


def key(PE, drop, conv):
    """(events lower table, wrong gaps 1+3, lead17 lower table) for one candidate in one fold"""
    evs, wg, lead = [], 0, []
    for k in ('1min', '3min'):
        n = 17 - len(drop)
        pe = {j: v for j, v in PE[k].items() if j not in drop}
        evs.append(sum(1 for v in pe.values() if v[0] is not None))
        wg += sum(1 for v in pe.values() if v[2])
        i = 0 if conv == 'earliest' else 1
        lead.append(sum(v[i] or 0 for v in pe.values()) / n)
    return min(evs), wg, min(lead)


def top5(PEs, drop, conv):
    best = {}
    for cid in POOL:
        kk = key(PEs[cid], drop, conv)
        s = (-kk[0], kk[1], -kk[2], int(cid[1:].rstrip('c') or 0))       # lower id wins an exact tie
        ls = LINES[cid]
        if ls not in best or s < best[ls][0]:
            best[ls] = (s, cid, kk)
    order = sorted(best.values())
    return [(c, kk) for s, c, kk in order[:7]]


def main():
    PEs = {c: {k: per_event(k, g(c)[k]) for k in ('1min', '3min')} for c in POOL}
    out = {}
    F = folds('1min')
    F3 = folds('3min')
    assert [f[1] for f in F] == [f[1] for f in F3], 'event order differs between tables'
    for conv in ('called', 'earliest'):
        full = [c for c, kk in top5(PEs, set(), conv)[:5]]
        print('\n### lead17 convention: %s. Full-week top 5: %s\n' % (conv, ', '.join(full)))
        print('| fold | top 5 (events lo, wrong gaps, lead17 lo) | 6th, 7th | same 5 ids | same order |')
        print('|---|---|---|---|---|')
        held_set = held_ord = 0; cnt = Counter(); rows = []
        for name, drop in F:
            T = top5(PEs, drop, conv)
            ids = [c for c, kk in T[:5]]
            ss, so = set(ids) == set(full), ids == full
            held_set += ss; held_ord += so
            cnt.update(ids)
            fmt = lambda c, kk: '%s (%d, %d, %.1f)' % (c, kk[0], kk[1], kk[2])
            print('| %s | %s | %s | %s | %s |' % (name, ', '.join(fmt(c, kk) for c, kk in T[:5]),
                                                ', '.join(fmt(c, kk) for c, kk in T[5:7]), 'yes' if ss else 'no',
                                                'yes' if so else 'no'))
            rows.append(dict(fold=name, top=T))
        n = len(F) - 1
        print('\n| convention | folds (excl. full week) | same 5 ids | same 5 ids and order | ids in any fold top 5 (folds, of %d) |' % (n + 1))
        print('|---|---|---|---|---|')
        print('| %s | %d | %d | %d | %s |' % (conv, n, held_set - 1, held_ord - 1,
                                             ', '.join('%s %d' % (c, v) for c, v in cnt.most_common())))
        out[conv] = dict(full=full, rows=rows, same_set=held_set - 1, same_order=held_ord - 1, folds=n)
    json.dump(out, open(os.path.join(HERE, 'jack3.json'), 'w'), indent=0, default=str)


if __name__ == '__main__':
    main()
