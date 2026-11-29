"""round 6: copy of r5_score.py reading r6_full/ (fresh builds) and writing r6_scores.json. round 5 (copy of r4_score.py, reads r5_full/; C80 = C1|C16|C41c|T5, C81 = C48c|T3, C82 = C12|T3q, C89 = C12|T3; r4 doc: copy of r3_score.py, C78 = C1|C16|C41c|T52, C79 = C65|T4): score the candidates from the r3_full/ builds (author code, full tables) with ONE scorer, both tables.
Unions are built from causal members only (r2_trunc_cmp.py): C54 = C1|C16|C41c, C55 = C1|C41c, C51|C41c, C52|C41c.

Columns:
  C/P        correct / predictions (h9.score: in-window calls with a next ws60r-to-oob; a call lasts until that event)
  events     events whose gap holds at least one correct call (earliest-correct reading; agent01 / 02 / 03 / 10)
  med lead   the median of the earliest-correct leads over the events called
  lead17     the mean of the earliest-correct leads over all 17 events, a missed event = 0
  wrong gaps gaps (before one event) that hold a wrong call; clean = gaps with >= 1 call and 0 wrong
  held       days (of 7) whose C/P is above the day's base at ws60r level (base = every stretch trough / peak of the
             set's lines other than ws60r, h9.ext_stretch; the round-1 base of my NEW1-3)
"""
import io
import json
import sys

