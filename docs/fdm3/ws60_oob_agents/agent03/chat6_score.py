"""agent03 chat round 6: score fresh with ONE scorer (the round-5 scorer chat5_score, which is chat2_score ->
chat1_score.score, standard reading), members from chat6/auth_*.json (chat6_dump.py, each author's own code, dumped this
round). Every (row, kind) pair counts once.
Section A, control row: every chat6 member file = its chat5 file, (ts_ms, kind) for (ts_ms, kind), on both tables.
Section B: the round-5 table, the same-set checks against the other agents' stored files, test S and test F (as round 5).
Section C, test X (agent09's round-5 point, set before the run): the calls behind slot 1's split.
  C79f = C65 | T2f, the turn part on ws3r ws10r only (C79's lines among ws3r / ws5r / ws10r, the lines of C78's turn part).
  yes_if: (1) C80 differs from C78 and C79 from C79f on the same event(s) and table(s) only, and (2) on each such event the
  earliest correct call of C80 and of C79 is the same (row, kind), and (3) that call is a turn-rule row of a line that C78's
  turn part (ws3r ws5r ws10r) does not read.
python3 -B chat6_score.py  -> chat6/score_out.txt, chat6/scored.json, chat6/per_event.md, chat6/testx.txt"""
import json, os, sys
import numpy as np
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
import h3 as H
import chat2_score as S2
import chat5_score as C5

ROOT = C5.ROOT
ME = ROOT + '/agent03'
S2.DIR = ME + '/chat6'
S2.UNION['C79f'] = ['C65', 'T2f']
S2.TRIG['C79f'] = S2.L4
S2.TRIG['T2f'] = ['ws3r', 'ws10r']
S2.TRIG['TL5'] = S2.L5
S2.TRIG['A01TL5'] = S2.L5
C5.LINES['C79f'] = C5.LINES['C79']


def control():
    out = ['| member | table | chat6 pairs | chat5 pairs | identical |', '|---|---|---|---|---|']
    n = bad = 0
    for f in sorted(os.listdir(S2.DIR)):
        if not f.startswith('auth_'):
            continue
        g = ME + '/chat5/' + f
        if not os.path.exists(g):
            out.append('| %s | - | - | no chat5 file | - |' % f[5:-5]); continue
        a, b = json.load(open(S2.DIR + '/' + f)), json.load(open(g))
        for k in ('1min', '3min'):
            x, y = set(map(tuple, a[k])), set(map(tuple, b[k]))
            n += 1; bad += x != y
            if x != y or f[5:-5] in ('C1', 'C16', 'C41c', 'C65', 'C47', 'C56', 'C12', 'A10i52', 'T4', 'T3', 'TL5', 'T3q', 'A01TL5', 'A01T3', 'A01T3q'):
                out.append('| %s | %s | %d | %d | %s |' % (f[5:-5], k, len(x), len(y), x == y))
    out.append('')
    out.append('control: %d (member, table) cells compared, %d differ' % (n, bad))
    return out


