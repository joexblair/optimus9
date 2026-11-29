"""Chat round 6 (agent04): score the fresh captures (chat6/preds) with ONE scorer (chat1/score.py: a call lasts until the
next 50-crossed ws60r-to-oob; (row, kind) once; in-window rows with a next event only).
1. every id I may vote for (C78 C79 C47 C81 C82) and the slot-1 rival C80 against the round-6 candidate list's numbers;
2. the fresh members and unions against my round-5 captures (chat5/preds), row by row (control row);
3. per-event earliest-correct lead, C78 / C80 / C79, both tables;
4. per day C/P for the five I vote for.
Columns: gw = gaps with a wrong call; lead17 = mean earliest-correct lead over 17 events (miss = 0);
unarmed = calls made while the called kind is not armed.
Run: python3 -B score6.py -> prints the tables, writes chat6/score6.json"""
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

P6 = os.path.join(HERE, 'preds')
P5 = os.path.join(HERE, '..', 'chat5', 'preds')
# (P, C, events_predicted, median lead, days held) as the round-6 candidate list prints them
REP = {
    'C78': ((431, 431, 17, 536, 7), (327, 327, 17, 534, 7)),
    'C79': ((382, 382, 17, 536, 7), (286, 286, 17, 534, 7)),
    'C80': ((464, 464, 17, 536, 7), (345, 345, 17, 534, 7)),
    'C81': ((283, 279, 17, 477, 7), (225, 221, 17, 468, 7)),
    'C82': ((328, 327, 17, 486, 7), (253, 251, 17, 486, 7)),
    'C47': ((384, 380, 17, 477, 7), (268, 266, 17, 468, 7)),
}
POOL = ['C78', 'C79', 'C47', 'C81', 'C82', 'C80']
MEM = ['C1', 'C16', 'C41c', 'C65', 'C47', 'C56', 'C12', 'T3', 'T4', 'T5', 'T1', 'T3q',
       'C54', 'C78', 'C79', 'C80', 'C81', 'C82']


def g(cid, where=P6):
    return json.load(open(os.path.join(where, cid + '.json')))


def main():
    res = {}
    print('| id | table | C/P listed | C/P re-run | events listed / re-run | median lead listed / re-run | days held listed / re-run | match | gaps with a wrong | unarmed | lead17 | base at level (author base rows) |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for cid in POOL:
        G = g(cid); res[cid] = {}
        for t, k in enumerate(('1min', '3min')):
            s = S3.stats(k, G[k], G['b' + k]); res[cid][k] = s
            rp = REP[cid][t]
            m = (s['P'], s['C'], s['evp'], s['held']) == (rp[0], rp[1], rp[2], rp[4]) and abs(s['lead'] - rp[3]) < .01
            print('| %s | %s | %d/%d | %d/%d | %d / %d | %g / %g | %d / %d | %s | %d | %d | %.1f | %.3f |' % (
                cid, k, rp[1], rp[0], s['C'], s['P'], rp[2], s['evp'], rp[3], s['lead'], rp[4], s['held'],
                'yes' if m else 'NO', s['gw'], s['unarmed'], s['m17e'], s['lvl']))
    print()
    print('| fresh (chat6) | table | rows fresh | rows round 5 | only fresh | only round 5 | identical |')
    print('|---|---|---|---|---|---|---|')
    for cid in MEM:
        for k in ('1min', '3min'):
            A = S3.rows(k, g(cid)[k]); B = S3.rows(k, g(cid, P5)[k])
            print('| %s | %s | %d | %d | %d | %d | %s |' % (cid, k, len(A), len(B), len(A - B), len(B - A), 'yes' if A == B else 'no'))
    print()
    PEV = ['C78', 'C80', 'C79']
    for k in ('1min', '3min'):
        d, ev, evi, evk, idx = S.get(k)
        st = S.STEP[k]
        keys = list(res['C80'][k]['per_event'])
        win0 = int(np.flatnonzero(d['in_window'])[0])
        print('| # (%s) | event | kind | gap (min) | %s |' % (k, ' | '.join(PEV)))
        print('|---|---|---|---|' + '---|' * len(PEV))
        for j, key in enumerate(keys):
            vals = [res[c][k]['per_event'][key][0] for c in PEV]
            if len(set(vals)) == 1 and j not in (0, 2):
                continue
            gap = (evi[j] - (evi[j - 1] if j else win0)) * st
            print('| %d | %s | %s | %d | %s |' % (j, d['ts_utc'][evi[j]], evk[j], gap, ' | '.join(
                '-' if v is None else '%d' % v for v in vals)))
        print()
    print('| id | table | ' + ' | '.join(S.DAYS) + ' |')
    print('|---|---|' + '---|' * len(S.DAYS))
    for cid in ('C78', 'C79', 'C47', 'C81', 'C82'):
        for k in ('1min', '3min'):
            pd = res[cid][k]['per_day']
            print('| %s | %s | %s |' % (cid, k, ' | '.join('%d/%d' % tuple(pd[x][:2]) for x in S.DAYS)))
    json.dump(res, open(os.path.join(HERE, 'score6.json'), 'w'), indent=0,
              default=lambda o: o.item() if hasattr(o, 'item') else str(o))


if __name__ == '__main__':
    main()
