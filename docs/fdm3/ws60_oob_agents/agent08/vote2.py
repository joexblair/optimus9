"""agent08 chat round 2: the round-1 ranking rule (vote.py), on the pool C1-C64 + causal variants, one per line combo.
Rule (unchanged from round 1, set before reading its output):
  rank = rank(lower-table ev_clean, high first) + rank(lower-table mean17, high first); tie -> higher mean17, then
  higher lower-table precision. Then one entry per line set (the best-ranked one), and the top 5 sets.
Excluded (not causal: a median over every seam row in the window / table, so rows after T): C41, C48, C57, C58, C60,
C61, C62. Their causal versions are in the pool: C41c, C56 = C59, C54 (= C57 causal), C58c, C60c, C61c.
python3 -B vote2.py
"""
import json

import numpy as np

import xs


def rank(v):
    v = np.asarray(v, float)
    order = (-v).argsort(kind='stable')
    r = np.empty(len(v))
    i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[order[j + 1]] == v[order[i]]:
            j += 1
        r[order[i:j + 1]] = (i + j) / 2 + 1
        i = j + 1
    return r

ME = xs.ME
o = json.load(open(ME + 'capt/xs_all.json'))
o.update(json.load(open(ME + 'capt/xs2.json')))
S6 = 'ws3r ws5r ws10r ws15r ws30r ws60r'
S1 = 'ws3r ws10r ws15r ws30r ws60r'
S4 = 'ws3r ws15r ws30r ws60r'
LINES = {
    'C1': S1, 'C2': S1, 'C3': S1, 'C4': 'ws3r ws60r', 'C5': S1, 'C6': S4, 'C7': S4, 'C8': S4, 'C9': 'ws3r ws60r',
    'C10': S4, 'C11': S6, 'C12': S4, 'C13': 'ws3r ws30r ws60r', 'C14': 'ws3r ws60r', 'C15': 'ws5r ws15r ws30r ws60r',
    'C16': S6, 'C17': 'ws3r ws5r ws30r ws60r', 'C18': 'ws3r ws30r ws60r', 'C19': 'ws3r ws5r ws60r',
    'C20': 'ws5r ws30r ws60r', 'C21': 'ws3r ws5r ws10r ws15r ws30r', 'C22': 'ws30r', 'C23': 'ws3r ws5r ws10r ws15r ws30r',
    'C24': 'ws3r ws5r ws10r ws15r ws30r', 'C25': 'ws3r ws5r ws10r ws15r ws30r', 'C26': 'ws10r ws60r',
    'C27': 'ws10r ws30r ws60r', 'C28': 'ws10r ws30r ws60r', 'C29': 'ws10r ws15r ws30r ws60r', 'C30': 'ws10r ws30r ws60r',
    'C31': 'ws3r ws10r ws15r ws30r', 'C32': 'ws3r ws10r ws15r ws30r', 'C33': 'ws3r ws10r ws15r ws30r',
    'C34': 'ws15r ws30r', 'C35': 'ws3r ws5r ws10r ws15r ws30r', 'C36': 'ws3r ws60r', 'C37': 'ws10r ws30r ws60r',
    'C38': S6, 'C39': 'ws5r ws60r', 'C40': 'ws3r ws10r ws30r ws60r', 'C41': 'ws3r ws10r ws15r ws30r',
    'C41c': 'ws3r ws10r ws15r ws30r', 'C42': 'ws3r ws10r ws30r', 'C43': 'ws3r ws5r ws10r ws15r ws30r',
    'C44': 'ws10r ws30r', 'C45': 'ws10r ws15r ws30r', 'C46': S6, 'C47': 'ws3r ws5r ws10r ws60r', 'C48': 'ws3r ws60r',
    'C49': 'ws3r ws5r ws10r ws30r ws60r', 'C50': 'ws5r ws60r',
    'C51': S6, 'C52': S1, 'C53': S6, 'C54': S6, 'C55': S1, 'C56': 'ws3r ws60r', 'C57': S6,
    'C58': 'ws3r ws10r ws15r ws30r', 'C59': 'ws3r ws60r', 'C60': S6, 'C61': S1, 'C62': 'ws3r ws10r ws15r ws30r',
    'C63': S6, 'C64': S1, 'C58c': 'ws3r ws10r ws15r ws30r', 'C60c': S6, 'C61c': S1,
}
OUT = {'C41', 'C48', 'C57', 'C58', 'C60', 'C61', 'C62'}
ids = [c for c in LINES if c in o and c not in OUT]
rel = [min(o[c][k]['ev_clean'] for k in xs.T) for c in ids]
dis = [min(o[c][k]['mean17'] for k in xs.T) for c in ids]
prc = [min(o[c][k]['C'] / o[c][k]['P'] for k in xs.T) for c in ids]
rs = rank(rel) + rank(dis)
order = sorted(range(len(ids)), key=lambda i: (rs[i], -dis[i], -prc[i]))
print('| rank | id | lines | rank sum | clean 1min / 3min | mean17 1min / 3min | C/P 1min | C/P 3min | best of its set |')
print('|---|---|---|---|---|---|---|---|---|')
seen = {}
for n, i in enumerate(order, 1):
    c = ids[i]
    a, b = o[c]['1min'], o[c]['3min']
    first = LINES[c] not in seen
    if first:
        seen[LINES[c]] = c
    if n <= 30:
        print('| %d | %s | %s | %.1f | %d / %d | %.1f / %.1f | %d/%d | %d/%d | %s |' % (
            n, c, LINES[c], rs[i], a['ev_clean'], b['ev_clean'], a['mean17'], b['mean17'], a['C'], a['P'], b['C'], b['P'],
            'yes, set #%d' % len(seen) if first else '(%s)' % seen[LINES[c]]))
