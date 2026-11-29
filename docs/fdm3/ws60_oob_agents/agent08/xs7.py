"""agent08 chat round 4: re-run C78 and C79 (agent05 round 3) and the 5 ids of last round's shared vote from the FRESH
captures in capt4/ (cap4.py, authors' own builders), one scorer (xs.score), and check:
  (1) control rows: each fresh part against my round-3 capture capt3/ (same (row, kind) set expected);
  (2) the turn parts against agent05's own stored builds (scratch a05/r3preds/*.out);
  (3) C/P, events, median lead against the candidate list;
  (4) per event: earliest-correct lead and run lead, C78 vs C54 and C79 vs C65 (and C47);
  (5) base at level, per day, held; core test (author-flagged in-sample parts removed);
  (6) the turn-rule fence part added to the slot-4 / slot-5 ids (C56, C12) on their own lines.
python3 -B xs7.py  -> prints markdown, writes capt4/xs7.json
"""
import json
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import xs  # noqa: E402
from xs3 import base  # noqa: E402

A = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/'
ME = xs.ME
T = xs.T
A05 = '/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad/a05/r3preds/'


def fn(cid):
    return cid.replace(':', '_').replace(',', '-')


def P(cid, folder='capt4'):
    z = json.load(open(ME + '%s/%s.json' % (folder, fn(cid))))
    return {k: sorted(set((int(p[0]), p[1]) for p in z[k]['preds'])) for k in T}


def U(*ids, folder='capt4'):
    G = [P(c, folder) for c in ids]
    return {k: sorted(set(p for g in G for p in g[k])) for k in T}


def a05_out(name):
    s = open(A05 + name + '.out').read()
    z = json.loads(s.split('@@JSON@@', 1)[1])
    out = {}
    for k in T:
        d = xs.get(k)[0]
        assert int(z[k]['ts0']) == int(d['ts_ms'][0]) and int(z[k]['n']) == len(d['ts_ms'])
        out[k] = set((int(a), b) for a, b in z[k]['P'])
    return out


def diff(a, b):
    return {k: len(set(a[k]) ^ set(b[k])) for k in T}


def earliest(k, preds):
    """per event: lead (min) of the EARLIEST correct call in its gap (others' lead17 unit)."""
    d, E, K = xs.get(k)
    tm = d['ts_ms'] / 60000.0
    out = {}
    for t, s in sorted(set(preds)):
        if not d['in_window'][t]:
            continue
        j = int(np.searchsorted(E, t, side='right'))
        if j < len(E) and K[j] == s and j not in out:
            out[j] = round(tm[E[j]] - tm[t], 1)
    return out


TURN3 = 'A10i52'
TURN4 = 'T4'
IDS = {  # id -> members, list numbers ((C, P, ev, lead) 1min, 3min), base rows
    'C78': (('C1', 'C16', 'C41c', TURN3), ((431, 431, 17, 536), (327, 327, 17, 534)), None),
    'C79': (('A01NEW2', 'C41c', TURN4), ((382, 382, 17, 536), (286, 286, 17, 534)), ('B_A01x4', 'B_A09', 'BT:ws3r,ws10r,ws15r,ws30r')),
    'C54': (('C1', 'C16', 'C41c'), ((282, 282, 17, 536), (217, 217, 17, 534)), None),
    'C65': (('A01NEW2', 'C41c'), ((282, 282, 17, 536), (203, 203, 17, 534)), ('B_A01x4', 'B_A09')),
    'C47': (('C47',), ((380, 384, 17, 477), (266, 268, 17, 468)), (0.5322, 0.5465)),
    'C56': (('C48c4',), ((212, 216, 17, 477), (161, 165, 17, 462)), ('B_i95',)),
    'C12': (('C12',), ((203, 204, 17, 486), (153, 155, 17, 486)), (0.5355, 0.5371)),
}

