"""round 2 knob curves, scored with r2_score.py's scorer: C41c's block factor f (C41c: f = 1) and C1's seam-jump
threshold x (C1: x = 0), each alone and inside C54 (C1|C16|C41c) and NEW1 (C52|C41c)."""
import io, json, sys
sys.dont_write_bytecode = True
A9 = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09'
sys.path.insert(0, A9); sys.path.insert(0, A9 + '/chat')
_o = sys.stdout; sys.stdout = io.StringIO()
import h9, r2_score as S
sys.stdout = _o
K = A9 + '/chat/r2_knob/'
def a01(x, c, k): return [tuple(p) for p in json.load(open(K + 'a01_%s.json' % x))[k][c]]
def a09(f, k): return [tuple(p) for p in json.load(open(K + 'a09_%s.json' % f))[k]]
def row(name, fn):
    out = []
    for k in ('1min', '3min'):
        d = h9.load(k); P = fn(k); r = h9.score(d, P); L, wr, calls = S.per_event(d, P)
        out.append('%d/%d' % (r['correct'], r['predictions'])); out.append(str(sum(1 for x in L if x > 0)))
        out.append('%d (%d)' % (len(wr), sum(wr.values()))); out.append('%.1f' % (sum(L) / 17)); out.append('%g' % L[2])
    print('| %s | %s |' % (name, ' | '.join(out)))
for k in ('1min', '3min'):
    assert set(a01('0', 'C1', k)) == set(S.preds('C1', k)) and set(a01('0', 'C52', k)) == set(S.preds('C52', k))
    assert set(a09('1', k)) == set(S.preds('C41c', k))
H = '| variant | 1min C/P | 1min events | 1min wrong gaps (calls) | 1min lead17 | 1min lead on 2026-09-29 08:00:00 | 3min C/P | 3min events | 3min wrong gaps (calls) | 3min lead17 | 3min lead on 2026-09-29 08:00:00 |\n|---|---|---|---|---|---|---|---|---|---|---|'
print(H)
for f in ('0', '0.25', '0.5', '0.75', '1', '1.25', '1.5', '2', '3', 'none'):
    row('C41c f=%s' % f, lambda k, f=f: a09(f, k))
    row('C54 with C41c f=%s' % f, lambda k, f=f: sorted(set(S.preds('C1', k)) | set(S.preds('C16', k)) | set(a09(f, k))))
    row('NEW1 with C41c f=%s' % f, lambda k, f=f: sorted(set(S.preds('C52', k)) | set(a09(f, k))))
print(); print(H)
for x in ('-6', '-4', '-2', '-1', '0', '1', '2', '4', '6'):
    row('C1 x=%s' % x, lambda k, x=x: a01(x, 'C1', k))
    row('C52 x=%s' % x, lambda k, x=x: a01(x, 'C52', k))
    row('C54 with C1 x=%s' % x, lambda k, x=x: sorted(set(a01(x, 'C1', k)) | set(S.preds('C16', k)) | set(S.preds('C41c', k))))
    row('NEW1 with C52 x=%s' % x, lambda k, x=x: sorted(set(a01(x, 'C52', k)) | set(S.preds('C41c', k))))
print(); print(H)
for x in ('-6', '-4', '-2', '-1', '0', '1', '2', '4', '6'):
    row('C51 x=%s' % x, lambda k, x=x: a01(x, 'C51', k))
print(); print(H)
def a03(sp, k): return [tuple(p) for p in json.load(open(K + 'a03_%s.json' % sp))[k]]
for k in ('1min', '3min'):
    assert set(a03('5_10_0', k)) == set(S.preds('C53', k))
for sp in ('5_10_0', '4_9_0', '6_11_0', '4_10_0', '6_10_0', '5_9_0', '5_11_0', '3_10_0', '5_15_0', '0_10_0', '5_10_-1', '5_10_1', '5_10_2'):
    a, b, x = sp.split('_')
    row('C53 read %s-%s min, x=%s' % (a, b, x), lambda k, sp=sp: a03(sp, k))
