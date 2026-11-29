"""Chat round 3: re-run the five ids I vote for, check the copies of NEW1, and test whether the vote set depends on the
ranking rule each agent uses.

Sources
  r3/preds_*.json   fresh captures from the authors' own code (r3_capture.py): C1, C52, C65, C12, C16, C41c, C56, C47
  r1/, r2/          my round-1 / round-2 captures (C1-C64, C41c ...), for the 'same rows as before' check and the pool
  other agents' dumps of the NEW1 copies (read only): agent04 chat2/preds/C61c.json (C68), agent02 chat2/preds/
  NEW1a.json (C66), agent10 xc/U61c.json (C76), agent07 r2/preds A01NEW2 + C41c (C72), agent08 capt A01NEW2 + C41c (C73)
Unions: a (row, kind) pair counts once. C54 = C1 + C16 + C41c. N61c = C52 + C41c (my round-2 NEW1 = C70).
Scorer: r1_score.score (a call lasts until the next 50-crossed ws60r-to-oob).
  lead17 = mean over the 17 events of the EARLIEST correct lead (a miss counts 0)
  m17    = mean over the 17 events of the STABLE lead (first row of the unbroken run of right calls that ends at the
           event; 0 when the last call before the event is wrong)
  wrong gaps = gaps (one per event) that hold a wrong call
Run: python3 -B r3_score.py > r3_score.txt
"""
import glob
import json
import sys

sys.dont_write_bytecode = True
ME = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06'
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
sys.path.insert(0, ME)
import r1_score as S  # noqa: E402

T = ('1min', '3min')


def jl(p):
    return json.load(open(p))


def window_set(k, L):
    t = S.table(k)
    return {(s, kk) for s, kk in L if s in t['row'] and t['d']['in_window'][t['row'][s]]}


def from_rows(k, rows, kinds):
    ts = S.table(k)['d']['ts_utc']
    return [(str(ts[int(r)]), kk) for r, kk in zip(rows, kinds)]


# ---------------- load
OLD = {}
for f in sorted(glob.glob(ME + '/r1/preds_*.json')) + sorted(glob.glob(ME + '/r2/preds_*.json')):
    OLD.update(jl(f))
NEWC = {}
for f in sorted(glob.glob(ME + '/r3/preds_*.json')):
    NEWC.update(jl(f))
for c in NEWC:
    for k in T:
        NEWC[c][k] = [tuple(x) for x in NEWC[c][k]]
U = lambda *m: {k: sorted({tuple(p) for x in m for p in x[k]}) for k in T}  # noqa: E731
NEWC['C54'] = U(NEWC['C1'], NEWC['C16'], NEWC['C41c'])
NEWC['N61c'] = U(NEWC['C52'], NEWC['C41c'])

AUTH = {  # (C, P) 1min, (C, P) 3min, events, median lead, as listed in the round-3 task
    'C54': ((282, 282), (217, 217), (17, 17), (536, 534)), 'C65': ((282, 282), (203, 203), (17, 17), (536, 534)),
    'C47': ((380, 384), (266, 268), (17, 17), (477, 468)), 'C56': ((212, 216), (161, 165), (17, 17), (477, 462)),
    'C12': ((203, 204), (153, 155), (17, 17), (486, 486)), 'C1': ((158, 158), (116, 116), (17, 17), (477, 462)),
    'C16': ((149, 149), (131, 131), (15, 15), (536, 534)), 'C52': ((266, 266), (191, 191), (17, 17), (477, 465)),
}


def sc(k, L):
    s = S.score(k, L)
    s['lead17'] = sum(s['_lead1'].values()) / 17.0
    s['wg'] = s['gaps'] - s['clean']
    return s


print('## 1. Fresh captures from the authors\' code (r3_capture.py), against my earlier captures and the authors\' numbers')
print()
print('| id | table | calls in window, fresh | same rows as my round-1 / round-2 capture | C/P | author C/P | events | '
      'median lead | author median lead | match |')
