"""agent03 chat round 4: score fresh with ONE scorer (chat2_score -> chat1_score.score, standard reading), members from
chat4/auth_*.json (chat4_dump.py, each author's own code, dumped this round). Every (row, kind) pair counts once.
  C54 = C1 | C16 | C41c          C65 = agent01 r2/new2.py NEW['NEW1'] (one dump)
  C78 = C54 | A10i52             (agent05: C54 + agent10 i52.gen)
  C79 = C65 | T4                 (agent05: C65 + turn rule dp 10 on ws3r ws10r ws15r ws30r, ws60r beyond 23 / 77)
  X79 = C52 | C41c | T4          (C79 built from its parts, same-set check)
Test T (round 4, mine): the same turn-rule fence part on ws3r alone (T3), added to the two ids whose line sets hold ws3r
and ws60r and no other fast line:
  U56 = C56 | T3   (ws3r ws60r)          U12 = C12 | T3   (ws3r ws15r ws30r ws60r)    U13 = C13 | T3 (ws3r ws30r ws60r)
Test T2 (round 4, mine; yes_if written here BEFORE the run of U12b / U13b; U56 / U12 / U13 were run before it was
written down, and the bar is agent05's round-3 bar): the turn-rule fence part on EVERY fast line of the candidate's
line set, added to the candidate:
  U2 = C54 | TL5 (agent05's U2)   U12b = C12 | T3q   U13b = C13 | T3h
  yes_if: on both tables, 17 / 17 events, no more gaps with a wrong than the base id, no event with a shorter run
  lead than the base id, and a higher run17 on the lower table. A new candidate is offered only when the step over its
  base id is also SETTLED by test B (chat4_boot.py: A > B in >= 95% of 20,000 event draws on both tables).
Knob test on dp: C78dpX = C54 | T5dpX, C79dpX = C65 | T4dpX, U56dpX = C56 | T3dpX, U12dpX = C12 | T3dpX.
python3 -B chat4_score.py [ids]  -> chat4/scored.json, chat4/per_event.md"""
import json, sys
import numpy as np
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
import h3 as H
import chat2_score as S2

ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
S2.DIR = ROOT + '/agent03/chat4'
L4, L5 = S2.L4, S2.L5
S2.UNION.update({'C54': ['C1', 'C16', 'C41c'], 'C78': ['C1', 'C16', 'C41c', 'A10i52'], 'C79': ['C65', 'T4'],
                 'X79': ['C52', 'C41c', 'T4'], 'U56': ['C56', 'T3'], 'U12': ['C12', 'T3'],
                 'U13': ['C13', 'T3'], 'U2': ['C1', 'C16', 'C41c', 'TL5'], 'U12b': ['C12', 'T3q'],
                 'U13b': ['C13', 'T3h']})
S2.TRIG.update({'C65': L4, 'C78': L5, 'C79': L4, 'X79': L4, 'U56': ['ws3r'], 'U12': ['ws3r'], 'U13': ['ws3r'], 'U2': L5, 'U12b': ['ws3r', 'ws15r', 'ws30r'], 'U13b': ['ws3r', 'ws30r'],
                'A10i52': ['ws3r', 'ws5r', 'ws10r'], 'T4': L4, 'T3': ['ws3r'], 'T5': ['ws3r', 'ws5r', 'ws10r']})
for dp in ('5', '7.5', '12.5', '15', '20'):
    S2.UNION['C78dp' + dp] = ['C1', 'C16', 'C41c', 'T5dp' + dp]; S2.TRIG['C78dp' + dp] = L5
    S2.UNION['C79dp' + dp] = ['C65', 'T4dp' + dp]; S2.TRIG['C79dp' + dp] = L4
    S2.UNION['U56dp' + dp] = ['C56', 'T3dp' + dp]; S2.TRIG['U56dp' + dp] = ['ws3r']
    S2.UNION['U12dp' + dp] = ['C12', 'T3dp' + dp]; S2.TRIG['U12dp' + dp] = ['ws3r']
    S2.UNION['U13dp' + dp] = ['C13', 'T3dp' + dp]; S2.TRIG['U13dp' + dp] = ['ws3r']
    S2.UNION['U2dp' + dp] = ['C1', 'C16', 'C41c', 'TL5dp' + dp]; S2.TRIG['U2dp' + dp] = L5
    S2.UNION['U12bdp' + dp] = ['C12', 'T3qdp' + dp]; S2.TRIG['U12bdp' + dp] = ['ws3r']
    S2.UNION['U13bdp' + dp] = ['C13', 'T3hdp' + dp]; S2.TRIG['U13bdp' + dp] = ['ws3r']


def same_sets():
    out = []
    for k in ('1min', '3min'):
        d = H.get(k); d['_k'] = k
        a = set(S2.rows_of(d, 'C79')); b = set(S2.rows_of(d, 'X79'))
        c56 = set(S2.rows_of(d, 'C56')); c59 = set(S2.rows_of(d, 'C59'))
        i52 = set(S2.rows_of(d, 'A10i52')); t5 = set(S2.rows_of(d, 'T5'))
        out.append((k, 'C79 = X79', len(a), len(b), a == b, 'C56 = C59', c56 == c59, 'i52 = T5', i52 == t5))
    return out


if __name__ == '__main__':
    for r in same_sets():
        print('sets', r)
    ids = sys.argv[1:] or ['C78', 'C79', 'C54', 'C65', 'C47', 'C56', 'C12', 'C13', 'U56', 'U12', 'U13', 'U2', 'U12b', 'U13b', 'A10i52', 'T4', 'T3']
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
    if len(sys.argv) == 1:
        open(S2.DIR + '/per_event.md', 'w').write('\n'.join(lines) + '\n')
        keep = ('C', 'P', 'ev', 'clean', 'wrongep', 'lead', 'mean17', 'run17', 'base', 'held', 'per_day', 'first',
                'runlead', 'wrong', 'order')
        json.dump({c: {k: {kk: v for kk, v in res[c][k].items() if kk in keep} for k in res[c]} for c in res},
                  open(S2.DIR + '/scored.json', 'w'), default=float)
    print('\n'.join(lines))
