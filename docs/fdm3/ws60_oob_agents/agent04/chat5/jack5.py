"""Chat round 5 (agent04): two tests on the pool.

J5 = test J4 (chat4/jack4.py) with the round-4 ids in the pool: J3's 58 causal ids + C78, C79 (round 3) + C80 (= C54 +
the turn rule on all five lines), C81 (= C56 + the turn rule on ws3r), C82 (= C12 + the turn rule on ws3r ws15r ws30r),
C89 (= C12 + the turn rule on ws3r) and C13 + the turn rule on ws3r ws30r (no id; it fills the 6th line set). Every
other round-4 id has the same rows as one of these (chat5/score5.py), so it adds nothing.
  Vote rule (as J3 / J4): one per line set; events on the lower table (desc), then gaps with a wrong 1min + 3min (asc),
  then lead17 on the lower table (desc); 'called' and 'earliest' conventions; the lower id wins an exact tie.
  Folds: the full week, 17 leave-one-event-out, 7 leave-one-day-out.
  Bar (set before the run): the full-week top 5 is C80, C79, C47, C81, C82 in that order, and it holds in a fold when
  the 5 ids AND their order are the same.

G5 = the grow test (agent07's round-4 method, on all five slots): add ONE pool candidate X to a slot id S, with X's lines
inside S's line set (so the line set is kept), and score S + X.
  X counts as a gain when, on both tables, S + X has no more wrong calls than S, 17 / 17 events, no event shorter
  (cannot happen for a union) and a longer lead17 on the lower table.
  Bar (set before the run): the slot is a fixed point when no X is a gain.
Run: python3 -B jack5.py  -> prints the tables, writes chat5/jack5.json"""
import json
import os
import sys
from collections import Counter

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'chat1'))
sys.path.insert(0, os.path.join(HERE, '..', 'chat3'))
import jack3 as J  # noqa: E402
import score as S  # noqa: E402
import score3 as S3  # noqa: E402

J.P.insert(0, os.path.join(HERE, 'preds'))
L4 = 'ws3r ws15r ws30r ws60r'
J.LINES.update({'C78': J.L6, 'C79': J.L5, 'C80': J.L6, 'C81': 'ws3r ws60r', 'C82': L4, 'C89': L4,
                'C13T3b': 'ws3r ws30r ws60r'})
NEWS = ['C78', 'C79', 'C80', 'C81', 'C82', 'C89', 'C13T3b']
POOL = list(J.POOL) + NEWS
FULL_BAR = ['C80', 'C79', 'C47', 'C81', 'C82']
SLOTS = ['C80', 'C79', 'C47', 'C81', 'C82']


def num(cid):
    return 10 ** 6 if cid == 'C13T3b' else int(cid[1:].rstrip('c') or 0)


def top5(PEs, drop, conv):
    best = {}
    for cid in POOL:
        kk = J.key(PEs[cid], drop, conv)
        s = (-kk[0], kk[1], -kk[2], num(cid))
        ls = J.LINES[cid]
        if ls not in best or s < best[ls][0]:
            best[ls] = (s, cid, kk)
    return [(c, kk) for s, c, kk in sorted(best.values())[:7]]


def union(a, b):
    A, B = J.g(a), J.g(b)
    return {k: [[t, kd, None] for t, kd in sorted(set((x[0], x[1]) for x in A[k]) | set((x[0], x[1]) for x in B[k]))]
            for k in ('1min', '3min')}


def summ(G):
    out = {}
    for k in ('1min', '3min'):
        PE = J.per_event(k, G[k])
        evs = sum(1 for v in PE.values() if v[0] is not None)
        R = S.resolve(k, G[k])
        out[k] = dict(ev=evs, wrong=sum(1 for r in R if not r[2]), P=len(R), C=sum(1 for r in R if r[2]),
                      gw=sum(1 for v in PE.values() if v[2]), lead=sum(v[0] or 0 for v in PE.values()) / 17,
                      pe={j: v[0] or 0 for j, v in PE.items()})
    return out


