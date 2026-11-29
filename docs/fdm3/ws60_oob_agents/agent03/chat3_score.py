"""agent03 chat round 3: score the vote set fresh with ONE scorer (chat2_score -> chat1_score.score, standard reading),
members from chat3/auth_*.json (chat3_dump.py, each author's own code, dumped this round).
  C65 = agent01's round-2 NEW1, built by agent01/r2/new2.py NEW['NEW1'] (dumped as one list)
  X61 = C52 | C41c built here from the two member dumps (= C65 .. C76 by their rules)
Also checks that the NEW1 copies are the same (row, kind) set: C65 (agent01 script) vs X61 (my build) vs agent10's
xc/U61c.json vs agent04's chat2/preds/C61c.json, and C56 vs C59.
python3 -B chat3_score.py  -> chat3/scored.json, chat3/per_event.md"""
import json, sys
import numpy as np
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
import h3 as H
import chat2_score as S2

ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
S2.DIR = ROOT + '/agent03/chat3'
S2.TRIG['C65'] = S2.L4
S2.EXTRA['X61'] = (lambda d, ro: sorted(set(ro('C52')) | set(ro('C41c'))), S2.L4)
S2.EXTRA['X53'] = (lambda d, ro: sorted(set(ro('C53')) | set(ro('C41c'))), S2.L5)


def same_sets():
    out = []
    for k in ('1min', '3min'):
        d = H.get(k); d['_k'] = k
        ts = [str(x) for x in d['ts_utc']]
        a = set(S2.rows_of(d, 'C65')); b = set(S2.rows_of(d, 'X61'))
        u = json.load(open(ROOT + '/agent10/xc/U61c.json'))[k]
        kk = u.get('kinds') or u.get('kind')
        c10 = set(zip(u['rows'], kk)) if kk is not None else None
        p4 = json.load(open(ROOT + '/agent04/chat2/preds/C61c.json'))[k]
        idx = {s: i for i, s in enumerate(ts)}
        c4 = set((idx[x[0]], x[1]) for x in p4)
        c56 = set(S2.rows_of(d, 'C56')); c59 = set(S2.rows_of(d, 'C59'))
        out.append((k, len(a), len(b), a == b, None if c10 is None else (len(c10), c10 == a), len(c4), c4 == a,
                    len(c56), len(c59), c56 == c59))
    return out


if __name__ == '__main__':
    for r in same_sets():
        print('sets', r)
    ids = sys.argv[1:] or ['C54', 'C65', 'X61', 'C47', 'C56', 'C59', 'C12', 'C13', 'C53', 'C55', 'C51', 'C52', 'X53']
    res = {}
    for c in ids:
        o = S2.score(c); res[c] = o
        print(S2.fmt(c, o))
    d = H.get('1min')
    ev = [(d['ts_utc'][r], k) for r, k in zip(d['ev_row'], d['ev_kind'])]
    lines = ['| # | event (1min row) | kind | ' + ' | '.join(ids) + ' |', '|---|---|---|' + '---|' * len(ids)]
    for j in range(17):
        cells = []
        for c in ids:
            a, b = res[c]['1min'], res[c]['3min']
            f = lambda x: ('%.0f' % x['first'][j]) if j in x['first'] else '-'
            w = lambda x: ('w' if j in x['wrong'] else '')
            cells.append('%s%s / %s%s' % (f(a), w(a), f(b), w(b)))
        lines.append('| %d | %s | %s | %s |' % (j, ev[j][0], ev[j][1], ' | '.join(cells)))
    open(S2.DIR + '/per_event.md', 'w').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))
    keep = ('C', 'P', 'ev', 'clean', 'wrongep', 'lead', 'mean17', 'run17', 'base', 'held', 'per_day', 'first', 'runlead',
            'wrong', 'order')
    json.dump({c: {k: {kk: v for kk, v in res[c][k].items() if kk in keep} for k in res[c]} for c in res},
              open(S2.DIR + '/scored.json', 'w'), default=float)
