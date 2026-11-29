"""agent03 chat round 2: ONE scorer (chat1_score.score, standard reading) for every candidate, members from chat2/auth_*.json
(chat2_dump.py, each author's own code). Unions are built here, every (row, kind) pair counted once:
  C53 = C11 + agent03's I filter (chat1_seam.filt / intent), rebuilt from this round's C11 dump
  C54 = C1 | C16 | C41c      C55 = C1 | C41c      C57 = C16 | C41 | C1      C58 = C62 = C32 | C41
  C60 = C51 | C41            C61 = C52 | C41
Extra per table, beyond chat1_score:
  run17  mean over all 17 events of the lead from the first row of the unbroken run of correct calls that ends at the
         event (0 when the event's last call is wrong or it has no call); = agent04's m17 / agent05's run17
  first  earliest correct lead per event (min)
python3 chat2_score.py [CID ...]  -> chat2/scored.json"""
import json, sys
import numpy as np
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
import h3 as H
import chat1_score as S
import chat1_seam as Q

DIR = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03/chat2'
L5 = S.L5
L4 = ['ws3r', 'ws10r', 'ws15r', 'ws30r']
UNION = {'C54': ['C1', 'C16', 'C41c'], 'C55': ['C1', 'C41c'], 'C57': ['C16', 'C41', 'C1'], 'C58': ['C32', 'C41'],
         'C62': ['C32', 'C41'], 'C60': ['C51', 'C41'], 'C61': ['C52', 'C41']}
TRIG = {'C1': ['ws3r'], 'C11': L5, 'C12': ['ws3r'], 'C13': ['ws3r'], 'C16': L5, 'C41': ['ws3r', 'ws10r'],
        'C41c': ['ws3r', 'ws10r'], 'C32': ['ws3r', 'ws10r', 'ws15r'], 'C47': ['ws3r', 'ws5r', 'ws10r'],
        'C48': ['ws3r'], 'C51': L5, 'C52': L4, 'C53': L5, 'C54': L5, 'C55': L4, 'C56': ['ws3r'], 'C57': L5,
        'C58': ['ws3r', 'ws10r', 'ws15r'], 'C59': ['ws3r'], 'C60': L5, 'C61': L4, 'C62': ['ws3r', 'ws10r', 'ws15r'],
        'C63': L5, 'C64': L4}
EXTRA = {}          # name -> (builder(d, rows_of) -> [(row, kind)], trig)   filled by chat2_new.py


def rows_of(d, cid):
    if cid in EXTRA:
        return EXTRA[cid][0](d, lambda c: rows_of(d, c))
    if cid in UNION:
        return sorted(set(x for m in UNION[cid] for x in rows_of(d, m)))
    if cid == 'C53':
        return Q.filt(d, rows_of(d, 'C11'), Q.intent(d))
    P = json.load(open('%s/auth_%s.json' % (DIR, cid)))
    return S.preds_rows(d, P[d['_k']])


def run17(d, preds):
    r = H.score_x(d, preds)
    ev_row, ts = d['ev_row'], d['ts_ms']
    per = {j: [] for j in range(len(ev_row))}
    for p, k, ok in r['_rows']:
        per[int(np.searchsorted(ev_row, p, side='right'))].append((p, ok))
    out = []
    for j in range(len(ev_row)):
        run = None
        for p, ok in sorted(per[j]):
            if ok and run is None:
                run = p
            elif not ok:
                run = None
        out.append((ts[ev_row[j]] - ts[run]) / 60000.0 if run is not None else 0.0)
    return out


def score(cid):
    o = {}
    for k in ('1min', '3min'):
        d = H.get(k); d['_k'] = k
        pr = rows_of(d, cid)
        trig = EXTRA[cid][1] if cid in EXTRA else TRIG[cid]
        x = S.score(d, pr, trig)
        rl = run17(d, pr)
        x['run17'] = float(np.mean(rl)); x['runlead'] = rl
        o[k] = x
    return o


def fmt(cid, o):
    s = '%-6s' % cid
    for k in ('1min', '3min'):
        x = o[k]
        s += ' | %s %d/%d ev%d clean%d wep%d lead%s m17 %.1f run17 %.1f base %.3f held%d' % (
            k[:2], x['C'], x['P'], x['ev'], x['clean'], x['wrongep'], x['lead'], x['mean17'], x['run17'],
            x['base'] or -1, x['held'])
    return s


if __name__ == '__main__':
    ids = sys.argv[1:] or ['C1', 'C11', 'C12', 'C13', 'C16', 'C32', 'C41', 'C41c', 'C47', 'C48', 'C51', 'C52', 'C53',
                           'C54', 'C55', 'C56', 'C57', 'C58', 'C59', 'C60', 'C61', 'C62', 'C63', 'C64']
    allo = {}
    for c in ids:
        o = score(c); allo[c] = o
        print(fmt(c, o))
    json.dump(allo, open(DIR + '/scored.json', 'w'), default=float)