def testx(res):
    out = []
    pairs = (('C80', 'C78'), ('C79', 'C79f'))
    diff = {}
    for A, B in pairs:
        for k in ('1min', '3min'):
            fa, fb = res[A][k]['first'], res[B][k]['first']
            for j in range(17):
                if abs(fa.get(j, 0) - fb.get(j, 0)) > 1e-9:
                    diff.setdefault((A, B), []).append((k, j, fb.get(j, 0), fa.get(j, 0)))
    out.append('| A vs B | table | event # | event row | lead B | lead A | A earliest correct call (row, kind) | member(s) holding it |')
    out.append('|---|---|---|---|---|---|---|---|')
    calls = {}
    for (A, B), L in diff.items():
        for k, j, lb, la in L:
            d = H.get(k); d['_k'] = k
            evr = d['ev_row'][j]
            t_call = d['ts_ms'][evr] - la * 60000.0
            r = int(np.searchsorted(d['ts_ms'], t_call - 1))
            kind = str(d['ev_kind'][j])
            row = (str(d['ts_utc'][r]), kind)
            calls[(A, k, j)] = row
            mem = [m for m in S2.UNION[A] if (r, kind) in set(S2.rows_of(d, m))]
            out.append('| %s vs %s | %s | %d | %s | %.0f | %.0f | %s %s | %s |' % (A, B, k, j, d['ts_utc'][evr], lb, la,
                                                                               row[0], row[1], ', '.join(mem)))
    ev1 = sorted((k, j) for k, j, _, _ in diff.get(('C80', 'C78'), []))
    ev2 = sorted((k, j) for k, j, _, _ in diff.get(('C79', 'C79f'), []))
    c1 = ev1 == ev2
    c2 = c1 and all(calls[('C80', k, j)] == calls[('C79', k, j)] for k, j in ev1)
    c3 = True
    for k, j in ev1:
        d = H.get(k); d['_k'] = k
        ts, kind = calls[('C80', k, j)]
        r = [i for i, t in enumerate(d['ts_utc']) if str(t) == ts][0]
        in_fast = (r, kind) in set(S2.rows_of(d, 'A10i52'))
        in_c54 = (r, kind) in set(S2.rows_of(d, 'C54'))
        c3 = c3 and not in_fast and not in_c54
        out.append('')
        out.append('event %s #%d: call %s %s in C78 turn part: %s, in C54: %s, ws60r %.2f, ws30r %.2f, ws15r %.2f, ws3r %.2f' % (
            k, j, ts, kind, in_fast, in_c54, d['ws60r'][r], d['ws30r'][r], d['ws15r'][r], d['ws3r'][r]))
    out.append('')
    out.append('test X: (1) same events %s, (2) same call %s, (3) call outside C78 turn part and C54 %s -> %s' % (
        c1, c2, c3, 'yes' if (c1 and c2 and c3) else 'no'))
    return out


if __name__ == '__main__':
    out = control()
    out.append('')
    out += C5.same_sets()
    ids = C5.IDS + ['C79f']
    res = {}
    for c in ids:
        res[c] = S2.score(c)
        out.append(S2.fmt(c, res[c]))
    out.append('')
    out.append('| id | lines | table | C/P | events | median lead | gaps with a wrong | lead17 | run17 | base at level | days held | per day 09-28 .. 10-04 |')
    out.append('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for c in ids:
        for k in ('1min', '3min'):
            x = res[c][k]
            pdy = ' '.join('%d/%d' % tuple(v) for _, v in sorted(x['per_day'].items()))
            out.append('| %s | %s | %s | %d/%d | %d / 17 | %s | %d | %.1f | %.1f | %.3f | %d / 7 | %s |' % (
                c, C5.LINES[c], k, x['C'], x['P'], x['ev'], x['lead'], x['wrongep'], x['mean17'], x['run17'],
                x['base'] or -1, x['held'], pdy))
    out.append('')
    out += C5.steps(res)
    out.append('')
    out += C5.folds(res)
    out.append('')
    tx = testx(res)
    out += tx
    open(S2.DIR + '/testx.txt', 'w').write('\n'.join(tx) + '\n')
    d = H.get('1min')
    ev = [(d['ts_utc'][r], k) for r, k in zip(d['ev_row'], d['ev_kind'])]
    pe = ['| # | event (1min row) | kind | ' + ' | '.join(ids) + ' |', '|---|---|---|' + '---|' * len(ids)]
    for j in range(17):
        cells = []
        for c in ids:
            a, b = res[c]['1min'], res[c]['3min']
            f = lambda x: ('%.0f' % x['first'][j]) if j in x['first'] else '-'
            w = lambda x: ('w' if j in x['wrong'] else '')
            cells.append('%s%s / %s%s' % (f(a), w(a), f(b), w(b)))
        pe.append('| %d | %s | %s | %s |' % (j, ev[j][0], ev[j][1], ' | '.join(cells)))
    open(S2.DIR + '/per_event.md', 'w').write('\n'.join(pe) + '\n')
    keep = ('C', 'P', 'ev', 'clean', 'wrongep', 'lead', 'mean17', 'run17', 'base', 'held', 'per_day', 'first',
            'runlead', 'wrong')
    json.dump({c: {k: {kk: v for kk, v in res[c][k].items() if kk in keep} for k in res[c]} for c in res},
              open(S2.DIR + '/scored.json', 'w'), default=float)
    txt = '\n'.join(out) + '\n\n' + '\n'.join(pe) + '\n'
    open(S2.DIR + '/score_out.txt', 'w').write(txt)
    print(txt)
