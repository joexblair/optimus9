"""chat round 4 (agent02), test U: add the turn-rule fence part (agent10 h10y.ex_rows(lines, rule='turn', dp 10) filtered
by h10x.beyond: a trough known while ws60r < 23 calls over77, a peak known while ws60r > 77 calls under23) to EVERY
causal candidate whose line set holds ws60r, on that candidate's own lines other than ws60r (so the line set does not
change). Then rank one id per line set by the shared rule: events on the lower table (desc), gaps with a wrong call
1min + 3min (asc), lead17 on the lower table (desc).
yes_if (set before the run): the uniform form is offered when, for EVERY slot of the round-3 top 5, X + T has the
same gaps-with-a-wrong count as X, 17 / 17 events, and no event with a shorter earliest-correct lead than X, on both tables.
run: python3 -B uniform4.py > logs_uniform4.txt"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
sys.path.insert(0, HERE)
import score4 as Z  # noqa: E402
S = Z.S

LINES = {  # line set of each causal id (from the candidate list), and the turn part on its lines other than ws60r
    'C1': ('ws3r ws10r ws15r ws30r ws60r', 'T4'), 'C11': ('ws3r ws5r ws10r ws15r ws30r ws60r', 'T5'),
    'C12': ('ws3r ws15r ws30r ws60r', 'T3_15_30'), 'C13': ('ws3r ws30r ws60r', 'T3_30'), 'C14': ('ws3r ws60r', 'T3'),
    'C16': ('ws3r ws5r ws10r ws15r ws30r ws60r', 'T5'), 'C46': ('ws3r ws5r ws10r ws15r ws30r ws60r', 'T5'),
    'C47': ('ws3r ws5r ws10r ws60r', 'T52'), 'C49': ('ws3r ws5r ws10r ws30r ws60r', 'T35_10_30'),
    'C51': ('ws3r ws5r ws10r ws15r ws30r ws60r', 'T5'), 'C52': ('ws3r ws10r ws15r ws30r ws60r', 'T4'),
    'C53': ('ws3r ws5r ws10r ws15r ws30r ws60r', 'T5'), 'C54': ('ws3r ws5r ws10r ws15r ws30r ws60r', 'T5'),
    'C55': ('ws3r ws10r ws15r ws30r ws60r', 'T4'), 'C56': ('ws3r ws60r', 'T3'),
    'C65': ('ws3r ws10r ws15r ws30r ws60r', 'T4'),
}
Z.U['C55'] = ['C1', 'C41c']
for c, (_, t) in LINES.items():
    Z.U[c + '+' + t] = (Z.U.get(c, [c])) + [t]


def sc(c):
    return {k: S.score(k, Z.preds(c)[k]) for k in Z.K}


def key(r):
    lo = min(r['1min']['lead17'], r['3min']['lead17'])
    return (-min(r['1min']['ev'], r['3min']['ev']), r['1min']['gap_wrong'] + r['3min']['gap_wrong'], -lo)


if __name__ == '__main__':
    R = {}
    for c, (ls, t) in LINES.items():
        R[c] = sc(c)
        R[c + '+' + t] = sc(c + '+' + t)
    print('## X against X + T (T = the turn-rule fence part on X\'s own lines other than ws60r)\n')
    print('| X | lines | T | X 1min C/P | X 3min C/P | X+T 1min C/P | X+T 3min C/P | events X / X+T (lower) | gaps w/ wrong X / X+T | lead17 X 1min / 3min | lead17 X+T 1min / 3min | X+T longer / shorter, 1min ; 3min |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for c, (ls, t) in LINES.items():
        a, b = R[c], R[c + '+' + t]
        lo = [sum(1 for j in a[k]['lead_by_event'] if (b[k]['lead_by_event'][j] or 0) > (a[k]['lead_by_event'][j] or 0)) for k in Z.K]
        sh = [sum(1 for j in a[k]['lead_by_event'] if (b[k]['lead_by_event'][j] or 0) < (a[k]['lead_by_event'][j] or 0)) for k in Z.K]
        print('| %s | %s | %s | %d/%d | %d/%d | %d/%d | %d/%d | %d / %d | %d / %d | %s / %s | %s / %s | %d / %d ; %d / %d |' % (
            c, ls, t, a['1min']['C'], a['1min']['P'], a['3min']['C'], a['3min']['P'], b['1min']['C'], b['1min']['P'],
            b['3min']['C'], b['3min']['P'], min(a['1min']['ev'], a['3min']['ev']), min(b['1min']['ev'], b['3min']['ev']),
            a['1min']['gap_wrong'] + a['3min']['gap_wrong'], b['1min']['gap_wrong'] + b['3min']['gap_wrong'],
            a['1min']['lead17'], a['3min']['lead17'], b['1min']['lead17'], b['3min']['lead17'], lo[0], sh[0], lo[1], sh[1]))
    for title, pool in (('without T (the round-3 pool)', [c for c in LINES]),
                        ('with T added to every id', [c + '+' + LINES[c][1] for c in LINES]),
                        ('both', list(R))):
        best = {}
        for c in pool:
            ls = LINES[c.split('+')[0]][0]
            if ls not in best or key(R[c]) < key(R[best[ls]]):
                best[ls] = c
        order = sorted(best.values(), key=lambda c: key(R[c]))
        print('\n## ranking, one id per line set: %s\n' % title)
        print('| rank | id | lines | events (lower) | gaps w/ wrong 1min + 3min | lead17 1min / 3min |')
        print('|---|---|---|---|---|---|')
        for n, c in enumerate(order[:8], 1):
            r = R[c]
            print('| %d | %s | %s | %d | %d | %s / %s |' % (n, c, LINES[c.split('+')[0]][0], min(r['1min']['ev'], r['3min']['ev']),
                                                       r['1min']['gap_wrong'] + r['3min']['gap_wrong'], r['1min']['lead17'], r['3min']['lead17']))
