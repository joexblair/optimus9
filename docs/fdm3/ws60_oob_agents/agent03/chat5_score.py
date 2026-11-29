"""agent03 chat round 5: score fresh with ONE scorer (chat2_score -> chat1_score.score, standard reading), members from
chat5/auth_*.json (chat5_dump.py, each author's own code, dumped this round). Every (row, kind) pair counts once.
  C54 = C1 | C16 | C41c       C65 = agent01 r2/new2.py NEW['NEW1']
  C78 = C54 | A10i52          C79 = C65 | T4
  C80 = C54 | A01TL5   (agent01's own turn build on all five lines; C80x = the same with agent10's TL5)
  C81 = C56 | A01T3    (C81x with agent10's T3)       C82 = C12 | A01T3q   (C82x with agent10's T3q)
  C89 = C12 | T3       (agent05 / agent10: C12 + turn on ws3r only)
Same-set checks against the other agents' stored files (in-window (ts, kind) pairs).
Test S (slot steps), the criteria the chat used in round 4 to move C54 -> C78 and C65 -> C79 (agents 04, 07, 09), read
for every step; bar per step, set before the run: same line set; no added wrong gap; 17 / 17; at or above the base id
on all 17 events on both tables; the same holds at dp 5, 7.5, 10, 12.5, 15, 20.
Test F (folds), bar set before the run: the step's winner under the shared rule (events on the lower table, then gaps
with a wrong 1min + 3min, then lead17 on the lower table) is the same in every leave-one-day-out fold (7) and every
leave-one-event-out fold (17). A tie in a fold counts as not the same.
python3 -B chat5_score.py  -> chat5/scored.json, chat5/per_event.md, chat5/score_out.txt"""
import json, sys
import numpy as np
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
import h3 as H
import chat2_score as S2

ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
S2.DIR = ROOT + '/agent03/chat5'
L4, L5 = S2.L4, S2.L5
C54 = ['C1', 'C16', 'C41c']
S2.UNION.update({'C54': C54, 'C78': C54 + ['A10i52'], 'C79': ['C65', 'T4'], 'C80': C54 + ['A01TL5'],
                 'C80x': C54 + ['TL5'], 'C81': ['C56', 'A01T3'], 'C81x': ['C56', 'T3'], 'C82': ['C12', 'A01T3q'],
                 'C82x': ['C12', 'T3q'], 'C89': ['C12', 'T3']})
S2.TRIG.update({'C65': L4, 'C78': L5, 'C79': L4, 'C80': L5, 'C80x': L5, 'C81': ['ws3r'], 'C81x': ['ws3r'],
                'C82': ['ws3r', 'ws15r', 'ws30r'], 'C82x': ['ws3r', 'ws15r', 'ws30r'], 'C89': ['ws3r']})
DPS = ('5', '7.5', '12.5', '15', '20')
for dp in DPS:
    S2.UNION['C78dp' + dp] = C54 + ['T5dp' + dp]; S2.TRIG['C78dp' + dp] = L5
    S2.UNION['C79dp' + dp] = ['C65', 'T4dp' + dp]; S2.TRIG['C79dp' + dp] = L4
    S2.UNION['C80dp' + dp] = C54 + ['TL5dp' + dp]; S2.TRIG['C80dp' + dp] = L5
    S2.UNION['C81dp' + dp] = ['C56', 'T3dp' + dp]; S2.TRIG['C81dp' + dp] = ['ws3r']
    S2.UNION['C82dp' + dp] = ['C12', 'T3qdp' + dp]; S2.TRIG['C82dp' + dp] = ['ws3r', 'ws15r', 'ws30r']
    S2.UNION['C89dp' + dp] = ['C12', 'T3dp' + dp]; S2.TRIG['C89dp' + dp] = ['ws3r']
LINES = {'C54': 'all six', 'C78': 'all six', 'C80': 'all six', 'C65': 'ws3r ws10r ws15r ws30r ws60r',
         'C79': 'ws3r ws10r ws15r ws30r ws60r', 'C47': 'ws3r ws5r ws10r ws60r', 'C56': 'ws3r ws60r',
         'C81': 'ws3r ws60r', 'C12': 'ws3r ws15r ws30r ws60r', 'C82': 'ws3r ws15r ws30r ws60r',
         'C89': 'ws3r ws15r ws30r ws60r'}