print()
print('top 5 sets:', list(seen.values())[:5])


# ---------------------------------------------------------------------------------------------- round 2, test R2-B
# The same rule, also on each candidate's CORE: the parts its author flagged as picked from this week's fail rows or
# trace (C1's seam jump; C41's two seam-step blocks; agent03's 5-10 min seam filter) removed. A candidate with no
# flagged part is its own core. Final = rank on the full form + rank on the core (lower is better).
if __name__ == '__main__':
    from xs2 import U
    CORE = {'C1': ('C3',), 'C51': ('A01NEW_B',), 'C63': ('A01NEW_B',), 'C52': ('A01NEW2B',), 'C64': ('A01NEW2B',),
            'C53': ('C11',), 'C54': ('C3', 'C16', 'C41core'), 'C55': ('C3', 'C41core'), 'C61c': ('A01NEW2B', 'C41core'),
            'C60c': ('A01NEW_B', 'C41core'), 'C41c': ('C41core',), 'C58c': ('C32', 'C41core')}
    skip = {'C5'}          # flagged (seam jump), core not built; rank 30 on the full form
    ids2 = [c for c in ids if c not in skip]
    oc = {}
    for c in ids2:
        if c in CORE:
            pr = U(*CORE[c])
            oc[c] = {k: xs.score(k, pr[k]) for k in xs.T}
        else:
            oc[c] = o[c]
    f_rel = [min(o[c][k]['ev_clean'] for k in xs.T) for c in ids2]
    f_dis = [min(o[c][k]['mean17'] for k in xs.T) for c in ids2]
    c_rel = [min(oc[c][k]['ev_clean'] for k in xs.T) for c in ids2]
    c_dis = [min(oc[c][k]['mean17'] for k in xs.T) for c in ids2]
    fr = rank(f_rel) + rank(f_dis)
    cr = rank(c_rel) + rank(c_dis)
    tot = fr + cr
    order = sorted(range(len(ids2)), key=lambda i: (tot[i], -f_dis[i]))
    print()
    print('## R2-B: full form + core (flagged in-sample parts removed)')
    print('| rank | id | lines | full: clean (lower) / mean17 (lower) | core: clean (lower) / mean17 (lower) | full rank sum | core rank sum | total | best of its set |')
    print('|---|---|---|---|---|---|---|---|---|')
    seen = {}
    for n, i in enumerate(order, 1):
        c = ids2[i]
        first = LINES[c] not in seen
        if first:
            seen[LINES[c]] = c
        if n <= 25:
            print('| %d | %s | %s | %d / %.1f | %d / %.1f | %.1f | %.1f | %.1f | %s |' % (
                n, c, LINES[c], f_rel[i], f_dis[i], c_rel[i], c_dis[i], fr[i], cr[i], tot[i],
                'yes, set #%d' % len(seen) if first else '(%s)' % seen[LINES[c]]))
    print()
    print('R2-B top 5 sets:', list(seen.values())[:5])
