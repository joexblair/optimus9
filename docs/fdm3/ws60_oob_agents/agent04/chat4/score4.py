"""Chat round 4 (agent04): score the fresh captures (chat4/preds) with ONE scorer (chat1/score.py: a call lasts until the
next 50-crossed ws60r-to-oob; (row, kind) once; in-window rows with a next event only).
1. every voted / proposed id against its author's reported numbers (C54 C65 C47 C56 C12 C78 C79);
2. the fresh captures against my round-3 captures (chat3/preds), row by row;
3. my turn-rule parts T3 / T4 / T5 (agent10 code) against agent05's round-3 builds of the same parts, row by row;
4. per-event EARLIEST-correct lead (min) for C54, C78, U2, C65, C79, C47 and the gap from the previous event;
5. dominance: events where the union is longer / shorter than its base id;
6. per day C/P.
Columns: gw = gaps with a wrong call; m17e = mean earliest-correct lead over 17 events (miss = 0) = agent05's lead17;
unarmed = calls made while the called kind is not armed (ws60r under 50 since its last cross over 77 arms over77).
Run: python3 -B score4.py -> prints the tables, writes chat4/score4.json"""
import json
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'chat1'))
sys.path.insert(0, os.path.join(HERE, '..', 'chat3'))
import score as S  # noqa: E402
import score3 as S3  # noqa: E402

P4 = os.path.join(HERE, 'preds')
P3 = os.path.join(HERE, '..', 'chat3', 'preds')
A05 = '/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad/a05/r3preds'
# (P, C, events_predicted, median lead, days held, base) as the round-4 candidate list prints them
REP = {
    'C54': ((282, 282, 17, 536, 7, .4964), (217, 217, 17, 534, 7, .4961)),
    'C65': ((282, 282, 17, 536, 7, .633), (203, 203, 17, 534, 7, .642)),
    'C47': ((384, 380, 17, 477, 7, .5322), (268, 266, 17, 468, 7, .5465)),
    'C56': ((216, 212, 17, 477, 7, .5045), (165, 161, 17, 462, 7, .5058)),
    'C12': ((204, 203, 17, 486, 7, .5355), (155, 153, 17, 486, 7, .5371)),
    'C78': ((431, 431, 17, 536, 7, .497), (327, 327, 17, 534, 7, .496)),
    'C79': ((382, 382, 17, 536, 7, .499), (286, 286, 17, 534, 7, .499)),
}
POOL = ['C54', 'C78', 'U2', 'C65', 'C79', 'C47', 'C56', 'C12', 'C1', 'C16', 'C41c', 'C52', 'C55', 'T3', 'T4', 'T5']
A05N = {'T3': 'A10i52', 'T4': 'A10i52L:ws3r,ws10r,ws15r,ws30r', 'T5': 'A10i52L:ws3r,ws5r,ws10r,ws15r,ws30r'}
PAIRS = [('C78', 'C54'), ('U2', 'C54'), ('U2', 'C78'), ('C79', 'C65'), ('C78', 'C47'), ('C79', 'C47')]
PEV = ['C54', 'C78', 'U2', 'C65', 'C79', 'C47']


def g(cid, where=P4):
    return json.load(open(os.path.join(where, cid + '.json')))


def a05(name, k):
    f = os.path.join(A05, name + '.out')
    if not os.path.exists(f):
        return None
    t = open(f).read()
    js = json.loads(t[t.index('@@JSON@@') + 8:])
    d, ev, evi, evk, idx = S.get(k)
    q = js[k]
    assert q['n'] == len(d['ts_utc']), (name, k)
    return [[str(d['ts_utc'][int(r)]), 'over77' if kd in ('over77', 1, 'trough') else 'under23', None] for r, kd in q['P']]