IDS = ['C78', 'C80', 'C79', 'C47', 'C81', 'C82', 'C89', 'C54', 'C65', 'C56', 'C12']
STEPS = [('C78', 'C54'), ('C79', 'C65'), ('C80', 'C78'), ('C81', 'C56'), ('C82', 'C12'), ('C89', 'C12'),
         ('C82', 'C89')]


def inwin(d, rows):
    w = d['in_window']
    return set((str(d['ts_utc'][r]), k) for r, k in rows if w[r])


def other(path, k, d):
    x = json.load(open(ROOT + '/' + path))
    if '::' in path:
        pass
    return x


def stored(d, k):
    """the other agents' stored rows for the ids with copies, as in-window (ts, kind) sets"""
    ts = [str(t) for t in d['ts_utc']]
    w = d['in_window']
    out = {}

    def a10(f):
        u = json.load(open(ROOT + '/agent10/xc/' + f))[k]
        return set((ts[r], kk) for r, kk in zip(u['rows'], u['kinds']) if w[r])

    def a05(key):
        return set((t, kk) for t, kk in json.load(open(ROOT + '/agent05/r4_new.json'))[key][k])
    out['C78'] = {'agent10 xc/C78': a10('C78.json'), 'agent05 r4_new C78': a05('C78')}
    out['C79'] = {'agent10 xc/C79': a10('C79.json'), 'agent05 r4_new C79': a05('C79')}
    out['C80'] = {'agent10 xc/U2 (C90/C93 rows)': a10('U2.json')}
    out['C81'] = {'agent10 xc/C56T (C96)': a10('C56T.json'), 'agent05 r4_new NEW1 (C88)': a05('NEW1')}
    out['C82'] = {'agent10 xc/C12T (C95 rows)': a10('C12T.json')}
    out['C89'] = {'agent10 xc/C12T3 (C97)': a10('C12T3.json'), 'agent05 r4_new NEW2 (C89)': a05('NEW2')}
    return out


def same_sets():
    lines = ['| id | table | my pairs | copy | its pairs | identical |', '|---|---|---|---|---|---|']
    for k in ('1min', '3min'):
        d = H.get(k); d['_k'] = k
        st = stored(d, k)
        for cid, alt in (('C80', 'C80x'), ('C81', 'C81x'), ('C82', 'C82x')):
            a, b = inwin(d, S2.rows_of(d, cid)), inwin(d, S2.rows_of(d, alt))
            lines.append('| %s | %s | %d | %s (agent10 code) | %d | %s |' % (cid, k, len(a), alt, len(b), a == b))
        for cid, m in st.items():
            a = inwin(d, S2.rows_of(d, cid))
            for name, b in m.items():
                lines.append('| %s | %s | %d | %s | %d | %s |' % (cid, k, len(a), name, len(b), a == b))
    return lines


def rank_key(o, evs):
    """shared rule on a fold (the kept event indices): events on the lower table, wrong gaps 1m + 3m, lead17 lower"""
    l17 = {}
    for k in ('1min', '3min'):
        f = o[k]['first']
        l17[k] = float(np.mean([f.get(j, 0.0) for j in evs]))
    ev = {k: sum(1 for j in evs if j in o[k]['first']) for k in ('1min', '3min')}
    wr = sum(sum(1 for j in evs if j in o[k]['wrong']) for k in ('1min', '3min'))
    lo = min(('1min', '3min'), key=lambda k: (ev[k], l17[k]))
    return (min(ev.values()), -wr, min(l17.values()), max(l17.values()))


def folds(res):
    d = H.get('1min')
    days = sorted(set(str(d['ts_utc'][r])[:10] for r in d['ev_row']))
    evday = [str(d['ts_utc'][r])[:10] for r in d['ev_row']]
    F = [('day ' + dy[5:], [j for j in range(17) if evday[j] != dy]) for dy in days]
    F += [('event #%d' % j, [i for i in range(17) if i != j]) for j in range(17)]
    lines = ['| step A vs B | full week winner | folds where A stays ahead (of %d) | folds tied | folds where B is ahead |' % len(F),
             '|---|---|---|---|---|']
    for A, B in STEPS:
        ka, kb = rank_key(res[A], range(17)), rank_key(res[B], range(17))
        win = A if ka > kb else (B if kb > ka else 'tie')
        ah = ti = be = 0
        bad = []
        for name, evs in F:
            x, y = rank_key(res[A], evs), rank_key(res[B], evs)
            if x > y:
                ah += 1
            elif x == y:
                ti += 1; bad.append(name)
            else:
                be += 1; bad.append(name)
        lines.append('| %s vs %s | %s | %d | %d%s | %d |' % (A, B, win, ah, ti, (' (' + ', '.join(bad) + ')') if ti and ti <= 3 else '', be))
    return lines


