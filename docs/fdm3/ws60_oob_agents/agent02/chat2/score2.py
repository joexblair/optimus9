"""chat round 2 (agent02): score the round-2 pool and the unions on ONE scorer (agent02/chat1/score_all.score, the same
rules as round 1: a prediction lasts until the next 50-crossed ws60r-to-oob; lead = earliest correct call per event;
lead17 = mean over the 17 events, a missed event = 0; stable = the lead from the start of the last unbroken run of
correct calls before the event (median over events); gaps w/ wrong = episodes holding >= 1 wrong call).
Unions: every (row, kind) of any member, counted once. run: python3 score2.py"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'chat1'))
import score_all as S  # noqa: E402

UNIONS = {
    'C54': ['C1', 'C16', 'C41c'], 'C55': ['C1', 'C41c'], 'C57': ['C16', 'C41', 'C1'],
    'C60': ['C51', 'C41'], 'C61': ['C52', 'C41'],
    'U60c': ['C51', 'C41c'], 'U61c': ['C52', 'C41c'], 'U53c': ['C53', 'C41c'], 'U53c16': ['C53', 'C41c', 'C16'],
    'U54_53': ['C1', 'C16', 'C41c', 'C53'],
}


def preds(cid):
    if cid in UNIONS:
        out = {'1min': set(), '3min': set()}
        for m in UNIONS[cid]:
            p = preds(m)
            for k in out:
                out[k] |= {tuple(x) for x in p[k]}
        return {k: sorted(v) for k, v in out.items()}
    return json.load(open(os.path.join(HERE, 'preds', cid + '.json')))


def stable17(k, x):
    return None


if __name__ == '__main__':
    ids = sys.argv[1:] or ['C1', 'C11', 'C12', 'C14', 'C16', 'C41', 'C41c', 'C47', 'C48', 'C51', 'C52', 'C53', 'C56',
                           'C59', 'C63', 'C64'] + list(UNIONS)
    R = {}
    for cid in ids:
        p = preds(cid)
        R[cid] = {k: S.score(k, p[k]) for k in ('1min', '3min')}
    json.dump(R, open(os.path.join(HERE, 'scores2.json'), 'w'), indent=1,
              default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    print('| id | table | C/P | events | median lead | lead17 | gaps w/ wrong | days all right |')
    print('|---|---|---|---|---|---|---|---|')
    for cid, r in R.items():
        for k in ('1min', '3min'):
            x = r[k]
            print('| %s | %s | %d/%d | %d/17 | %s | %s | %d | %d/%d |' % (cid, k, x['C'], x['P'], x['ev'], x['lead'],
                  x['lead17'], x['gap_wrong'], x['days_all_right'], x['days_with_pred']))
