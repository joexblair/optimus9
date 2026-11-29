"""chat round 4 (agent02): numbers for the three new candidates (the turn-rule fence part on each slot's own lines):
NEW1 = C54 + T5, NEW2 = C56 + T3, NEW3 = C12 + T3_15_30. dp test, base (per kind then at ws60r level), per-event
leads, the armed-only lead17 of NEW1 (without the one unarmed C41c call at 2026-09-28 18:48:00).
run: python3 -B final4.py > logs_final4.txt"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
sys.path.insert(0, HERE)
import score4 as Z  # noqa: E402
S, K = Z.S, Z.K
Z.U.update({'NEW1': ['C1', 'C16', 'C41c', 'T5'], 'NEW2': ['C56', 'T3'], 'NEW3': ['C12', 'T3_15_30'],
            'B_NEW1': ['B_X5', 'B_C41', 'B_T5'], 'B_NEW2': ['B_C56', 'B_T3'], 'B_NEW3': ['B_C12', 'B_T3_15_30'],
            'B_C56x': ['B_C56'], 'B_C12x': ['B_C12']})
for dp in ('5', '7.5', '12.5', '15', '20'):
    Z.U['NEW2dp' + dp] = ['C56', 'T3dp' + dp]
    Z.U['NEW3dp' + dp] = ['C12', 'T3_15_30dp' + dp]


def sc(c, drop=()):
    return {k: S.score(k, [p for p in Z.preds(c)[k] if tuple(p) not in drop]) for k in K}


if __name__ == '__main__':
    R = {c: sc(c) for c in ('NEW1', 'NEW2', 'NEW3', 'C54', 'C56', 'C12', 'C79')}
    print('## dp test for NEW2 and NEW3 (NEW1 and C79 in score4.py section 5)\n')
    print('| dp | NEW2 1min C/P | NEW2 3min C/P | NEW2 events | NEW2 gaps w/ wrong | NEW2 lead17 | NEW3 1min C/P | NEW3 3min C/P | NEW3 events | NEW3 gaps w/ wrong | NEW3 lead17 |')
    print('|---|---|---|---|---|---|---|---|---|---|---|')
    for dp in ('5', '7.5', '10', '12.5', '15', '20'):
        a = sc('NEW2' if dp == '10' else 'NEW2dp' + dp)
        b = sc('NEW3' if dp == '10' else 'NEW3dp' + dp)
        f = lambda r: '%d/%d | %d/%d | %d / %d | %d / %d | %s / %s' % (r['1min']['C'], r['1min']['P'], r['3min']['C'], r['3min']['P'], r['1min']['ev'], r['3min']['ev'], r['1min']['gap_wrong'], r['3min']['gap_wrong'], r['1min']['lead17'], r['3min']['lead17'])  # noqa: E731
        print('| %s | %s | %s |' % (dp, f(a), f(b)))
    print('\n## base, per kind then at ws60r level, weighted by the id\'s calls of each kind\n')
    print('| id | base rows | 1min | 3min |')
    print('|---|---|---|---|')
    for c, b, txt in (('NEW1', 'B_NEW1', 'every agent01 xback extremum of the five lines + agent09 ws3r / ws10r stretch extrema + every turn-rule extremum of the five lines'),
                      ('NEW2', 'B_NEW2', 'agent10 i95.trig (every ws3r cross-rule extremum) + every ws3r turn-rule extremum'),
                      ('NEW3', 'B_NEW3', 'agent03 IDEAS[99] base rows + every turn-rule extremum of ws3r ws15r ws30r'),
                      ('C56', 'B_C56x', 'agent10 i95.trig'), ('C12', 'B_C12x', 'agent03 IDEAS[99] base rows')):
        print('| %s | %s | %.4f | %.4f |' % (c, txt, Z.base_kind('1min', Z.preds(b)['1min'], Z.preds(c)['1min']),
                                            Z.base_kind('3min', Z.preds(b)['3min'], Z.preds(c)['3min'])))
    print('\n## earliest-correct lead per event, minutes (1min / 3min)\n')
    d = S.load('1min')
    cols = ['C54', 'NEW1', 'C79', 'C56', 'NEW2', 'C12', 'NEW3']
    print('| # | event | kind | ' + ' | '.join(cols) + ' |')
    print('|---|---|---|' + '---|' * len(cols))
    for j, e in enumerate(d['ev']):
        print('| %d | %s | %s | %s |' % (j, d['ts_utc'][e['i']], e['kind'], ' | '.join(
            '%s / %s' % (R[c]['1min']['lead_by_event'][j], R[c]['3min']['lead_by_event'][j]) for c in cols)))
    a = sc('NEW1', drop={('2026-09-28 18:48:00', 'over77')})
    print('\n## NEW1 without the unarmed C41c call at 2026-09-28 18:48:00 over77\n')
    print('| table | C/P | events | gaps w/ wrong | lead17 | lead on 2026-09-29 08:00:00 |')
    print('|---|---|---|---|---|---|')
    for k in K:
        print('| %s | %d/%d | %d | %d | %s | %s |' % (k, a[k]['C'], a[k]['P'], a[k]['ev'], a[k]['gap_wrong'], a[k]['lead17'], a[k]['lead_by_event'][2]))
    print('\n## stable lead median and days held (all right) for the new ids\n')
    print('| id | median lead 1min / 3min | stable 1min / 3min | days all right 1min / 3min |')
    print('|---|---|---|---|')
    for c in ('NEW1', 'NEW2', 'NEW3'):
        r = R[c]
        print('| %s | %g / %g | %g / %g | %d/%d / %d/%d |' % (c, r['1min']['lead'], r['3min']['lead'], r['1min']['stable'], r['3min']['stable'],
              r['1min']['days_all_right'], r['1min']['days_with_pred'], r['3min']['days_all_right'], r['3min']['days_with_pred']))