def steps(res):
    lines = ['| step A vs B | lines | A 1m / 3m C/P | B 1m / 3m C/P | wrong gaps A / B | events A / B (lower) | events A longer / equal / shorter, 1m ; 3m | lead17 A vs B, 1m ; 3m | dp 5..20: A >= B on all 17, both tables | bar |',
             '|---|---|---|---|---|---|---|---|---|---|']
    for A, B in STEPS:
        a, b = res[A], res[B]
        cmp = []
        for k in ('1min', '3min'):
            fa, fb = a[k]['first'], b[k]['first']
            dif = [fa.get(j, 0) - fb.get(j, 0) for j in range(17)]
            cmp.append((sum(x > 1e-9 for x in dif), sum(abs(x) <= 1e-9 for x in dif), sum(x < -1e-9 for x in dif)))
        wa = sum(a[k]['wrongep'] for k in a); wb = sum(b[k]['wrongep'] for k in b)
        eva, evb = min(a[k]['ev'] for k in a), min(b[k]['ev'] for k in b)
        dpok = []
        for dp in DPS:
            A2, B2 = (A + 'dp' + dp), (B + 'dp' + dp if B + 'dp' + dp in S2.UNION else B)
            if A2 not in S2.UNION:
                continue
            x, y = S2.score(A2), S2.score(B2)
            ok = all(x[k]['first'].get(j, 0) >= y[k]['first'].get(j, 0) - 1e-9 for k in x for j in range(17))
            ok = ok and sum(x[k]['wrongep'] for k in x) <= sum(y[k]['wrongep'] for k in y)
            ok = ok and min(x[k]['ev'] for k in x) == 17
            dpok.append(ok)
        same_lines = LINES[A] == LINES[B]
        bar = same_lines and wa <= wb and eva == 17 and all(c[2] == 0 for c in cmp) and all(dpok)
        lines.append('| %s vs %s | %s | %d/%d , %d/%d | %d/%d , %d/%d | %d / %d | %d / %d | %d / %d / %d ; %d / %d / %d | %.1f vs %.1f ; %.1f vs %.1f | %d of %d | %s |' % (
            A, B, 'same' if same_lines else 'differ', a['1min']['C'], a['1min']['P'], a['3min']['C'], a['3min']['P'],
            b['1min']['C'], b['1min']['P'], b['3min']['C'], b['3min']['P'], wa, wb, eva, evb,
            *cmp[0], *cmp[1], a['1min']['mean17'], b['1min']['mean17'], a['3min']['mean17'], b['3min']['mean17'],
            sum(dpok), len(dpok), 'yes' if bar else 'no'))
    return lines


if __name__ == '__main__':
    out = []
    out += same_sets()
    res = {}
    for c in IDS:
        res[c] = S2.score(c)
        out.append(S2.fmt(c, res[c]))
    out.append('')
    out.append('| id | lines | table | C/P | events | median lead | gaps with a wrong | lead17 | run17 | base at level | days held | per day 09-28 .. 10-04 |')
    out.append('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for c in IDS:
        for k in ('1min', '3min'):
            x = res[c][k]
            pdy = ' '.join('%d/%d' % tuple(v) for _, v in sorted(x['per_day'].items()))
            out.append('| %s | %s | %s | %d/%d | %d / 17 | %s | %d | %.1f | %.1f | %.3f | %d / 7 | %s |' % (
                c, LINES[c], k, x['C'], x['P'], x['ev'], x['lead'], x['wrongep'], x['mean17'], x['run17'],
                x['base'] or -1, x['held'], pdy))
    out.append('')
    out += steps(res)
    out.append('')
    out += folds(res)
    d = H.get('1min')
    ev = [(d['ts_utc'][r], k) for r, k in zip(d['ev_row'], d['ev_kind'])]
    pe = ['| # | event (1min row) | kind | ' + ' | '.join(IDS) + ' |', '|---|---|---|' + '---|' * len(IDS)]
    for j in range(17):
        cells = []
        for c in IDS:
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
