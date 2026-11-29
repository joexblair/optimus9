"""Chat round 2 (agent04): test R2-K on the armed-only forms (armed2.armed; unarmed calls dropped) of the C41c unions,
the C41c block knob f moved one value at a time. Same bar as sens_score.py. Run: python3 -B armed_sens.py"""
import io, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'chat1')); sys.path.insert(0, HERE)
_o = sys.stdout; sys.stdout = io.StringIO()
import sens_score as T
import armed2 as A
sys.stdout = _o
import score as S
import score2 as S2
print('| union, armed only | f | wrong gaps 1min / 3min | events 1min / 3min | clean (lower) | m17 (lower) | lead 2026-09-29 08:00:00 1min / 3min | holds |')
print('|---|---|---|---|---|---|---|---|')
for name, mem in (('C54 = C1 + C16 + C41c', ['C1', 'C16']), ('NEW1 = C52 + C41c', ['C52']), ('C55 = C1 + C41c', ['C1'])):
    nh = 0
    for f in T.fs:
        P = T.U(mem + [T.fn(f)]); out = {}
        for k in ('1min', '3min'):
            d, ev, evi, evk, idx = S.get(k); ar = A.armed(d['ws60r'])
            Pa = [p for p in P[k] if ar[p[1]][idx[p[0]]]]
            s = S.score(k, Pa, []); s['clean'] = S2.clean(k, Pa); out[k] = s
        a, b = out['1min'], out['3min']
        h = a['gw'] == 0 and b['gw'] == 0 and a['evp'] == 17 and b['evp'] == 17; nh += h
        print('| %s | %g | %d / %d | %d / %d | %d | %.1f | %s / %s | %s |' % (name, f, a['gw'], b['gw'], a['evp'], b['evp'],
              min(a['clean'], b['clean']), min(a['m17'], b['m17']), list(a['per_event'].values())[2][1],
              list(b['per_event'].values())[2][1], 'yes' if h else 'no'))
    print('| %s | holds | %d / %d | | | | | |' % (name, nh, len(T.fs)))
