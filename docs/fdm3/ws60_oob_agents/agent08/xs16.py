"""agent08 chat round 5: re-run every id I vote for, and the ids in the three split slots, from the FRESH capture in
capt5/ (cap5.py = cap4.py, authors' own builders, open() guard on), one scorer (xs.score).
  (A) control rows: each fresh capt5 part against my round-4 capt4 part (same (row, kind) set expected);
  (B) my unions against the authors' own stored rows (agent05 r4_new.json, agent10 xc/*.json, agent02 chat4/preds,
      agent01 r4/preds), (ts_utc, kind) pairs inside the window;
  (C) C/P, events, median lead against the candidate list; lead17, gaps with a wrong, base at level, per day, held;
  (D) per event, the three split slots: C78 / C80, C56 / C81, C12 / C89 / C82;
  (E) event bootstrap (20,000 draws, seed 8) on lead17, both tables.
yes_if for (C), set before the run: an id is reproduced when C, P, events and median lead equal the list, both tables.
python3 -B xs16.py  -> prints markdown (saved to capt5/xs16_table.md by the caller)
"""
import json
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import xs  # noqa: E402
from xs3 import base  # noqa: E402
from xs5 import a10_file  # noqa: E402
from xs7 import P, U, earliest, T  # noqa: E402

A = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/'
T5 = 'TL:ws3r,ws5r,ws10r,ws15r,ws30r'
T3 = 'TL:ws3r'
T3a = 'TL:ws3r,ws15r,ws30r'
PARTS = ['C1', 'C16', 'C41c', 'A10i52', 'A01NEW2', 'T4', T5, 'C48c4', T3, 'C12', T3a, 'C47', 'B_A01x4', 'B_A09',
         'B_i95', 'B_C12', 'BT:ws3r,ws5r,ws10r,ws15r,ws30r', 'BT:ws3r', 'BT:ws3r,ws15r,ws30r',
         'BT:ws3r,ws10r,ws15r,ws30r', 'BT:ws3r,ws5r,ws10r']


def F(*m):
    return U(*m, folder='capt5')


def a04base(k):
    bb = set()
    for m in ('C1', 'C16', 'C41c'):
        for q in json.load(open(A + 'agent04/chat1/preds/%s.json' % m))['b' + k]:
            bb.add((q[0], q[1]))
    d = xs.get(k)[0]
    idx = {str(s): j for j, s in enumerate(d['ts_utc'])}
    return [(idx[t], s) for t, s in bb]


def FB(*m):
    return lambda k: F(*m)[k]


# id -> members, the candidate list's numbers ((C, P, ev, median lead) 1min, 3min), base rows
IDS = {
    'C78': (('C1', 'C16', 'C41c', 'A10i52'), ((431, 431, 17, 536), (327, 327, 17, 534)),
            lambda k: a04base(k) + F('BT:ws3r,ws5r,ws10r')[k]),
    'C80': (('C1', 'C16', 'C41c', T5), ((464, 464, 17, 536), (345, 345, 17, 534)),
            lambda k: a04base(k) + F('BT:ws3r,ws5r,ws10r,ws15r,ws30r')[k]),
    'C79': (('A01NEW2', 'C41c', 'T4'), ((382, 382, 17, 536), (286, 286, 17, 534)),
            FB('B_A01x4', 'B_A09', 'BT:ws3r,ws10r,ws15r,ws30r')),
    'C47': (('C47',), ((380, 384, 17, 477), (266, 268, 17, 468)), None),
    'C56': (('C48c4',), ((212, 216, 17, 477), (161, 165, 17, 462)), FB('B_i95')),
    'C81': (('C48c4', T3), ((279, 283, 17, 477), (221, 225, 17, 468)), FB('B_i95', 'BT:ws3r')),
    'C12': (('C12',), ((203, 204, 17, 486), (153, 155, 17, 486)), FB('B_C12')),
    'C89': (('C12', T3), ((270, 271, 17, 486), (213, 215, 17, 486)), FB('B_C12', 'BT:ws3r')),
    'C82': (('C12', T3a), ((327, 328, 17, 486), (251, 253, 17, 486)), FB('B_C12', 'BT:ws3r,ws15r,ws30r')),
}
A47 = (0.5322, 0.5465)  # agent10's own base for C47 (its base rows are not in my capture)


def window_pairs(u):
    out = {}
    for k in T:
        d = xs.get(k)[0]
        out[k] = set((str(d['ts_utc'][t]), s) for t, s in u[k] if d['in_window'][t])
    return out


