"""agent08 chat round 4, test T8: agent10's turn-rule fence part (h10.extrema rule='turn', dp 10; trough known while
ws60r < 23 -> over77, peak known while ws60r > 77 -> under23), run on each id's OWN trigger lines, added to the ids of
slots 4 and 5 (C56: ws3r; C12: ws3r ws15r ws30r) and to C53 (six lines, agent03's NEW1).
yes_if (set before the run): a union is offered only when, on BOTH tables, it has no more wrong calls than its base id,
17 / 17 events, no event with a shorter earliest-correct lead than its base id, and lead17 on the lower table above
its base id's.
python3 -B xs8.py  -> prints markdown, writes capt4/xs8.json
"""
import json
import sys

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import xs  # noqa: E402
from xs3 import base  # noqa: E402
from xs7 import P, U, earliest, T  # noqa: E402

ME = xs.ME
TESTS = [  # name, base id members, added part, base rows for the union
    ('S56 = C56 + turn ws3r', ('C48c4',), 'TL:ws3r', ('B_i95', 'BT:ws3r')),
    ('S12 = C12 + turn ws3r ws15r ws30r', ('C12',), 'TL:ws3r,ws15r,ws30r', None),
    ('S53 = C53 + i52 (turn ws3r ws5r ws10r)', ('A03NEW1x',), 'A10i52', None),
    ('S53b = C53 + turn on the five lines', ('A03NEW1x',), 'TL:ws3r,ws5r,ws10r,ws15r,ws30r', None),
]

if __name__ == '__main__':
    import subprocess
    import os
    if not os.path.exists(ME + 'capt4/TL_ws3r-ws5r-ws10r-ws15r-ws30r.json'):
        subprocess.run(['python3', '-B', ME + 'cap4.py', 'TL:ws3r,ws5r,ws10r,ws15r,ws30r'], check=True)
    out = {}
    print('| union | table | base id C/P | union C/P | events | wrong calls base / union | longer / shorter earliest lead than base id | lead17 base / union | mean17 base / union | base at level | per day C/P | held | yes_if |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for name, mem, add, bs in TESTS:
        b = U(*mem); u = U(*(mem + (add,)))
        ok = True; rows = []; l17 = {}
        for k in T:
            rb, ru = xs.score(k, b[k]), xs.score(k, u[k])
            eb, eu = earliest(k, b[k]), earliest(k, u[k])
            lo = sum(1 for j in range(17) if eu.get(j, 0) > eb.get(j, 0))
            sh = sum(1 for j in range(17) if eu.get(j, 0) < eb.get(j, 0))
            wb, wu = rb['P'] - rb['C'], ru['P'] - ru['C']
            l17[k] = (sum(eb.values()) / 17, sum(eu.values()) / 17)
            ok &= wu <= wb and ru['ev_any'] == 17 and sh == 0
            if bs:
                rate, per, bc, bn = base(k, U(*bs)[k], u[k]); bt = '%.4f (%d/%d)' % (rate, bc, bn)
            else:
                bt = '-'; rate = None
            held = sum(1 for x in xs.DAYS if ru['per_day'][x][1] and rate is not None and ru['per_day'][x][0] / ru['per_day'][x][1] > rate)
            rows.append([name, k, '%d/%d' % (rb['C'], rb['P']), '%d/%d' % (ru['C'], ru['P']), '%d/17' % ru['ev_any'],
                         '%d / %d' % (wb, wu), '%d / %d' % (lo, sh), '%.1f / %.1f' % l17[k],
                         '%.1f / %.1f' % (rb['mean17'], ru['mean17']), bt,
                         ' '.join('%d/%d' % tuple(ru['per_day'][x]) for x in xs.DAYS), '%d/7' % held if bs else '-'])
            out.setdefault(name, {})[k] = {'base': rb, 'union': ru, 'eb': eb, 'eu': eu}
        lw = min(T, key=lambda k: l17[k][1])
        ok &= l17[lw][1] > l17[lw][0]
        for r in rows:
            print('| ' + ' | '.join(r) + ' | %s |' % ('yes' if ok else 'no'))
    json.dump(out, open(ME + 'capt4/xs8.json', 'w'), indent=0, default=float)