def main():
    PEs = {c: {k: J.per_event(k, J.g(c)[k]) for k in ('1min', '3min')} for c in POOL}
    F = J.folds('1min')
    assert [f[1] for f in F] == [f[1] for f in J.folds('3min')]
    out = {}
    for conv in ('called', 'earliest'):
        full = [c for c, kk in top5(PEs, set(), conv)[:5]]
        print('\n### J5, lead17 convention: %s. Full-week top 5: %s (bar %s: %s)\n' % (
            conv, ', '.join(full), ', '.join(FULL_BAR), 'met' if full == FULL_BAR else 'NOT met'))
        print('| fold | top 5 (events lo, wrong gaps, lead17 lo) | 6th, 7th | same 5 ids | same order |')
        print('|---|---|---|---|---|')
        hs = ho = 0; cnt = Counter(); rows = []
        for name, drop in F:
            T = top5(PEs, drop, conv)
            ids = [c for c, kk in T[:5]]
            ss, so = set(ids) == set(full), ids == full
            hs += ss; ho += so; cnt.update(ids)
            fmt = lambda c, kk: '%s (%d, %d, %.1f)' % (c, kk[0], kk[1], kk[2])
            if not so or name == 'full week':
                print('| %s | %s | %s | %s | %s |' % (name, ', '.join(fmt(c, kk) for c, kk in T[:5]),
                                                    ', '.join(fmt(c, kk) for c, kk in T[5:7]), 'yes' if ss else 'no',
                                                    'yes' if so else 'no'))
            rows.append(dict(fold=name, top=T))
        print('| (%d other folds: same 5 ids and order) | | | yes | yes |' % (ho - 1))
        n = len(F) - 1
        print('\n| convention | folds (excl. full week) | same 5 ids | same 5 ids and order | ids in any fold top 5 (folds, of %d) |' % (n + 1))
        print('|---|---|---|---|---|')
        print('| %s | %d | %d | %d | %s |' % (conv, n, hs - 1, ho - 1, ', '.join('%s %d' % (c, v) for c, v in cnt.most_common())))
        out['J5:' + conv] = dict(full=full, rows=rows, same_set=hs - 1, same_order=ho - 1, folds=n)

    print('\n### G5: one addition X (lines inside the slot\'s line set) to each slot id\n')
    print('| slot | X tried | X that are gains | gain X: lead17 lower table S -> S + X | events lengthened 1m ; 3m | the call behind the gain (1min) | armed |')
    print('|---|---|---|---|---|---|---|')
    a_o, a_u = {}, {}
    for k in ('1min', '3min'):
        a_o[k], a_u[k] = S3.armed_mask(k)
    G5 = {}
    for s in SLOTS:
        base = summ(J.g(s))
        lo = '1min' if base['1min']['lead'] <= base['3min']['lead'] else '3min'
        ls = set(J.LINES[s].split())
        tried, gains = 0, []
        for x in POOL:
            if x == s or not set(J.LINES[x].split()) <= ls:
                continue
            tried += 1
            u = summ(union(s, x))
            ok = all(u[k]['ev'] == 17 and u[k]['wrong'] <= base[k]['wrong'] for k in ('1min', '3min'))
            lo_u = '1min' if u['1min']['lead'] <= u['3min']['lead'] else '3min'
            if ok and u[lo_u]['lead'] > base[lo]['lead'] + 1e-9:
                lng = [sum(1 for j in u[k]['pe'] if u[k]['pe'][j] > base[k]['pe'].get(j, 0)) for k in ('1min', '3min')]
                # the call that sets each lengthened event (1min)
                d, ev, evi, evk, idx = S.get('1min')
                R = S.resolve('1min', union(s, x)['1min'])
                calls = []
                for j in sorted(u['1min']['pe']):
                    if u['1min']['pe'][j] > base['1min']['pe'].get(j, 0):
                        r = next(r for r in R if r[3] == j and r[2])
                        arm = a_o['1min'][r[0]] if r[1] == 'over77' else a_u['1min'][r[0]]
                        calls.append('%s %s -> #%d %s (%d -> %d)' % (d['ts_utc'][r[0]], r[1], j, d['ts_utc'][evi[j]],
                                                                    base['1min']['pe'].get(j, 0), u['1min']['pe'][j]) + ('' if arm else ' NOT armed'))
                gains.append(dict(x=x, lead=(base[lo]['lead'], u[lo_u]['lead']), lng=lng, calls=calls,
                                  wrong=(u['1min']['wrong'], u['3min']['wrong'])))
        G5[s] = dict(tried=tried, gains=gains)
        if not gains:
            print('| %s | %d | none | - | - | - | - |' % (s, tried))
        for gg in gains:
            print('| %s | %d | %s | %.1f -> %.1f | %d ; %d | %s | - |' % (s, tried, gg['x'], gg['lead'][0], gg['lead'][1],
                                                                       gg['lng'][0], gg['lng'][1], '; '.join(gg['calls']) or '(3min only)'))
    out['G5'] = G5
    json.dump(out, open(os.path.join(HERE, 'jack5.json'), 'w'), indent=0, default=str)


if __name__ == '__main__':
    main()