if __name__ == '__main__':
    out = {}
    print('## 1. control rows: fresh capt4 part vs my round-3 capt3 (symmetric difference, 1min / 3min)')
    print('| part | n 1min / 3min | diff vs round 3 |')
    print('|---|---|---|')
    for m in ('C1', 'C16', 'C41c', 'A01NEW2', 'C47', 'C48c4', 'C12', 'B_A01x4', 'B_A09', 'B_i95'):
        a, b = P(m), P(m, 'capt3')
        dd = diff(a, b)
        print('| %s | %d / %d | %d / %d |' % (m, len(a['1min']), len(a['3min']), dd['1min'], dd['3min']))
    print()
    print("## 2. turn parts vs agent05's stored builds (scratch a05/r3preds; symmetric difference, 1min / 3min)")
    print('| mine | agent05 build | n 1min / 3min | diff |')
    print('|---|---|---|---|')
    for mine, theirs in ((TURN3, 'A10i52'), (TURN4, 'A10i52L:ws3r,ws10r,ws15r,ws30r'), ('C41c', 'C41c'),
                         ('A01NEW2', 'A01NEW2'), ('C1', 'C1'), ('C16', 'C16')):
        a = P(mine)
        try:
            b = a05_out(theirs)
        except Exception as e:  # noqa: BLE001
            print('| %s | %s | - | read failed: %s |' % (mine, theirs, e)); continue
        dd = diff(a, b)
        print('| %s | %s | %d / %d | %d / %d |' % (mine, theirs, len(a['1min']), len(a['3min']), dd['1min'], dd['3min']))
    print()
    print('## 3. one scorer, against the candidate list')
    print('| id | table | list C/P, ev, lead | C/P | events | median lead | gaps with a wrong | lead17 (earliest) | mean17 (run) | match | base at level | per day C/P | held |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    R = {}
    EL = {}
    for cid, (mem, auth, bs) in IDS.items():
        pr = U(*mem)
        R[cid] = {}; EL[cid] = {}
        for i, k in enumerate(T):
            r = xs.score(k, pr[k])
            el = earliest(k, pr[k]); EL[cid][k] = el
            r['lead17'] = sum(el.values()) / 17.0
            R[cid][k] = r
            ok = (r['C'], r['P'], r['ev_any'], r['lead_any']) == auth[i]
            if bs is None:  # agent04 / agent05 style: base rows = members' base rows; for C54/C78 use agent04's stored bases + turn base
                bb = set()
                for m in ('C1', 'C16', 'C41c'):
                    for q in json.load(open(A + 'agent04/chat1/preds/%s.json' % m))['b' + k]:
                        bb.add((q[0], q[1]))
                d = xs.get(k)[0]
                idx = {str(s): j for j, s in enumerate(d['ts_utc'])}
                brows = [(idx[t], s) for t, s in bb]
                if TURN3 in mem:
                    brows += P('BT:ws3r,ws5r,ws10r')[k]
                rate, per, bc, bn = base(k, brows, pr[k]); bt = '%.4f (%d/%d)' % (rate, bc, bn)
            elif isinstance(bs[0], str):
                rate, per, bc, bn = base(k, U(*bs)[k], pr[k]); bt = '%.4f (%d/%d)' % (rate, bc, bn)
            else:
                rate = bs[i]; bt = "%.4f (author's)" % rate
            held = sum(1 for x in xs.DAYS if r['per_day'][x][1] and r['per_day'][x][0] / r['per_day'][x][1] > rate)
            r['base'] = rate; r['held'] = held
            print('| %s | %s | %d/%d, %d, %s | %d/%d | %d/17 | %s | %d | %.1f | %.1f | %s | %s | %s | %d/7 |' % (
                cid, k, *auth[i], r['C'], r['P'], r['ev_any'], r['lead_any'], len(r['wrong_by_event']), r['lead17'],
                r['mean17'], 'yes' if ok else 'NO', bt, ' '.join('%d/%d' % tuple(r['per_day'][x]) for x in xs.DAYS), held))
    print()
    d1, E1, K1 = xs.get('1min')
    print('## 4. per event: earliest-correct lead | run lead (min), 1min / 3min; (w) = wrong calls in the gap')
    ids = ['C54', 'C78', 'C65', 'C79', 'C47']
    print('| # | event (1min row) | kind | ' + ' | '.join(ids) + ' |')
    print('|---|---|---|' + '---|' * len(ids))
    for j in range(len(E1)):
        cells = []
        for c in ids:
            s = []
            for k in T:
                r = R[c][k]
                v = r['lead_by_event'].get(j); e = EL[c][k].get(j)
                w = r['wrong_by_event'].get(j)
                s.append('%s\\|%s' % ('%g' % e if e is not None else '0', '%g' % v if v is not None else '0') + ('(%dw)' % w if w else ''))
            cells.append(' / '.join(s))
        print('| %d | %s | %s | %s |' % (j, d1['ts_utc'][E1[j]], K1[j], ' | '.join(cells)))
    print()
    print('## 4b. dominance: events where the union is longer / shorter than its base id (earliest; run), 1min ; 3min')
    print('| union | base id | longer earliest | shorter earliest | longer run | shorter run |')
    print('|---|---|---|---|---|---|')
    for u, b in (('C78', 'C54'), ('C79', 'C65'), ('C78', 'C47'), ('C79', 'C47')):
        cells = []
        for kind in ('e', 'r'):
            lo, sh = [], []
            for k in T:
                if kind == 'e':
                    a1, b1 = EL[u][k], EL[b][k]
                else:
                    a1, b1 = R[u][k]['lead_by_event'], R[b][k]['lead_by_event']
                lo.append(sum(1 for j in range(17) if a1.get(j, 0) > b1.get(j, 0)))
                sh.append(sum(1 for j in range(17) if a1.get(j, 0) < b1.get(j, 0)))
            cells += ['%d ; %d' % tuple(lo), '%d ; %d' % tuple(sh)]
        print('| %s | %s | %s |' % (u, b, ' | '.join(cells)))
    print()
    print('## 5. core (author-flagged in-sample parts removed), fresh parts')
    print('| id | core = | table | C/P | events | gaps with a wrong (event: wrong calls) | lead17 | mean17 |')
    print('|---|---|---|---|---|---|---|---|')
    CORE = [('C54', ('C3', 'C16', 'C41core')), ('C78', ('C3', 'C16', 'C41core', TURN3)),
            ('C65', ('A01NEW2B', 'C41core')), ('C79', ('A01NEW2B', 'C41core', TURN4))]
    for cid, mem in CORE:
        pr = {k: sorted(set(p for m in mem for p in (P(m, 'capt3') if m in ('C3', 'C41core', 'A01NEW2B') else P(m))[k])) for k in T}
        for k in T:
            r = xs.score(k, pr[k]); el = earliest(k, pr[k])
            print('| %s | %s | %s | %d/%d | %d/17 | %s | %.1f | %.1f |' % (cid, '+'.join(mem), k, r['C'], r['P'], r['ev_any'],
                                                                   r['wrong_by_event'] or '-', sum(el.values()) / 17, r['mean17']))
    json.dump({'R': R, 'EL': EL}, open(ME + 'capt4/xs7.json', 'w'), indent=0, default=float)