sys.dont_write_bytecode = True
A9 = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09'
sys.path.insert(0, A9); sys.path.insert(0, A9 + '/chat'); sys.path.insert(1, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
import numpy as np
_o = sys.stdout; sys.stdout = io.StringIO()
import h9, common as C
sys.stdout = _o

LINES = {'C1': 'ws3r ws10r ws15r ws30r ws60r', 'C51': 'all six', 'C52': 'ws3r ws10r ws15r ws30r ws60r',
         'C53': 'all six', 'C54': 'all six', 'C55': 'ws3r ws10r ws15r ws30r ws60r', 'C51|C41c': 'all six',
         'C52|C41c': 'ws3r ws10r ws15r ws30r ws60r', 'C47': 'ws3r ws5r ws10r ws60r', 'C48c': 'ws3r ws60r',
         'C48': 'ws3r ws60r', 'C12': 'ws3r ws15r ws30r ws60r', 'C13': 'ws3r ws30r ws60r', 'C11': 'all six',
         'C46': 'all six', 'C16': 'all six', 'C41c': 'ws3r ws10r ws15r ws30r', 'C41': 'ws3r ws10r ws15r ws30r', 'C32': 'ws3r ws10r ws15r ws30r',
         'C32|C41c': 'ws3r ws10r ws15r ws30r', 'C65': 'ws3r ws10r ws15r ws30r ws60r', 'C59': 'ws3r ws60r', 'C32|C41': 'ws3r ws10r ws15r ws30r', 'T52': 'ws3r ws5r ws10r ws60r', 'T52b': 'ws3r ws5r ws10r ws60r', 'T4': 'ws3r ws10r ws15r ws30r ws60r', 'T5': 'all six', 'C1|C16|C41c|T52': 'all six', 'C65|T4': 'ws3r ws10r ws15r ws30r ws60r', 'C1|C16|C41c|C52|T52|T4': 'all six', 'C1|C16|C41c|C52|T5': 'all six', 'C51|C41c|T5': 'all six', 'C1|C16|C41c|T5': 'all six'}
LINES.update({'T3': 'ws3r ws60r', 'T3q': 'ws3r ws15r ws30r ws60r', 'C1|C16|C41c|T5': 'all six', 'C48c|T3': 'ws3r ws60r',
              'C12|T3q': 'ws3r ws15r ws30r ws60r', 'C12|T3': 'ws3r ws15r ws30r ws60r'})
for _dp in ('5', '7.5', '12.5', '15', '20'):
    LINES.update({'C1|C16|C41c|T5dp' + _dp: 'all six', 'C1|C16|C41c|T52dp' + _dp: 'all six', 'C65|T4dp' + _dp: 'ws3r ws10r ws15r ws30r ws60r',
                  'C48c|T3dp' + _dp: 'ws3r ws60r', 'C12|T3qdp' + _dp: 'ws3r ws15r ws30r ws60r', 'C12|T3dp' + _dp: 'ws3r ws15r ws30r ws60r'})
ALIAS = {'C80': 'C1|C16|C41c|T5', 'C81': 'C48c|T3', 'C82': 'C12|T3q', 'C89': 'C12|T3', 'C54': 'C1|C16|C41c', 'C56': 'C48c', 'C78': 'C1|C16|C41c|T52', 'C79': 'C65|T4', 'X1': 'C1|C16|C41c|C52|T52|T4', 'X2': 'C1|C16|C41c|C52|T5', 'X3': 'C51|C41c|T5', 'X4': 'C1|C16|C41c|T5'}


def preds(cid, k):
    cid = ALIAS.get(cid, cid)
    if '|' in cid:
        return sorted(set().union(*[set(preds(x, k)) for x in cid.split('|')]))
    return [(int(t), q) for t, q, _ in json.load(open(A9 + '/chat/r6_full/%s_%s_full.json' % (cid, k)))['P']]


def per_event(d, P):
    ev = d['ev']; ei = np.array([e['i'] for e in ev]); ek = [e['kind'] for e in ev]; first = {}; wrong = {}; calls = {}
    for t, q in sorted(set(P)):
        if not d['in_window'][t]:
            continue
        j = int(np.searchsorted(ei, t, side='right'))
        if j >= len(ei):
            continue
        calls[j] = calls.get(j, 0) + 1
        if ek[j] != q:
            wrong[j] = wrong.get(j, 0) + 1
            continue
        first.setdefault(j, (d['ts_ms'][ei[j]] - d['ts_ms'][t]) / 60000.0)
    return [first.get(j, 0.0) for j in range(len(ev))], wrong, calls


def base_lines(cid):
    s = LINES[ALIAS.get(cid, cid)] if ALIAS.get(cid, cid) in LINES else LINES[cid]
    s = 'ws3r ws5r ws10r ws15r ws30r ws60r' if s == 'all six' else s
    return tuple(x for x in s.split() if x != 'ws60r')


def one(cid, k):
    d = h9.load(k); P = preds(cid, k)
    r = h9.score(d, P)
    b = h9.score(d, C.preds(C.ext2(d, None, base_lines(cid))))
    h9.at_level(d, r, b); held = h9.held(r, b)
    L, wr, calls = per_event(d, P)
    got = [x for x in L if x > 0]
    clean = sum(1 for j in calls if j not in wr)
    return {'c': r['correct'], 'p': r['predictions'], 'ev': len(got), 'med': float(np.median(got)) if got else None,
            'lead17': float(np.mean(L)), 'wrong_gaps': len(wr), 'wrong_calls': int(sum(wr.values())), 'clean': clean,
            'held': held, 'base': b['precision_at_level'], 'per_day': r['per_day'], 'L': L, 'wr': wr}


IDS = ['C80', 'C78', 'C79', 'C47', 'C81', 'C48c', 'C82', 'C89', 'C12', 'C54', 'C65']


if __name__ == '__main__':
    ids = sys.argv[1:] or IDS
    R = {c: {k: one(c, k) for k in ('1min', '3min')} for c in ids}
    print('| id | lines | C/P 1min | C/P 3min | events 1min / 3min | med lead 1min / 3min | lead17 1min / 3min | wrong gaps (calls) 1min / 3min | clean 1min / 3min | held 1min / 3min | base at level 1min / 3min |')
    print('|---|---|---|---|---|---|---|---|---|---|---|')
    for c in ids:
        a, b = R[c]['1min'], R[c]['3min']
        print('| %s | %s | %d/%d | %d/%d | %d / %d | %s / %s | %.1f / %.1f | %d (%d) / %d (%d) | %d / %d | %d / %d | %s / %s |' % (
            c.replace('|', ' OR '), LINES.get(ALIAS.get(c, c), LINES.get(c)), a['c'], a['p'], b['c'], b['p'], a['ev'], b['ev'],
            a['med'], b['med'], a['lead17'], b['lead17'], a['wrong_gaps'], a['wrong_calls'], b['wrong_gaps'], b['wrong_calls'],
            a['clean'], b['clean'], a['held'], b['held'], a['base'], b['base']))
    json.dump(R, open(A9 + '/chat/r6_scores.json', 'w'), default=str)