def main():
    res = {}
    print('| id | table | C/P reported | C/P re-run | events rep / re-run | median lead rep / re-run | days held rep / re-run | match | gaps with a wrong | unarmed calls | m17e (lead17) | level base re-run (author base rows) / reported |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for cid in POOL:
        G = g(cid); res[cid] = {}
        for t, k in enumerate(('1min', '3min')):
            s = S3.stats(k, G[k], G['b' + k])
            res[cid][k] = s
            rp = REP.get(cid, (None, None))[t]
            if rp:
                m = (s['P'], s['C'], s['evp'], s['held']) == (rp[0], rp[1], rp[2], rp[4]) and s['lead'] is not None and abs(s['lead'] - rp[3]) < .01
                rs = ('%d/%d' % (rp[1], rp[0]), '%d' % rp[2], '%g' % rp[3], '%d' % rp[4], 'yes' if m else 'NO', '%g' % rp[5])
            else:
                rs = ('-', '-', '-', '-', '-', '-')
            print('| %s | %s | %s | %d/%d | %s / %d | %s / %s | %s / %d | %s | %d | %d | %.1f | %s / %s |' % (
                cid, k, rs[0], s['C'], s['P'], rs[1], s['evp'], rs[2], s['lead'], rs[3], s['held'], rs[4], s['gw'],
                s['unarmed'], s['m17e'], '-' if s['lvl'] is None else '%.3f' % s['lvl'], rs[5]))
    print()
    print('| capture | table | in-window rows round 4 | rows compared | only round 4 | only other | identical |')
    print('|---|---|---|---|---|---|---|')
    for cid in POOL:
        for k in ('1min', '3min'):
            A = S3.rows(k, g(cid)[k])
            if os.path.exists(os.path.join(P3, cid + '.json')):
                B = S3.rows(k, g(cid, P3)[k]); lab = 'my round 3'
            elif cid in A05N:
                q = a05(A05N[cid], k)
                if q is None:
                    continue
                B = S3.rows(k, q); lab = "agent05 round 3 build %s" % A05N[cid]
            else:
                continue
            print('| %s vs %s | %s | %d | %d | %d | %d | %s |' % (cid, lab, k, len(A), len(B), len(A - B), len(B - A), 'yes' if A == B else 'no'))
    print()
    # per-event earliest-correct lead
    for k in ('1min', '3min'):
        d, ev, evi, evk, idx = S.get(k)
        st = S.STEP[k]
        print('| # (%s) | event | kind | gap from previous event (min) | %s |' % (k, ' | '.join(PEV)))
        print('|---|---|---|---|' + '---|' * len(PEV))
        keys = list(res['C54'][k]['per_event'])
        win0 = int(np.flatnonzero(d['in_window'])[0])
        for j, key in enumerate(keys):
            gap = (evi[j] - (evi[j - 1] if j else win0)) * st
            print('| %d | %s | %s | %d%s | %s |' % (j, d['ts_utc'][evi[j]], evk[j], gap, '' if j else ' (window open)',
                  ' | '.join('-' if res[c][k]['per_event'][key][0] is None else '%d' % res[c][k]['per_event'][key][0] for c in PEV)))
        print()
    print('| union | base id | table | events longer | events shorter | events equal | m17e union / base |')
    print('|---|---|---|---|---|---|---|')
    for u, b in PAIRS:
        for k in ('1min', '3min'):
            U, B = res[u][k]['per_event'], res[b][k]['per_event']
            lu = [(U[e][0] or 0) for e in U]; lb = [(B[e][0] or 0) for e in U]
            lo = sum(x > y for x, y in zip(lu, lb)); sh = sum(x < y for x, y in zip(lu, lb))
            print('| %s | %s | %s | %d | %d | %d | %.1f / %.1f |' % (u, b, k, lo, sh, 17 - lo - sh, res[u][k]['m17e'], res[b][k]['m17e']))
    print()
    print('| id | table | ' + ' | '.join(S.DAYS) + ' |')
    print('|---|---|' + '---|' * len(S.DAYS))
    for cid in ('C78', 'C79', 'U2', 'C54', 'C65', 'C47', 'C56', 'C12'):
        for k in ('1min', '3min'):
            pd = res[cid][k]['per_day']
            print('| %s | %s | %s |' % (cid, k, ' | '.join('%d/%d' % tuple(pd[x][:2]) for x in S.DAYS)))
    json.dump(res, open(os.path.join(HERE, 'score4.json'), 'w'), indent=0,
              default=lambda o: o.item() if hasattr(o, 'item') else str(o))


if __name__ == '__main__':
    main()
