"""Chat round 2 (agent04): score the vote pool with ONE scorer (chat1/score.py: a prediction lasts until the next
50-crossed ws60r-to-oob; (row, kind) once; in-window rows with a next event only) and check it against the numbers in
the round-2 candidate list. Also: row-by-row equality of the duplicate pairs, and the per-event table.
Columns as chat1/score.py, plus
  clean   events whose gap holds >= 1 correct prediction and no wrong one (episodes, n = 17)
  m17e    mean over all 17 events of the EARLIEST correct lead (a miss = 0)
  m17     mean over all 17 events of the CALLED lead (from the first row of the unbroken correct run that ends at the
          event; an event whose last prediction is wrong = 0)
Run: python3 -B score2.py   -> prints tables, writes chat2/score2.json"""
import json
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'chat1'))
import score as S  # noqa: E402

P2, P1 = os.path.join(HERE, 'preds'), os.path.join(HERE, '..', 'chat1', 'preds')
# reported (P, C, events_predicted, median lead, days held, base) per table, from the round-2 candidate list
REP = dict(S.REP)
REP.update({
 'C51': ((338, 338, 17, 477, 7, .653), (240, 240, 17, 465, 7, .662)),
 'C52': ((266, 266, 17, 477, 7, .641), (191, 191, 17, 465, 7, .65)),
 'C53': ((314, 314, 17, 477, 7, .6478), (230, 230, 17, 465, 7, .6558)),
 'C54': ((282, 282, 17, 536, 7, .4964), (217, 217, 17, 534, 7, .4961)),
 'C55': ((183, 183, 17, 536, 7, .5025), (133, 133, 17, 534, 7, .5056)),
 'C56': ((216, 212, 17, 477, 7, .5045), (165, 161, 17, 462, 7, .5058)),
 'C57': ((282, 282, 17, 536, 7, .496), (218, 218, 17, 534, 7, .488)),
 'C58': ((100, 100, 16, 378, 7, .593), (76, 76, 16, 379.5, 7, .599)),
 'C59': ((216, 212, 17, 477, 7, .5668), (165, 161, 17, 462, 7, .5758)),
 'C60': ((354, 354, 17, 536, 7, .499), (253, 253, 17, 534, 7, .499)),
 'C61': ((282, 282, 17, 536, 7, .502), (204, 204, 17, 534, 7, .506)),
 'C62': ((100, 100, 16, 378, 7, .501), (76, 76, 16, 379.5, 7, .505)),
 'C63': ((338, 338, 17, 477, 7, .6531), (240, 240, 17, 465, 7, .6624)),
 'C64': ((266, 266, 17, 477, 7, .6472), (191, 191, 17, 465, 7, .6584)),
})
POOL = ['C1', 'C11', 'C12', 'C13', 'C41', 'C46', 'C47', 'C48'] + ['C%d' % i for i in range(51, 65)] + \
       ['C41c', 'C57c', 'C58c', 'C60c', 'C61c']
DUPS = [('C51', 'C63'), ('C52', 'C64'), ('C56', 'C59'), ('C58', 'C62'), ('C54', 'C57c'), ('C54', 'C57'),
        ('C60', 'C60c'), ('C61', 'C61c'), ('C58', 'C58c')]


def g(cid):
    for p in (os.path.join(P2, cid + '.json'), os.path.join(P1, cid + '.json')):
        if os.path.exists(p):
            return json.load(open(p))
    raise SystemExit(cid)


def clean(k, P):
    byj = {}
    for r, kind, ok, j in S.resolve(k, P):
        byj.setdefault(j, []).append(ok)
    return sum(1 for L in byj.values() if all(L))


def rows(k, P):
    return set((r, kind) for r, kind, ok, j in S.resolve(k, P))


def main():
    out = {}
    print('| id | table | C/P reported | C/P re-run | events rep / re-run | median lead rep / re-run | match | clean | gaps with a wrong | m17e | m17 (called) | days held | level base (author base rows) |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for cid in POOL:
        G = g(cid); out[cid] = {}
        for t, k in enumerate(('1min', '3min')):
            s = S.score(k, G[k], G['b' + k]); s['clean'] = clean(k, G[k])
            rp = REP.get(cid, (None, None))[t]
            if rp:
                m = s['P'] == rp[0] and s['C'] == rp[1] and s['evp'] == rp[2] and s['lead'] is not None and abs(s['lead'] - rp[3]) < .01
                rs = ('%d/%d' % (rp[1], rp[0]), '%d' % rp[2], '%s' % rp[3], 'yes' if m else 'NO')
            else:
                m = None; rs = ('-', '-', '-', '-')
            s['match'] = m
            out[cid][k] = s
            print('| %s | %s | %s | %d/%d | %s / %d | %s / %s | %s | %d | %d | %.1f | %.1f | %d | %s |' % (
                cid, k, rs[0], s['C'], s['P'], rs[1], s['evp'], rs[2], s['lead'], rs[3], s['clean'], s['gw'], s['m17e'],
                s['m17'], s['held'], '-' if s['lvl'] is None else '%.3f' % s['lvl']))
    print()
    print('| pair | table | rows A | rows B | only A | only B | identical |')
    print('|---|---|---|---|---|---|---|')
    for a, b in DUPS:
        for k in ('1min', '3min'):
            A, B = rows(k, g(a)[k]), rows(k, g(b)[k])
            print('| %s / %s | %s | %d | %d | %d | %d | %s |' % (a, b, k, len(A), len(B), len(A - B), len(B - A), 'yes' if A == B else 'no'))
    print()
    ev = list(out['C1']['1min']['per_event'])
    ids = ['C11', 'C51', 'C53', 'C54', 'C60c', 'C1', 'C52', 'C55', 'C61c', 'C47', 'C56', 'C12', 'C13', 'C58c']
    print('| event (1min label) | ' + ' | '.join(ids) + ' |')
    print('|---|' + '---|' * len(ids))
    for e in ev:
        cells = []
        for c in ids:
            a = out[c]['1min']['per_event'][e]; b = out[c]['3min']['per_event'].get(e) or list(out[c]['3min']['per_event'].values())[ev.index(e)]
            f = lambda x: '-' if x is None else '%g' % x
            cells.append('%s / %s' % (f(a[0]), f(b[0])) + ('' if a[0] == a[1] and b[0] == b[1] else ' (c %s / %s)' % (f(a[1]), f(b[1]))))
        print('| %s | %s |' % (e, ' | '.join(cells)))
    json.dump(out, open(os.path.join(HERE, 'score2.json'), 'w'), indent=0, default=lambda o: o.item() if hasattr(o, 'item') else str(o))


if __name__ == '__main__':
    main()