print('|---|---|---|---|---|---|---|---|---|---|')
OLDU = dict(OLD)
OLDU['C54'] = U(OLD['C1'], OLD['C16'], OLD['C41c'])
for c in ('C1', 'C16', 'C41c', 'C52', 'C54', 'C65', 'C47', 'C56', 'C12'):
    for ti, k in enumerate(T):
        s = sc(k, NEWC[c][k])
        prev = 'N61c' if c == 'C65' else c
        old = OLDU.get(prev) if prev != 'N61c' else U(OLD['C52'], OLD['C41c'])
        same = window_set(k, NEWC[c][k]) == window_set(k, [tuple(x) for x in old[k]])
        a = AUTH.get(c)
        if a:
            ok = (s['C'], s['P']) == a[ti] and s['ev'] == a[2][ti] and abs((s['lead1'] or 0) - a[3][ti]) < 0.01
            ac, al = '%d/%d' % a[ti], a[3][ti]
        else:
            ok, ac, al = None, '-', '-'
        print('| %s | %s | %d | %s | %d/%d | %s | %d | %s | %s | %s |' % (
            c, k, len(window_set(k, NEWC[c][k])), 'yes' if same else 'NO', s['C'], s['P'], ac, s['ev'], s['lead1'], al,
            {True: 'yes', False: 'NO', None: '-'}[ok]))
print()
print('(C65 is compared with my round-2 NEW1 = C52 + C41c, the same rule.)')

# ---------------- NEW1 copies
print()
print('## 2. The copies of NEW1 (C52 OR C41c): (row, kind) sets in the window')
print()
COP = {}
COP['C65 agent01 builder (fresh)'] = NEWC['C65']
COP['C70 agent06 = C52 + C41c (fresh)'] = NEWC['N61c']
r = jl(ROOT + '/agent04/chat2/preds/C61c.json')
COP['C68 agent04 chat2/preds/C61c.json'] = {k: [tuple(x[:2]) for x in r[k]] for k in T}
a, b = jl(ROOT + '/agent02/chat2/preds/C52.json'), jl(ROOT + '/agent02/chat2/preds/C41c.json')
COP['C66 agent02 chat2/preds C52 + C41c'] = {k: [tuple(x[:2]) for x in a[k]] + [tuple(x[:2]) for x in b[k]] for k in T}
r = jl(ROOT + '/agent02/chat2/preds/NEW1a.json')
COP['(agent02 chat2/preds/NEW1a.json, its armed-only row)'] = {k: [tuple(x[:2]) for x in r[k]] for k in T}
r = jl(ROOT + '/agent10/xc/U61c.json')
COP['C76 agent10 xc/U61c.json'] = {k: from_rows(k, r[k]['rows'], r[k]['kinds']) for k in T}
a, b = jl(ROOT + '/agent07/r2/preds/A01NEW2.json'), jl(ROOT + '/agent07/r2/preds/C41c.json')
COP['C72 agent07 r2/preds A01NEW2 + C41c'] = {k: [tuple(x[:2]) for x in a[k]] + [tuple(x[:2]) for x in b[k]] for k in T}
a, b = jl(ROOT + '/agent08/capt/A01NEW2.json'), jl(ROOT + '/agent08/capt/C41c.json')
COP['C73 agent08 capt A01NEW2 + C41c'] = {k: from_rows(k, [p[0] for p in a[k]['preds']] + [p[0] for p in b[k]['preds']],
                                                       [p[1] for p in a[k]['preds']] + [p[1] for p in b[k]['preds']])
                                          for k in T}
ref = {k: window_set(k, NEWC['C65'][k]) for k in T}
print('| source | 1min pairs | same as C65 | 3min pairs | same as C65 | 1min C/P | 3min C/P |')
print('|---|---|---|---|---|---|---|')
for name, v in COP.items():
    w = {k: window_set(k, v[k]) for k in T}
    s1, s3 = sc('1min', sorted(w['1min'])), sc('3min', sorted(w['3min']))
    diff = '; '.join('%s: %s' % (k, ', '.join('%s %s' % x for x in sorted(ref[k] ^ w[k]))) for k in T if ref[k] != w[k])
    if diff:
        print('<!-- %s differs from C65 at: %s -->' % (name, diff))
    print('| %s | %d | %s | %d | %s | %d/%d | %d/%d |' % (name, len(w['1min']), 'yes' if w['1min'] == ref['1min'] else 'NO',
                                                         len(w['3min']), 'yes' if w['3min'] == ref['3min'] else 'NO',
                                                         s1['C'], s1['P'], s3['C'], s3['P']))

