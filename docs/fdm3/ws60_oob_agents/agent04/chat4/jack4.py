"""Chat round 4 (agent04): test J4 = test J3 (chat3/jack3.py) with the round-3 additions in the pool.
Pool: J3's 58 causal ids plus C78 (= C54 + agent10 i52) and C79 (= C65 + the turn rule on ws3r ws10r ws15r ws30r), both
from chat4/preds. Variant B also adds U2 (= C54 + the turn rule on all five lines), which is not on the list; U2 loses an
exact tie to any C-id.
Vote rule (as J3): one candidate per line set; events predicted on the lower table (desc), then gaps with a wrong call
1min + 3min (asc), then lead17 on the lower table (desc), 'called' and 'earliest' conventions.
Folds: the full week, 17 leave-one-event-out, 7 leave-one-day-out.
Bar (set before the run): the full-week top 5 is C78, C79, C47, C56, C12 in that order, and it holds in a fold when the
5 ids AND their order are the same.
Run: python3 -B jack4.py  -> prints the tables, writes chat4/jack4.json"""
import json
import os
import sys
from collections import Counter

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'chat3'))
import jack3 as J  # noqa: E402

J.P.insert(0, os.path.join(HERE, 'preds'))
J.LINES.update({'C78': J.L6, 'C79': J.L5, 'U2': J.L6})
BASE = list(J.POOL)


def num(cid):
    return 10 ** 6 if cid == 'U2' else int(cid[1:].rstrip('c') or 0)


def top5(PEs, pool, drop, conv):
    best = {}
    for cid in pool:
        kk = J.key(PEs[cid], drop, conv)
        s = (-kk[0], kk[1], -kk[2], num(cid))
        ls = J.LINES[cid]
        if ls not in best or s < best[ls][0]:
            best[ls] = (s, cid, kk)
    return [(c, kk) for s, c, kk in sorted(best.values())[:7]]


def main():
    allc = BASE + ['C78', 'C79', 'U2']
    PEs = {c: {k: J.per_event(k, J.g(c)[k]) for k in ('1min', '3min')} for c in allc}
    F = J.folds('1min')
    out = {}
    for var, pool in (('A: list ids (J3 pool + C78, C79)', BASE + ['C78', 'C79']), ('B: A + U2', allc)):
        for conv in ('called', 'earliest'):
            full = [c for c, kk in top5(PEs, pool, set(), conv)[:5]]
            print('\n### %s; lead17 convention: %s. Full-week top 5: %s\n' % (var, conv, ', '.join(full)))
            print('| fold | top 5 (events lo, wrong gaps, lead17 lo) | 6th, 7th | same 5 ids | same order |')
            print('|---|---|---|---|---|')
            hs = ho = 0; cnt = Counter(); rows = []
            for name, drop in F:
                T = top5(PEs, pool, drop, conv)
                ids = [c for c, kk in T[:5]]
                ss, so = set(ids) == set(full), ids == full
                hs += ss; ho += so; cnt.update(ids)
                fmt = lambda c, kk: '%s (%d, %d, %.1f)' % (c, kk[0], kk[1], kk[2])
                if not so or name == 'full week':
                    print('| %s | %s | %s | %s | %s |' % (name, ', '.join(fmt(c, kk) for c, kk in T[:5]),
                                                        ', '.join(fmt(c, kk) for c, kk in T[5:7]), 'yes' if ss else 'no',
                                                        'yes' if so else 'no'))
                rows.append(dict(fold=name, top=T))
            n = len(F) - 1
            print('| (%d other folds: same 5 ids and order) | | | yes | yes |' % (ho - 1))
            print('\n| variant | convention | folds (excl. full week) | same 5 ids | same 5 ids and order | ids in any fold top 5 (folds, of %d) |' % (n + 1))
            print('|---|---|---|---|---|---|')
            print('| %s | %s | %d | %d | %d | %s |' % (var[:1], conv, n, hs - 1, ho - 1,
                                                    ', '.join('%s %d' % (c, v) for c, v in cnt.most_common())))
            out[var[:1] + ':' + conv] = dict(full=full, rows=rows, same_set=hs - 1, same_order=ho - 1, folds=n)
    json.dump(out, open(os.path.join(HERE, 'jack4.json'), 'w'), indent=0, default=str)


if __name__ == '__main__':
    main()
