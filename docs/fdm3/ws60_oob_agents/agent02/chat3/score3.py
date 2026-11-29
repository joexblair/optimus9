"""chat round 3 (agent02): re-score the 5 voted candidates from FRESH extractions (chat3/preds, from extract3.py, the
authors' own builders) on the round-1 scorer (chat1/score_all.score: a call lasts until the next 50-crossed
ws60r-to-oob; lead = earliest correct call per event; lead17 = mean over 17 events, a miss = 0; gaps w/ wrong =
episodes holding >= 1 wrong call). Also:
  - same-set check: fresh (row, kind) sets vs my round-2 sets (chat2/preds) and vs agent01's / agent10's own dumps of
    the C52 + C41c union (agent01/r2/preds C41c + agent10/xc/U61c.json);
  - per-day correct / predictions, per-event earliest-correct lead;
  - the base for C65 at ws60r level (D.base_at_level), base rows = every agent01 xback extremum of ws3r ws10r ws15r
    ws30r OR every agent09 ws3r / ws10r stretch extremum, correct = the next event is the extremum's kind.
run: python3 -B score3.py"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
sys.path.insert(0, os.path.join(HERE, '..', 'chat1'))
sys.path.insert(0, ROOT)
import score_all as S  # noqa: E402
import data as D  # noqa: E402

UNIONS = {'C54': ['C1', 'C16', 'C41c'], 'C65': ['C52', 'C41c'], 'C55': ['C1', 'C41c'], 'B_C65': ['B_C52', 'B_C41']}
VOTE = ['C54', 'C65', 'C47', 'C56', 'C12']
AUTH = {  # author's reported numbers (task text): 1min C/P, 3min C/P, events, median lead 1min / 3min, base 1min / 3min
    'C54': ('282/282', '217/217', '17/17', '536/534', '0.4964/0.4961'),
    'C65': ('282/282', '203/203', '17/17', '536/534', '0.633/0.642'),
    'C47': ('380/384', '266/268', '17/17', '477/468', '0.5322/0.5465'),
    'C56': ('212/216', '161/165', '17/17', '477/462', '0.5045/0.5058'),
    'C12': ('203/204', '153/155', '17/17', '486/486', '0.5355/0.5371'),
}


def preds(cid, folder='preds'):
    if cid in UNIONS:
        out = {'1min': set(), '3min': set()}
        for m in UNIONS[cid]:
            p = preds(m, folder)
            for k in out:
                out[k] |= {tuple(x) for x in p[k]}
        return {k: sorted(v) for k, v in out.items()}
    return json.load(open(os.path.join(HERE, folder, cid + '.json')))


def inwin(k, P):
    d = S.load(k)
    last = d['evi'][-1]
    return {(t, kd) for t, kd in map(tuple, P) if d['in_window'][d['row'][t]] and d['row'][t] < last}


def base(k, brows, irows):
    d = S.load(k)
    evi, evk = d['evi'], d['evk']
    rows, ok = [], []
    for t, kd in sorted(inwin(k, brows)):
        T = d['row'][t]
        j = int(np.searchsorted(evi, T, side='right'))
        rows.append(T)
        ok.append(evk[j] == kd)
    ir = sorted({d['row'][t] for t, kd in inwin(k, irows)})
    r, per = D.base_at_level(d, np.array(rows), np.array(ok), np.array(ir))
    return round(float(r), 4), per


if __name__ == '__main__':
    R = {c: {k: S.score(k, preds(c)[k]) for k in ('1min', '3min')} for c in VOTE}
    print('## fresh re-run vs the author\n')
    print('| id | 1min C/P | 3min C/P | events 1min / 3min | median lead 1min / 3min | lead17 1min / 3min | gaps w/ wrong 1min / 3min | days all right | author: 1min C/P, 3min C/P, events, median lead | match |')
    print('|---|---|---|---|---|---|---|---|---|---|')
    for c in VOTE:
        a, b = R[c]['1min'], R[c]['3min']
        got = ('%d/%d' % (a['C'], a['P']), '%d/%d' % (b['C'], b['P']), '%d/17' % a['ev'] if a['ev'] == b['ev'] else '%d/%d' % (a['ev'], b['ev']),
               '%g/%g' % (a['lead'], b['lead']))
        au = AUTH[c]
        m = got[0] == au[0] and got[1] == au[1] and got[3] == au[3] and a['ev'] == 17 and b['ev'] == 17
        print('| %s | %s | %s | %d / %d | %g / %g | %s / %s | %d / %d | %d/%d, %d/%d | %s, %s, %s, %s | %s |' % (
            c, got[0], got[1], a['ev'], b['ev'], a['lead'], b['lead'], a['lead17'], b['lead17'], a['gap_wrong'],
            b['gap_wrong'], a['days_all_right'], a['days_with_pred'], b['days_all_right'], b['days_with_pred'],
            au[0], au[1], au[2], au[3], 'yes' if m else 'NO'))
    print('\n## same (row, kind) set as round 2 (in-window rows before the last event)\n')
    print('| id | 1min fresh / r2 / same | 3min fresh / r2 / same |')
    print('|---|---|---|')
    for c in VOTE + ['C1', 'C16', 'C41c', 'C52', 'C59']:
        f = preds(c)
        o = preds(c, '../chat2/preds') if c != 'C65' else {k: sorted({tuple(x) for m in ('C52', 'C41c') for x in json.load(open('../chat2/preds/%s.json' % m))[k]}) for k in ('1min', '3min')}
        cells = []
        for k in ('1min', '3min'):
            A, B = inwin(k, f[k]), inwin(k, o[k])
            cells.append('%d / %d / %s' % (len(A), len(B), 'yes' if A == B else 'NO'))
        print('| %s | %s | %s |' % (c, cells[0], cells[1]))
    print('\n## C65 vs other authors\' own dumps of C52 + C41c, and C56 vs C59\n')
    print('| compare | 1min sizes / same | 3min sizes / same |')
    print('|---|---|---|')
    f = preds('C65')
    a10 = json.load(open(ROOT + '/agent10/xc/U61c.json'))
    cells = []
    for k in ('1min', '3min'):
        d = S.load(k)
        B = inwin(k, [(str(d['ts_utc'][int(r)]), kd) for r, kd in zip(a10[k]['rows'], a10[k]['kinds'])])
        A = inwin(k, f[k])
        cells.append('%d vs %d / %s' % (len(A), len(B), 'yes' if A == B else 'NO'))
    print('| C65 (mine, fresh) vs agent10 xc/U61c.json (C76) | %s | %s |' % tuple(cells))
    a01 = json.load(open(ROOT + '/agent01/r2/preds/C41c.json'))
    cells = []
    for k in ('1min', '3min'):
        A, B = inwin(k, preds('C41c')[k]), inwin(k, a01[k])
        cells.append('%d vs %d / %s' % (len(A), len(B), 'yes' if A == B else 'NO'))
    print('| C41c (mine, fresh) vs agent01 r2/preds/C41c.json | %s | %s |' % tuple(cells))
    cells = []
    for k in ('1min', '3min'):
        A, B = inwin(k, preds('C56')[k]), inwin(k, preds('C59')[k])
        cells.append('%d vs %d / %s' % (len(A), len(B), 'yes' if A == B else 'NO'))
    print('| C56 (agent04 builder) vs C59 (agent08 builder) | %s | %s |' % tuple(cells))
    print('\n## per day, correct / predictions\n')
    print('| id | table | ' + ' | '.join(S.DAYS) + ' |')
    print('|---|---|' + '---|' * len(S.DAYS))
    for c in VOTE:
        for k in ('1min', '3min'):
            pd = R[c][k]['per_day']
            print('| %s | %s | %s |' % (c, k, ' | '.join('%d/%d' % tuple(pd[x]) for x in S.DAYS)))
    print('\n## earliest-correct lead per event, minutes (1min / 3min)\n')
    d = S.load('1min')
    print('| # | event | kind | ' + ' | '.join(VOTE) + ' |')
    print('|---|---|---|' + '---|' * len(VOTE))
    for j, e in enumerate(d['ev']):
        print('| %d | %s | %s | %s |' % (j, e['ts_utc'] if 'ts_utc' in e else d['ts_utc'][e['i']], e['kind'], ' | '.join(
            '%s / %s' % (R[c]['1min']['lead_by_event'][j], R[c]['3min']['lead_by_event'][j]) for c in VOTE)))
    print('\n## base for C65 at ws60r level (my recompute)\n')
    print('| table | base | above50 correct/n | below50 correct/n |')
    print('|---|---|---|---|')
    for k in ('1min', '3min'):
        r, per = base(k, preds('B_C65')[k], preds('C65')[k])
        print('| %s | %.4f | %d/%d | %d/%d |' % (k, r, per[1][0], per[1][1], per[0][0], per[0][1]))
    json.dump(R, open('scores3.json', 'w'), indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))


def base_kind(k, brows, irows):
    """per kind, then D.base_at_level per level, weighted by the idea's own calls of each kind (my round-2 convention)"""
    d = S.load(k)
    evi, evk = d['evi'], d['evk']
    B = []
    for t, kd in sorted(inwin(k, brows)):
        T = d['row'][t]
        B.append((T, kd, evk[int(np.searchsorted(evi, T, side='right'))] == kd))
    I = sorted((d['row'][t], kd) for t, kd in inwin(k, irows))
    tot, out = 0.0, {}
    for kind in ('over77', 'under23'):
        br = [(T, o) for T, kd, o in B if kd == kind]
        ir = [T for T, kd in I if kd == kind]
        r, per = D.base_at_level(d, np.array([t for t, _ in br]), np.array([o for _, o in br]), np.array(ir))
        out[kind] = (round(float(r), 4), per, len(ir))
        tot += len(ir) * r
    return round(tot / len(I), 4), out


if __name__ == '__main__':
    print('\n## base for C65, per kind then at level (round-2 convention)\n')
    print('| table | base | over77: base, above50 c/n, below50 c/n, calls | under23: base, above50 c/n, below50 c/n, calls |')
    print('|---|---|---|---|')
    for k in ('1min', '3min'):
        r, o = base_kind(k, preds('B_C65')[k], preds('C65')[k])
        cell = lambda x: '%.4f, %d/%d, %d/%d, %d' % (x[0], x[1][1][0], x[1][1][1], x[1][0][0], x[1][0][1], x[2])  # noqa: E731
        print('| %s | %.4f | %s | %s |' % (k, r, cell(o['over77']), cell(o['under23'])))