# ---------------- the five, full numbers
print()
print('## 3. The five ids I vote for, fresh')
print()
print('| id | table | C/P | events | median lead | lead17 | m17 | wrong gaps | gaps clean / with calls | '
      'lead on 2026-09-28 03:00:00 | lead on 2026-09-29 08:00:00 |')
print('|---|---|---|---|---|---|---|---|---|---|---|')
FIVE = ('C54', 'C65', 'C47', 'C56', 'C12')
for c in FIVE:
    for k in T:
        s = sc(k, NEWC[c][k])
        print('| %s | %s | %d/%d | %d/17 | %s | %.1f | %.1f | %d | %d / %d | %s | %s |' % (
            c, k, s['C'], s['P'], s['ev'], s['lead1'], s['lead17'], s['m17'], s['wg'], s['clean'], s['gaps'],
            s['_lead1'].get(0, '-'), s['_lead1'].get(2, '-')))
print()
print('| id | table | ' + ' | '.join(S.DAYS) + ' |')
print('|---|---|' + '---|' * 7)
for c in FIVE:
    for k in T:
        s = sc(k, NEWC[c][k])
        print('| %s | %s | ' % (c, k) + ' | '.join('%d/%d' % tuple(s['per_day'][x]) for x in S.DAYS) + ' |')

# ---------------- ranking-rule test over the whole causal pool
LS = {}
A = 'ws3r ws10r ws15r ws30r ws60r'
SIX = 'ws3r ws5r ws10r ws15r ws30r ws60r'
B4 = 'ws3r ws15r ws30r ws60r'
for c in ('C1', 'C2', 'C3', 'C5', 'C52', 'C55', 'C64', 'N61c'):
    LS[c] = A
for c in ('C11', 'C16', 'C38', 'C46', 'C51', 'C53', 'C54', 'C63'):
    LS[c] = SIX
for c in ('C6', 'C7', 'C8', 'C10', 'C12'):
    LS[c] = B4
for c in ('C4', 'C9', 'C14', 'C36', 'C56', 'C59'):
    LS[c] = 'ws3r ws60r'
for c in ('C13', 'C18'):
    LS[c] = 'ws3r ws30r ws60r'
LS.update({'C15': 'ws5r ws15r ws30r ws60r', 'C17': 'ws3r ws5r ws30r ws60r', 'C19': 'ws3r ws5r ws60r',
           'C20': 'ws5r ws30r ws60r', 'C22': 'ws30r', 'C26': 'ws10r ws60r', 'C33': 'ws3r ws10r ws30r',
           'C42': 'ws3r ws10r ws30r', 'C34': 'ws15r ws30r', 'C37': 'ws10r ws30r ws60r', 'C39': 'ws5r ws60r',
           'C40': 'ws3r ws10r ws30r ws60r', 'C44': 'ws10r ws30r', 'C45': 'ws10r ws15r ws30r', 'C47': 'ws3r ws5r ws10r ws60r',
           'C49': 'ws3r ws5r ws10r ws30r ws60r', 'C50': 'ws5r ws60r', 'C29': 'ws10r ws15r ws30r ws60r'})
for c in ('C21', 'C23', 'C24', 'C25', 'C35', 'C43'):
    LS[c] = 'ws3r ws5r ws10r ws15r ws30r'
for c in ('C27', 'C28', 'C30'):
    LS[c] = 'ws10r ws30r ws60r'
for c in ('C31', 'C32', 'N62c'):
    LS[c] = 'ws3r ws10r ws15r ws30r'
POOL = dict(OLD)
POOL['C54'] = OLDU['C54']
POOL['C55'] = U(OLD['C1'], OLD['C41c'])
POOL['N61c'] = U(OLD['C52'], OLD['C41c'])
POOL['N62c'] = U(OLD['C32'], OLD['C41c'])
for c in POOL:
    for k in T:
        POOL[c][k] = [tuple(x) for x in POOL[c][k]]
ARM = {}
for k in T:
    t = S.table(k)
    ARM[k] = t['arm']


