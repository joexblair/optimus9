"""HIS 1129 *"yes, test the agreed 5 on 09-03 to 09-27"*: the five rules every agent voted for (RESULT.md), run on the
weeks no agent read, with the scribe's own builds (scribe/mine.py, written from the rule text) and its scorer.

    window   rows from 2026-09-03 00:00:00 (the tables' first row); the first 2 h are the lookback ONLY, so events
             and calls count from 2026-09-03 02:00:00 to the last row of 09-27 (23:59 on 1min, 23:57 on 3min)
    events   D.events(d), the 50-crossed rule (HIS 1129), on these rows
    control  "the opposite of the last ws60r-to-oob", called on every row after the window's first event - the order
             control the agents raised in round 1
    beside   each in-sample number (09-28 .. 10-04) from scribe/results.json, and the in-sample control from the same
             scorer
"""
import io
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [ROOT, os.path.join(ROOT, 'scribe'), '/home/joe/thecodes']
_o = sys.stdout; sys.stdout = io.StringIO()
import data as D
import mine as M
sys.stdout = _o

LOOK_FROM, START, END = '2026-09-03 00:00:00', '2026-09-03 02:00:00', '2026-09-27 23:59:59'
DAYS_H = tuple('09-%02d' % x for x in range(3, 28))
CANDS = ('C78', 'C79', 'C47', 'C81', 'C82')


def load_holdout(k):
    _e = sys.stderr; sys.stderr = io.StringIO()
    try:
        from optimus9.config import get_db_config
        from optimus9 import DatabaseManager
    finally:
        sys.stderr = _e
    db = DatabaseManager(**get_db_config()); db.connect()
    try:
        R = db.execute("SELECT ts_ms, ts_utc, `date`, %s FROM %s WHERE r_cfg='6,6,9' AND r_read='closed_prev_30s' "
                       "AND ts_utc BETWEEN %%s AND %%s ORDER BY ts_ms" % (', '.join(D.LINES), D.TABLES[k]),
                       (LOOK_FROM, END), fetch=True)
    finally:
        db.disconnect()
    d = {'ts_ms': np.array([r['ts_ms'] for r in R], np.int64), 'ts_utc': np.array([str(r['ts_utc']) for r in R]),
         'date': np.array([r['date'] for r in R])}
    for n in D.LINES:
        d[n] = np.array([float(r[n]) for r in R], float)
    assert (np.diff(d['ts_ms']) == {'1min': 60000, '3min': 180000}[k]).all(), 'a row is missing'
    d['in_window'] = d['ts_utc'] >= START
    d['k'] = k; d['lb'] = M.LB[k]; d['step'] = M.STEP[k]; d['n'] = len(d['ws60r'])
    ev = D.events(d)
    d['ev_i'] = np.array([e['i'] for e in ev], int); d['ev_k'] = np.array([e['kind'] for e in ev])
    return d


def order_control(d):
    """every in-window row after the window's first event calls the opposite of the last event at or before it."""
    P = set()
    for r in np.flatnonzero(d['in_window']):
        j = int(np.searchsorted(d['ev_i'], r, side='right')) - 1
        if j >= 0:
            P.add((int(r), M.O if d['ev_k'][j] == M.U else M.U))
    return P


def run(d, days):
    M.DAYS = days
    out = {}
    for cid in CANDS + ('control',):
        P = order_control(d) if cid == 'control' else {p for p in M.CANDS[cid](d) if d['in_window'][p[0]]}
        S = M.score(d, P)
        row = {'C': S['C'], 'P': S['P'], 'pending': S['pending'], 'ev': S['ev'], 'events': S['events'],
               'median_lead': S['median_lead'], 'lead17': S['lead17'],
               'wrong_gaps': [d['ts_utc'][d['ev_i'][g]] for g in S['wrong_gaps']], 'first': S['first'],
               'per_day': S['per_day']}
        if cid != 'control':
            B = M.score(d, {p for p in M.BASES[cid](d) if d['in_window'][p[0]]})
            rate, per, pdays, held = M.base_rate(d, B, S)
            row.update(base=rate, held=held, days_with_calls=sum(1 for x in days if S['per_day'][x][1]))
        out[cid] = row
    return out


def main():
    ins = json.load(open(os.path.join(ROOT, 'scribe', 'results.json')))['cands']
    res = {}
    for k in ('1min', '3min'):
        dh = load_holdout(k)
        res[k] = {'H': run(dh, DAYS_H), 'd': dh}
        di = M.get(k)
        res[k]['I_control'] = run(di, ('09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04'))['control']
        nO = int((dh['ev_k'] == M.O).sum()); nU = int((dh['ev_k'] == M.U).sum())
        alt = int(sum(a != b for a, b in zip(dh['ev_k'], dh['ev_k'][1:])))
        print('%s held-out: rows %d (%s .. %s), in window from %s: %d; events %d (over77 %d, under23 %d); '
              'event-to-event changes %d, of which switch kind %d; every cross %d'
              % (k, dh['n'], dh['ts_utc'][0], dh['ts_utc'][-1], START, int(dh['in_window'].sum()), len(dh['ev_i']), nO,
                 nU, len(dh['ev_i']) - 1, alt, len(D.events(dh, 'every-cross'))))
    print('\n| id | table | 09-28..10-04 C/P | events | median lead | lead17 | 09-03..09-27 C/P | events | median lead | '
          'lead17 | gaps with a wrong call | base at level | days held / days with calls |')
    print('|' + '---|' * 13)
    for cid in CANDS + ('control',):
        for k in ('1min', '3min'):
            h = res[k]['H'][cid]
            i = res[k]['I_control'] if cid == 'control' else ins['%s|%s' % (cid, k)]
            ie = 17
            print('| %s | %s | %d/%d | %d/%d | %g | %.1f | %d/%d (%.1f%%) | %d/%d | %g | %.1f | %d | %s | %s |' % (
                cid, k, i['C'], i['P'], i['ev'], ie, i['median_lead'], i['lead17'], h['C'], h['P'],
                100.0 * h['C'] / h['P'] if h['P'] else 0, h['ev'], h['events'], h['median_lead'], h['lead17'],
                len(h['wrong_gaps']), ('%.3f' % h['base']) if 'base' in h else '-',
                ('%d / %d' % (h['held'], h['days_with_calls'])) if 'held' in h else '-'))
    for k in ('1min', '3min'):
        dh = res[k]['d']
        print('\n%s held-out per event: earliest-correct lead (min), - = not predicted' % k)
        print('| # | event | kind | ' + ' | '.join(CANDS + ('control',)) + ' |')
        print('|' + '---|' * (3 + len(CANDS) + 1))
        for j in range(len(dh['ev_i'])):
            print('| %d | %s | %s | ' % (j + 1, dh['ts_utc'][dh['ev_i'][j]], dh['ev_k'][j]) + ' | '.join(
                ('%g' % res[k]['H'][c]['first'][j]) if j in res[k]['H'][c]['first'] else '-' for c in CANDS + ('control',)) + ' |')
    json.dump({k: {'H': {c: {x: v for x, v in r.items() if x != 'first'} for c, r in res[k]['H'].items()},
                   'I_control': {x: v for x, v in res[k]['I_control'].items() if x != 'first'}} for k in res},
              open(os.path.join(HERE, 'holdout.json'), 'w'), indent=1, default=str)


if __name__ == '__main__':
    main()