def ts_file(path, key=None):
    z = json.load(open(path))
    if key:
        z = z[key]
    out = {}
    for k in T:
        d = xs.get(k)[0]
        first = str(d['ts_utc'][d['in_window'].argmax()])
        out[k] = set((str(q[0]), q[1]) for q in z[k] if str(q[0]) >= first)
    return out


def a10(name):
    b = a10_file(A + 'agent10/xc/%s.json' % name)
    out = {}
    for k in T:
        d = xs.get(k)[0]
        out[k] = set((str(d['ts_utc'][t]), s) for t, s in b[k] if d['in_window'][t])
    return out


def a02(*names):
    G = [ts_file(A + 'agent02/chat4/preds/%s.json' % n) for n in names]
    return {k: set().union(*[g[k] for g in G]) for k in T}


def a01(*names):
    G = [ts_file(A + 'agent01/r4/preds/%s.json' % n) for n in names]
    return {k: set().union(*[g[k] for g in G]) for k in T}


# ---------------------------------------------------------------- (A) control rows
print('## (A) control rows: fresh capt5 part vs round-4 capt4 part, (row, kind) pairs')
print('| part | pairs 1min (capt5 / capt4) | pairs 3min | in one and not the other 1min / 3min |')
print('|---|---|---|---|')
for c in PARTS:
    a, b = P(c, 'capt5'), P(c, 'capt4')
    print('| %s | %d / %d | %d / %d | %d / %d |' % (c, len(a['1min']), len(b['1min']), len(a['3min']), len(b['3min']),
                                                  len(set(a['1min']) ^ set(b['1min'])), len(set(a['3min']) ^ set(b['3min']))))
print()

# ---------------------------------------------------------------- (B) authors' stored rows
CK = [
    ('C78', lambda: ts_file(A + 'agent05/r4_new.json', 'C78'), 'agent05/r4_new.json C78'),
    ('C78', lambda: a10('C78'), 'agent10/xc/C78.json'),
    ('C79', lambda: ts_file(A + 'agent05/r4_new.json', 'C79'), 'agent05/r4_new.json C79'),
    ('C79', lambda: a10('C79'), 'agent10/xc/C79.json'),
    ('C47', lambda: a10('C47'), 'agent10/xc/C47.json'),
    ('C80', lambda: a10('U2'), 'agent10/xc/U2.json'),
    ('C80', lambda: a02('C1', 'C16', 'C41c', 'T5'), 'agent02 chat4/preds C1+C16+C41c+T5 (= C83)'),
    ('C81', lambda: ts_file(A + 'agent05/r4_new.json', 'NEW1'), 'agent05/r4_new.json NEW1 (= C88)'),
    ('C81', lambda: a10('C56T'), 'agent10/xc/C56T.json (= C96)'),
    ('C81', lambda: a01('C56', 'MYTL:ws3r'), 'agent01 r4/preds C56+MYTL:ws3r (= C81)'),
    ('C81', lambda: a02('C56', 'T3'), 'agent02 chat4/preds C56+T3 (= C84)'),
    ('C82', lambda: a01('C12', 'MYTL:ws3r,ws15r,ws30r'), 'agent01 r4/preds C12+MYTL:ws3r,ws15r,ws30r (= C82)'),
    ('C82', lambda: a02('C12', 'T3_15_30'), 'agent02 chat4/preds C12+T3_15_30 (= C85)'),
    ('C82', lambda: a10('C12T'), 'agent10/xc/C12T.json'),
    ('C89', lambda: ts_file(A + 'agent05/r4_new.json', 'NEW2'), 'agent05/r4_new.json NEW2 (= C89)'),
    ('C89', lambda: a10('C12T3'), 'agent10/xc/C12T3.json (= C97)'),
]
print("## (B) my fresh unions vs the authors' stored rows, (ts_utc, kind) pairs in the window")
print('| id | their file | pairs 1min (mine / theirs) | pairs 3min (mine / theirs) | in one and not the other 1min / 3min |')
print('|---|---|---|---|---|')
for cid, get, label in CK:
    a = window_pairs(F(*IDS[cid][0]))
    try:
        b = get()
    except Exception as e:  # noqa: BLE001
        print('| %s | %s | read failed: %s | | |' % (cid, label, e)); continue
    print('| %s | %s | %d / %d | %d / %d | %d / %d |' % (cid, label, len(a['1min']), len(b['1min']), len(a['3min']),
                                                       len(b['3min']), len(a['1min'] ^ b['1min']), len(a['3min'] ^ b['3min'])))