def armed_only(k, L):
    t = S.table(k)
    ao, au = ARM[k]
    out = []
    for s, kk in L:
        if s not in t['row']:
            continue
        r = t['row'][s]
        if (kk == 'over77' and ao[r]) or (kk == 'under23' and au[r]):
            out.append((s, kk))
    return out


STATS = {}
for c in LS:
    if c not in POOL:
        continue
    STATS[c] = {k: sc(k, POOL[c][k]) for k in T}
    STATS[c + '/armed'] = {k: sc(k, armed_only(k, POOL[c][k])) for k in T}


def low(c, f):
    return min(STATS[c][k][f] for k in T)


def key_O1(c):  # events (lower) -> wrong gaps (1min + 3min) -> m17 (lower)
    return (-low(c, 'ev'), sum(STATS[c][k]['wg'] for k in T), -low(c, 'm17'))


def key_O2(c):  # events -> wrong gaps -> lead17 (lower)
    return (-low(c, 'ev'), sum(STATS[c][k]['wg'] for k in T), -low(c, 'lead17'))


def key_O3(c):  # events -> m17 (agent05: no wrong-gap step)
    return (-low(c, 'ev'), -low(c, 'm17'))


def key_O6(c):  # events -> wrong gaps -> median earliest lead (lower), the brief's reported lead; ties -> m17 (lower)
    return (-low(c, 'ev'), sum(STATS[c][k]['wg'] for k in T), -low(c, 'lead1'), -low(c, 'm17'))


def top(keyf, ids, n=7):
    best = {}
    for c in ids:
        ls = LS[c.split('/')[0]]
        if ls not in best or keyf(c) < keyf(best[ls]):
            best[ls] = c
    return sorted(best.values(), key=keyf)[:n]


ids = [c for c in LS if c in POOL]
ida = [c + '/armed' for c in ids]
RULES = [('O1 events -> wrong gaps -> m17', key_O1, ids), ('O2 events -> wrong gaps -> lead17', key_O2, ids),
         ('O3 events -> m17 (no wrong-gap step)', key_O3, ids), ('O4 events -> wrong gaps -> median lead -> m17', key_O6, ids),
         ('O5 = O1 on armed calls only', key_O1, ida)]
print()
print('## 4. Does the vote set depend on the ranking rule? (whole causal pool, best id per line combo; "lower" = the '
      'lower of the two tables)')
print()
print('| rule | 1 | 2 | 3 | 4 | 5 | 6 | 7 |')
print('|---|---|---|---|---|---|---|---|')
for name, kf, pool in RULES:
    print('| %s | %s |' % (name, ' | '.join(c.replace('/armed', '') for c in top(kf, pool))))
print()
print('Ties at a slot boundary, O1 key = (events lower, wrong gaps, m17 lower):')
print()
print('| id | lines | events lower | wrong gaps | m17 1min / 3min | lead17 1min / 3min | median lead 1min / 3min | C/P 1min | C/P 3min |')
print('|---|---|---|---|---|---|---|---|---|')
for c in ('C12', 'C13', 'C6', 'C7', 'C10', 'C14', 'C56', 'C53', 'C51', 'C55', 'C52', 'N61c', 'C54'):
    s1, s3 = STATS[c]['1min'], STATS[c]['3min']
    print('| %s | %s | %d | %d | %.1f / %.1f | %.1f / %.1f | %s / %s | %d/%d | %d/%d |' % (
        c, LS[c], low(c, 'ev'), s1['wg'] + s3['wg'], s1['m17'], s3['m17'], s1['lead17'], s3['lead17'], s1['lead1'],
        s3['lead1'], s1['C'], s1['P'], s3['C'], s3['P']))
print()
print('Per event, earliest-correct lead / stable lead, C12 against C13 (only the events where they differ):')
print()
print('| event | table | C12 earliest / stable | C13 earliest / stable |')
print('|---|---|---|---|')
for k in T:
    t = S.table(k)
    a, b = STATS['C12'][k], STATS['C13'][k]
    for j in range(17):
        x = (a['_lead1'].get(j), a['_stab'].get(j))
        y = (b['_lead1'].get(j), b['_stab'].get(j))
        if x != y:
            print('| %s | %s | %s / %s | %s / %s |' % (t['d']['ts_utc'][t['ei'][j]], k, x[0], x[1], y[0], y[1]))
