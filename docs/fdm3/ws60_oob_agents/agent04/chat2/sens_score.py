"""Chat round 2 (agent04), test R2-K scored (variants from sens_build.py; members from chat1/preds, chat2/preds).
BAR, written before the run: a contender's 0 wrong HOLDS IN ITS NEIGHBOURHOOD when, for every value of the moved knob
(one knob at a time), it keeps 0 gaps with a wrong prediction AND 17/17 events, on BOTH tables. The result per
contender is the count of values that hold, out of the values tried. Columns per value: gaps with a wrong 1min / 3min,
clean events (lower table), m17 (mean called lead over 17 events, lower table), lead on 2026-09-29 08:00:00 1min / 3min.
Run: python3 -B sens_score.py"""
import json, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'chat1')); sys.path.insert(0, HERE)
import score as S
import score2 as S2
import sens_build as SB


def g(name):
    p = os.path.join(HERE, 'sens', name + '.json')
    return json.load(open(p)) if os.path.exists(p) else S2.g(name)


def U(names):
    G = [g(n) for n in names]
    out = {}
    for k in ('1min', '3min'):
        seen, P = set(), []
        for x in G:
            for t, kd, h in x[k]:
                if (t, kd) not in seen:
                    seen.add((t, kd)); P.append([t, kd, None])
        out[k] = P
    return out


def stat(P):
    r = {}
    for k in ('1min', '3min'):
        s = S.score(k, P[k], [])
        s['clean'] = S2.clean(k, P[k])
        r[k] = s
    return r


def same(P, ref):
    return all(S2.rows(k, P[k]) == S2.rows(k, S2.g(ref)[k]) for k in ('1min', '3min'))


xs = SB.X01; fs = SB.F09; ab = SB.AB03
xn = lambda c, x: '%s_x%+g' % (c, x)
fn = lambda f: 'C41c_f%g' % f
# author-value checks
chk = [('C1 x=0', same(g(xn('C1', 0.0)), 'C1')), ('C51 x=0', same(g(xn('C51', 0.0)), 'C51')),
       ('C52 x=0', same(g(xn('C52', 0.0)), 'C52')), ('C41c f=1', same(g(fn(1.0)), 'C41c')),
       ('C53 a=5 b=10', same(g('C53_a5_b10'), 'C53'))]
print('author value rebuilt = captured rows:', ', '.join('%s %s' % (a, 'yes' if b else 'NO') for a, b in chk))
C = {
 'C51 (seam jump x)': [('x=%+g' % x, U([xn('C51', x)])) for x in xs],
 'C52 (seam jump x)': [('x=%+g' % x, U([xn('C52', x)])) for x in xs],
 'C1 (seam jump x)': [('x=%+g' % x, U([xn('C1', x)])) for x in xs],
 'C53 (post-seam a..b min)': [('a=%d b=%d' % (a, b), U(['C53_a%d_b%d' % (a, b)])) for a, b in ab],
 'C54 = C1 + C16 + C41c (C1 seam jump x)': [('x=%+g' % x, U([xn('C1', x), 'C16', 'C41c'])) for x in xs],
 'C54 = C1 + C16 + C41c (C41c blocks f)': [('f=%g' % f, U(['C1', 'C16', fn(f)])) for f in fs],
 'C55 = C1 + C41c (C1 seam jump x)': [('x=%+g' % x, U([xn('C1', x), 'C41c'])) for x in xs],
 'C55 = C1 + C41c (C41c blocks f)': [('f=%g' % f, U(['C1', fn(f)])) for f in fs],
 'C61c = C52 + C41c (C52 seam jump x)': [('x=%+g' % x, U([xn('C52', x), 'C41c'])) for x in xs],
 'C61c = C52 + C41c (C41c blocks f)': [('f=%g' % f, U(['C52', fn(f)])) for f in fs],
 'C41c alone (blocks f)': [('f=%g' % f, U([fn(f)])) for f in fs],
}
print('| contender (knob moved) | value | wrong gaps 1min / 3min | events 1min / 3min | clean (lower) | m17 (lower) | lead 2026-09-29 08:00:00 1min / 3min | holds |')
print('|---|---|---|---|---|---|---|---|')
summ = []
for name, V in C.items():
    nh = 0
    for lab, P in V:
        r = stat(P); a, b = r['1min'], r['3min']
        e2 = list(a['per_event'])[2]
        l2 = (a['per_event'][e2][1], list(b['per_event'].values())[2][1])
        h = a['gw'] == 0 and b['gw'] == 0 and a['evp'] == 17 and b['evp'] == 17
        nh += h
        print('| %s | %s | %d / %d | %d / %d | %d | %.1f | %s / %s | %s |' % (name, lab, a['gw'], b['gw'], a['evp'], b['evp'],
              min(a['clean'], b['clean']), min(a['m17'], b['m17']), l2[0], l2[1], 'yes' if h else 'no'))
    summ.append((name, nh, len(V)))
print()
print('| contender (knob moved) | values that hold / tried |')
print('|---|---|')
for n, h, t in summ:
    print('| %s | %d / %d |' % (n, h, t))