print()

# ---------------------------------------------------------------- (C) numbers
R, EL = {}, {}
print('## (C) numbers (lead17 = mean earliest-correct lead over 17 events, a miss = 0; held = days with precision > base)')
print('| id | table | C/P | events | median lead | = list | gaps with a wrong | lead17 | base at level (correct/n) | per day C/P 09-28 .. 10-04 | held |')
print('|---|---|---|---|---|---|---|---|---|---|---|')
for cid, (mem, lst, bf) in IDS.items():
    pr = F(*mem); R[cid] = {}; EL[cid] = {}
    for i, k in enumerate(T):
        r = xs.score(k, pr[k]); el = earliest(k, pr[k])
        R[cid][k] = r; EL[cid][k] = el
        same = (r['C'], r['P'], r['ev_any'], r['lead_any']) == tuple(lst[i])
        if bf:
            rate, per, bc, bn = base(k, bf(k), pr[k]); bt = '%.4f (%d/%d)' % (rate, bc, bn)
        else:
            rate = A47[i]; bt = "%.4f (author's)" % rate
        held = sum(1 for x in xs.DAYS if r['per_day'][x][1] and r['per_day'][x][0] / r['per_day'][x][1] > rate)
        print('| %s | %s | %d/%d | %d/17 | %g | %s | %d | %.1f | %s | %s | %d/7 |' % (
            cid, k, r['C'], r['P'], r['ev_any'], r['lead_any'], 'yes' if same else 'NO', len(r['wrong_by_event']),
            sum(el.values()) / 17, bt, ' '.join('%d/%d' % tuple(r['per_day'][x]) for x in xs.DAYS), held))
print()

# ---------------------------------------------------------------- (D) per event, split slots
d1, E1, K1 = xs.get('1min')
ids = ['C78', 'C80', 'C56', 'C81', 'C12', 'C89', 'C82']
print('## (D) per event: earliest-correct lead (min), 1min / 3min; (Nw) = wrong calls in the gap')
print('| # | event (1min row) | kind | ' + ' | '.join(ids) + ' |')
print('|---|---|---|' + '---|' * len(ids))
for j in range(len(E1)):
    cells = []
    for c in ids:
        s = []
        for k in T:
            e = EL[c][k].get(j); w = R[c][k]['wrong_by_event'].get(j)
            s.append(('%g' % e if e is not None else '0') + ('(%dw)' % w if w else ''))
        cells.append(' / '.join(s))
    print('| %d | %s | %s | %s |' % (j, d1['ts_utc'][E1[j]], K1[j], ' | '.join(cells)))
print()


def vec(c, k):
    return np.array([EL[c][k].get(j, 0.0) for j in range(17)])


PAIRS = [('C80', 'C78'), ('C81', 'C56'), ('C82', 'C12'), ('C89', 'C12'), ('C82', 'C89'), ('C81', 'C82'),
         ('C79', 'C47'), ('C47', 'C81')]
rng = np.random.default_rng(8)
idx = rng.integers(0, 17, size=(20000, 17))
print('## (E) A vs B: events A > B / = / <, and event bootstrap (20,000 draws of the 17 events, seed 8) on lead17')
print('| A vs B | events 1min | events 3min | lead17 A - B 1min / 3min | draws A > B 1min / 3min | draws A >= B 1min / 3min | gaps with a wrong A ; B (1min + 3min) |')
print('|---|---|---|---|---|---|---|')
for a, b in PAIRS:
    cells, gt, ge, dl = [], [], [], []
    for k in T:
        x, y = vec(a, k), vec(b, k)
        cells.append('%d / %d / %d' % ((x > y).sum(), (x == y).sum(), (x < y).sum()))
        dx = (x - y)[idx].mean(axis=1)
        gt.append((dx > 0).mean()); ge.append((dx >= 0).mean()); dl.append((x - y).mean())
    wa = sum(len(R[a][k]['wrong_by_event']) for k in T); wb = sum(len(R[b][k]['wrong_by_event']) for k in T)
    print('| %s vs %s | %s | %s | %.1f / %.1f | %.3f / %.3f | %.3f / %.3f | %d ; %d |' % (
        a, b, cells[0], cells[1], dl[0], dl[1], gt[0], gt[1], ge[0], ge[1], wa, wb))
